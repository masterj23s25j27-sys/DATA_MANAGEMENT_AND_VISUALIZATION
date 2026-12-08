"""Build, inspect, back up, or restore the PharmaGuard SQLite snapshot."""

import argparse
import csv
import gzip
import hashlib
import json
import math
import re
import shutil
import sqlite3
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ACQUISITION = ROOT.parent / "data acquisition"
DEFAULT_DATABASE = ROOT / "database/pharmaguard.sqlite"
ARCHIVE = ROOT / "database/pharmaguard.sqlite.gz"
HASHFILE = ROOT / "database/pharmaguard.sha256"
HEADER = ["record_id", "table_name", "source_file", "source_row", "source_key_json", "payload_json"]
csv.field_size_limit(10_000_000)

METADATA = """PRAGMA foreign_keys = ON;

CREATE TABLE dataset_snapshot (
    snapshot_id INTEGER PRIMARY KEY CHECK (snapshot_id = 1),
    combined_sha256 TEXT NOT NULL CHECK (length(combined_sha256) = 64),
    combined_bytes INTEGER NOT NULL CHECK (combined_bytes > 0),
    records INTEGER NOT NULL CHECK (records >= 0)
) STRICT;
CREATE TABLE source_catalog (
    table_name TEXT PRIMARY KEY,
    snapshot_id INTEGER NOT NULL REFERENCES dataset_snapshot(snapshot_id),
    provider TEXT NOT NULL,
    status TEXT NOT NULL,
    grain_and_units TEXT NOT NULL,
    coverage TEXT NOT NULL,
    retrieval_date TEXT,
    original_workspace_path TEXT NOT NULL,
    envelope_source_file TEXT NOT NULL UNIQUE,
    packaged_raw_extract TEXT NOT NULL,
    validated_extract TEXT NOT NULL,
    raw_sha256 TEXT NOT NULL CHECK (length(raw_sha256) = 64),
    validated_sha256 TEXT NOT NULL CHECK (length(validated_sha256) = 64),
    row_count INTEGER NOT NULL CHECK (row_count >= 0)
) STRICT;
CREATE TABLE field_catalog (
    table_name TEXT NOT NULL REFERENCES source_catalog(table_name),
    field_ordinal INTEGER NOT NULL,
    source_field TEXT NOT NULL,
    storage_column TEXT NOT NULL,
    sqlite_type TEXT NOT NULL CHECK (sqlite_type IN ('TEXT','INTEGER','REAL')),
    source_missing_count INTEGER NOT NULL CHECK (source_missing_count >= 0),
    PRIMARY KEY (table_name, field_ordinal),
    UNIQUE (table_name, storage_column)
) STRICT;
CREATE TABLE storage_audit (
    check_name TEXT PRIMARY KEY,
    expected TEXT NOT NULL,
    observed TEXT NOT NULL,
    passed INTEGER NOT NULL CHECK (passed IN (0,1))
) STRICT;
"""

VIEWS = """CREATE INDEX hospital_patient_idx ON hospital_encounters(patient_nbr);
CREATE INDEX hospital_readmission_idx ON hospital_encounters(readmitted);
CREATE INDEX adr_medicine_idx ON adr_profiles(medicine_id);
CREATE INDEX country_iso_idx ON country_master(iso_code);

CREATE VIEW medicine_safety AS
SELECT m.medicine_id, m.medicine_name, m.supply_status, m.shortage_severity_score,
       a.adr_id, a.affected_organ_system, a.severity_classification
FROM medicine_supply m JOIN adr_profiles a ON a.medicine_id=m.medicine_id;

CREATE VIEW country_benchmarks AS
WITH who AS (
    SELECT country_code, year, value_numeric,
           row_number() OVER (PARTITION BY country_code ORDER BY year DESC) AS rank
    FROM who_doctor_density WHERE value_numeric IS NOT NULL
), wdi AS (
    SELECT iso3, year, value,
           row_number() OVER (PARTITION BY iso3 ORDER BY year DESC) AS rank
    FROM wdi_diabetes WHERE lower(is_aggregate) IN ('false','0','no') AND value IS NOT NULL
)
SELECT c.region, c.iso_code, c.diabetes AS trends_diabetes_share_pct,
       c.physicians_per_1000_pop AS curated_doctors_per_1000,
       who.year AS who_year, who.value_numeric AS who_doctors_per_10000,
       who.value_numeric / 10.0 AS who_doctors_per_1000,
       wdi.year AS wdi_year, wdi.value AS wdi_diabetes_prevalence_pct
FROM country_master c
LEFT JOIN who ON who.country_code=c.iso_code AND who.rank=1
LEFT JOIN wdi ON wdi.iso3=c.iso_code AND wdi.rank=1;
"""

UNIQUE_KEYS = {
    "adr_profiles": ("adr_id",),
    "medicine_supply": ("medicine_id",),
    "england_monthly": ("time",),
    "worldwide_daily": ("time",),
    "country_master": ("region",),
    "workforce_profiles": ("region",),
    "regional_search_mix": ("region",),
    "classified_queries": ("query_id",),
    "related_queries": ("query",),
    "legacy_audit": ("audit_id",),
    "hospital_encounters": ("encounter_id",),
    "who_doctor_density": ("country_code", "year"),
    "wdi_diabetes": ("iso3", "year"),
}
IDENTIFIERS = {"patient_nbr", "encounter_id", "diag_1", "diag_2", "diag_3"}
RETRIEVAL_DATE = "2026-11-18"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        yield from csv.DictReader(stream)


def quote_sql(name):
    return '"' + name.replace('"', '""') + '"'


def column_name(field):
    return re.sub(r"[^a-z0-9]+", "_", field.lower()).strip("_")


def sqlite_type(field):
    name = column_name(field["field"])
    if name in IDENTIFIERS or name.endswith(("_id", "_code", "_nbr")):
        return "TEXT"
    return {"Integer": "INTEGER", "Number": "REAL"}.get(field["observed_type"], "TEXT")


def schema(fields):
    statements = [METADATA]
    for table, specifications in fields.items():
        named = [(column_name(field["field"]), sqlite_type(field)) for field in specifications]
        keys = UNIQUE_KEYS[table]
        require(len({name for name, _ in named}) == len(named), f"Column collision in {table}")
        columns = ["    source_row INTEGER PRIMARY KEY CHECK (source_row > 0)"]
        columns += [f"    {quote_sql(name)} {kind}" + (" NOT NULL" if name in keys else "") for name, kind in named]
        columns.append("    UNIQUE (" + ", ".join(map(quote_sql, keys)) + ")")
        if table == "adr_profiles":
            columns.append("    FOREIGN KEY (medicine_id) REFERENCES medicine_supply(medicine_id) DEFERRABLE INITIALLY DEFERRED")
        statements.append(f"CREATE TABLE {quote_sql(table)} (\n" + ",\n".join(columns) + "\n) STRICT;\n")
    union = "\nUNION ALL\n".join(f"SELECT '{table}' AS table_name, source_row FROM {quote_sql(table)}" for table in fields)
    statements.append(f"""CREATE VIEW record_locator AS
WITH ordinals AS (
{union}
)
SELECT o.table_name || ':' || o.source_row AS record_id, o.table_name, o.source_row,
       s.envelope_source_file, s.packaged_raw_extract, s.validated_extract, s.snapshot_id
FROM ordinals o JOIN source_catalog s USING(table_name);\n""")
    statements.append(VIEWS)
    return "\n".join(statements)


def typed(value, kind):
    if value.strip() in {"", "?"}:
        return None
    if kind == "INTEGER":
        return int(value)
    if kind == "REAL":
        number = float(value)
        require(math.isfinite(number), f"Non-finite numeric value {value!r}")
        return number
    return value


def check_database(connection):
    require(connection.execute("PRAGMA integrity_check").fetchall() == [("ok",)], "SQLite integrity check failed")
    require(connection.execute("PRAGMA foreign_key_check").fetchall() == [], "SQLite foreign-key check failed")
    totals = {}
    for name, expected in connection.execute("SELECT table_name, row_count FROM source_catalog ORDER BY table_name"):
        count, low, high = connection.execute(f"SELECT count(*), min(source_row), max(source_row) FROM {quote_sql(name)}").fetchone()
        require((count, low, high) == (expected, 1, expected), f"Storage count or ordinal mismatch: {name}")
        totals[name] = count
    total = connection.execute("SELECT records FROM dataset_snapshot").fetchone()[0]
    require(sum(totals.values()) == total, "Snapshot volume mismatch")
    require(connection.execute("SELECT count(*) FROM record_locator").fetchone()[0] == total, "Locator view lost records")
    require(connection.execute("SELECT count(*) FROM storage_audit WHERE passed=0").fetchone()[0] == 0, "Storage audit contains a failure")
    return totals


def read_only(path):
    return sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)


def temporary_path(target):
    target.parent.mkdir(parents=True, exist_ok=True)
    handle = tempfile.NamedTemporaryFile(dir=target.parent, suffix=".tmp", delete=False)
    handle.close()
    return Path(handle.name)


def build(acquisition, output, schema_path):
    csv_path = acquisition / "datasets/combined/combined_dataset.csv"
    lineage = {row["table"]: row for row in read_rows(acquisition / "catalog/combined_lineage.csv")}
    manifest = {row["packaged_path"]: row for row in read_rows(acquisition / "catalog/file_manifest.csv")}
    fields = {table: [] for table in lineage}
    for descriptor in read_rows(acquisition / "catalog/field_dictionary.csv"):
        fields[descriptor["table"]].append(descriptor)
    require(set(fields) == set(UNIQUE_KEYS), "The source catalog differs from the 13-table schema")
    require(all(len(columns) == int(lineage[table]["fields"]) for table, columns in fields.items()), "Field dictionary width mismatch")
    expected_hash = manifest["datasets/combined/combined_dataset.csv"]["sha256"]
    require(sha256(csv_path) == expected_hash, "Combined CSV hash mismatch. Pull the full Git LFS file if needed.")
    ddl = schema(fields)
    stage = temporary_path(output)
    connection = sqlite3.connect(stage)
    try:
        connection.executescript(ddl)
        expected_total = sum(int(row["accepted_rows"]) for row in lineage.values())
        with connection:
            connection.execute("INSERT INTO dataset_snapshot VALUES (1,?,?,?)", (expected_hash, csv_path.stat().st_size, expected_total))
            for table, source in lineage.items():
                raw_path, clean_path = source["packaged_raw_extract"], source["validated_extract"]
                for path in {raw_path, clean_path}:
                    require(sha256(acquisition / path) == manifest[path]["sha256"], f"Source extract hash mismatch: {path}")
                connection.execute("INSERT INTO source_catalog VALUES (?,1,?,?,?,?,?,?,?,?,?,?,?,?)", (
                    table, source["provider"], source["status"], source["grain_and_units"], source["coverage"],
                    RETRIEVAL_DATE if source["status"] == "External snapshot" else None,
                    source["original_workspace_path"], source["envelope_source_file"], raw_path, clean_path,
                    manifest[raw_path]["sha256"], manifest[clean_path]["sha256"], int(source["accepted_rows"]),
                ))
                connection.executemany("INSERT INTO field_catalog VALUES (?,?,?,?,?,?)", [
                    (table, index, field["field"], column_name(field["field"]), sqlite_type(field), int(field["blank_or_question_cells"]))
                    for index, field in enumerate(fields[table], 1)
                ])
            load_rows(connection, csv_path, acquisition, lineage, fields)
            add_audits(connection, lineage)
        totals = check_database(connection)
        connection.close()
        stage.replace(output)
        schema_path.write_text(ddl, encoding="utf-8")
    finally:
        connection.close()
        stage.unlink(missing_ok=True)
    return totals


def load_rows(connection, csv_path, acquisition, lineage, fields):
    raw_sources = {table: iter(read_rows(acquisition / row["validated_extract"])) for table, row in lineage.items()}
    counts = Counter()
    columns = {table: [(field["field"], sqlite_type(field)) for field in descriptions] for table, descriptions in fields.items()}
    inserts = {table: f"INSERT INTO {quote_sql(table)} VALUES (" + ",".join("?" for _ in range(len(spec) + 1)) + ")" for table, spec in columns.items()}
    buffers = {table: [] for table in columns}
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        require(reader.fieldnames == HEADER, "Combined CSV header differs from expected envelope")
        for row in reader:
            table = row["table_name"]
            counts[table] += 1
            ordinal = counts[table]
            require(row["record_id"] == f"{table}:{ordinal}" and row["source_row"] == str(ordinal), f"Invalid ordinal: {row['record_id']}")
            require(row["source_file"] == lineage[table]["envelope_source_file"], f"Source file mismatch: {table}:{ordinal}")
            payload = json.loads(row["payload_json"])
            source = next(raw_sources[table], None)
            require(payload == source and set(payload) == {key for key, _ in columns[table]}, f"Source payload mismatch: {table}:{ordinal}")
            key = json.loads(row["source_key_json"])
            require(key and all(payload.get(field) == value for field, value in key.items()), f"Candidate key mismatch: {table}:{ordinal}")
            batch = buffers[table]
            batch.append((ordinal, *(typed(payload[field], kind) for field, kind in columns[table])))
            if len(batch) >= 2000:
                connection.executemany(inserts[table], batch)
                batch.clear()
    for table, batch in buffers.items():
        connection.executemany(inserts[table], batch)
        require(counts[table] == int(lineage[table]["accepted_rows"]) and next(raw_sources[table], None) is None, f"Incomplete source: {table}")


def add_audits(connection, lineage):
    audits = [(f"{table}: row count", row["accepted_rows"], connection.execute(f"SELECT count(*) FROM {quote_sql(table)}").fetchone()[0])
              for table, row in lineage.items()]
    composition = connection.execute("""SELECT count(*) FROM regional_search_mix WHERE
        diabetes + anxiety + depression + hypertension + asthma + chronic_obstructive_pulmonary_disease
        + obesity + coronary_artery_disease = 100""").fetchone()[0]
    regional_rows = int(lineage["regional_search_mix"]["accepted_rows"])
    audit_sql = [
        ("source payload equality", "all records", "all records"),
        ("regional composition sums to 100", regional_rows, composition),
        ("medicine safety join", int(lineage["adr_profiles"]["accepted_rows"]), connection.execute("SELECT count(*) FROM medicine_safety").fetchone()[0]),
        ("country benchmark view preserves country grain", int(lineage["country_master"]["accepted_rows"]), connection.execute("SELECT count(*) FROM country_benchmarks").fetchone()[0]),
    ]
    for name, expected, observed in audits + audit_sql:
        passed = str(expected) == str(observed)
        connection.execute("INSERT INTO storage_audit VALUES (?,?,?,?)", (name, str(expected), str(observed), int(passed)))
        require(passed, f"Storage audit failed: {name}")


def backup(database, archive, hash_path):
    stage = temporary_path(archive)
    snapshot = temporary_path(archive)
    try:
        with read_only(database) as source, sqlite3.connect(snapshot) as target:
            source.backup(target)
            totals = check_database(target)
        source.close()
        target.close()
        with snapshot.open("rb") as stream, stage.open("wb") as compressed:
            with gzip.GzipFile(fileobj=compressed, filename="", mode="wb", mtime=0) as output:
                shutil.copyfileobj(stream, output)
        stage.replace(archive)
        hash_path.write_text(f"{sha256(archive)}  {archive.name}\n{sha256(snapshot)}  pharmaguard.sqlite\n", encoding="ascii")
    finally:
        stage.unlink(missing_ok=True)
        snapshot.unlink(missing_ok=True)
    return totals


def restore(archive, hash_path, database):
    expected_archive, expected_database = [line.split()[0] for line in hash_path.read_text(encoding="ascii").splitlines()]
    require(sha256(archive) == expected_archive, "Archive SHA-256 mismatch")
    require(not database.exists(), f"Restore target already exists: {database}")
    stage = temporary_path(database)
    try:
        with gzip.open(archive, "rb") as stream, stage.open("wb") as output:
            shutil.copyfileobj(stream, output)
        require(sha256(stage) == expected_database, "Restored database SHA-256 mismatch")
        with read_only(stage) as db:
            totals = check_database(db)
        db.close()
        stage.rename(database)
    finally:
        stage.unlink(missing_ok=True)
    return totals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["build", "backup", "restore", "check"])
    parser.add_argument("--database", type=Path, default=DEFAULT_DATABASE)
    parser.add_argument("--acquisition", type=Path, default=ACQUISITION)
    parser.add_argument("--schema", type=Path, default=ROOT / "schema.sql")
    parser.add_argument("--archive", type=Path, default=ARCHIVE)
    parser.add_argument("--hashes", type=Path, default=HASHFILE)
    args = parser.parse_args()
    try:
        if args.command == "build":
            totals = build(args.acquisition, args.database, args.schema)
        elif args.command == "backup":
            totals = backup(args.database, args.archive, args.hashes)
        elif args.command == "restore":
            totals = restore(args.archive, args.hashes, args.database)
        else:
            with read_only(args.database) as db:
                totals = check_database(db)
            db.close()
    except (ValueError, OSError, sqlite3.Error) as error:
        parser.exit(1, f"{error}\n")
    print(f"{args.command}: verified {sum(totals.values()):,} records in {len(totals)} tables")


if __name__ == "__main__":
    main()
