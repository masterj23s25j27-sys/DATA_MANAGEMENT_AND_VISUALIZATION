# PharmaGuard data storage and processing

The [storage guide](index.html) shows how the project stores source snapshots, the combined CSV, typed SQLite tables, quality records and published analytics. The [SQLite snapshot](database/pharmaguard.sqlite.gz) contains **123,190 records across all 13 source tables**. It was built from the combined CSV and cross-checked against each validated acquisition extract.

## Where to save each kind of data

| Layer | Project location | Format and purpose |
| --- | --- | --- |
| Source acquisition | [data acquisition/datasets](../data%20acquisition/datasets/) | Keep immutable CSV, JSON and ZIP snapshots in their domain folders. Keep original field names, units, country codes and missing markers. Register provenance and checksums in the [file manifest](../data%20acquisition/catalog/file_manifest.csv). |
| Validated extracts | [data acquisition/datasets/validated](../data%20acquisition/datasets/validated/) | Store repaired or normalized versions beside the registered raw sources. The four CSV field-boundary repairs have a [separate audit trail](../data%20acquisition/quality/csv_width_exceptions.csv). |
| Portable combined release | [combined dataset](../data%20acquisition/datasets/combined/combined_dataset.csv) | Keep the source-preserving CSV envelope under Git LFS. It carries each record ID, table, source path, source ordinal, source key and JSON payload. |
| Local analytical storage | `data storage/database/pharmaguard.sqlite` after restore | Query typed tables, provenance metadata, audit results and analytical views. Use a writable local disk for rebuilding and a read-only connection for review. The repository tracks the compressed portable snapshot. |
| Reports and consumption | [combined analysis](../combined_analysis/README.md) and this folder | Store aggregate charts, exported tables, notebooks and quality reports. Serve the static HTML dashboard and keep the database separate from its web assets. |
| Backups | A versioned, access-controlled folder or approved object store | Keep the compressed snapshot, paired checksum file, combined CSV version and schema version together. Keep at least one backup on a separate storage location under the project’s retention policy. |

CSV and JSON preserve source semantics and exchange easily. SQLite supplies SQL types, validation constraints, indexes and reproducible joins for this single-writer local prototype. A shared production workflow with concurrent writers should use a managed database such as PostgreSQL, with immutable source snapshots kept in object storage. Choose the deployment after setting access, retention, backup and recovery requirements.

## Restore and query the supplied snapshot

Run these commands from inside `data storage` using Python 3.11 or newer with SQLite 3.37 or newer. The shipped gzip archive restores without needing to download the Git LFS source CSV.

```sh
python storage.py restore
python storage.py check
```

The restore command checks the compressed and decompressed SHA-256 hashes, runs SQLite integrity and foreign-key checks, and refuses to overwrite an existing database. Open `database/pharmaguard.sqlite` in a SQLite client. Use the statements in [queries.sql](queries.sql) for provenance, source counts, medicine–reaction relationships, country benchmarks and aggregate hospital outcomes.

## Build from the source release

1. Keep `data acquisition` beside this folder. Pull the full CSV if Git left an LFS pointer. Inspect the acquisition lineage and source hashes before publishing a new snapshot.
2. The builder checks the combined CSV against its manifest and checks every validated source extract. It verifies the CSV header, table label, original source-file value, record ordinal, record ID, candidate key and payload.
3. The loader creates a temporary SQLite database, normalizes column names to snake case and uses SQLite STRICT tables. Numeric fields use INTEGER or REAL when the acquisition profile identifies a numeric type. Identifiers, date strings, categories and coded discharge fields retain text or source code semantics. Blank and question-mark fields become SQL NULL. Literal `None` in hospital lab fields preserves the source category.
4. Each table retains its source record ordinal. Keys and indexes support source-grain uniqueness, medicine-to-reaction validation and common lookups. Source metadata records original and validated paths, hashes, grain, coverage and the documented retrieval date when available.
5. The builder commits only after loading related records and checking counts, joins and regional composition. It checks database integrity and foreign keys before replacing the requested build output with the staged file. Build into a new path for refreshes so the current release stays available while you verify the candidate.

```sh
python storage.py build --database database/pharmaguard-next.sqlite --schema database/schema-next.sql
python storage.py check --database database/pharmaguard-next.sqlite
python storage.py backup --database database/pharmaguard-next.sqlite --archive database/pharmaguard-next.sqlite.gz --hashes database/pharmaguard-next.sha256
```

Keep the input manifest and field dictionary synchronized with a refreshed combined export. The schema is pinned to the current 13-source contract. New tables, revised keys or changed definitions require a reviewed schema and migration rather than a silent append.

## Relationships and interpretation

- `source_catalog` points to the acquisition paths and `field_catalog` maps original field names to stored columns. `record_locator` reconstructs the combined CSV ID from the table name and source ordinal.
- `medicine_safety` joins medicines to curated reaction profiles using an enforced medicine ID foreign key. Safety profile percentages and reported counts carry the project’s evidence limitations.
- `country_benchmarks` keeps the latest populated WHO and non-aggregate World Bank observation per code, retaining both observation years and the original WHO unit. The per-1,000 comparison divides the per-10,000 value by ten. Relative search share and WDI prevalence represent different measurements.
- Separate tables preserve England monthly search measurements, worldwide daily measurements, regional shares, and historical US hospital encounters. The historical dataset retains its own encounter grain and codes. Publish summaries from it and limit access to record-level data and derived files as appropriate to approved use.

## Refresh, retention and recovery

- Use the acquisition manifest, approved source registers and the project’s access controls to decide where each source can be stored and who can open it. Live or identifiable clinical data requires its own approved storage and access arrangements.
- Treat source files and release snapshots as versioned artifacts. Keep the prior verified SQLite archive, its hash file, the matching schema, and the acquisition release together until the retention owner authorizes removal. Assign a retention owner and recovery targets before operational deployment.
- Use the SQLite backup command to create a consistent copy. Keep the resulting archive and hash file together. Restore into a fresh path, run the integrity and foreign-key checks, then compare counts and key views before switching consumers.
- Keep SQL clients read-only for review. SQLite is a local file, so filesystem and storage permissions govern access. Avoid an active shared-drive SQLite writer. Ship aggregate outputs to the dashboard.

## Sources and verification

[schema.sql](schema.sql) defines the implemented design. [storage_validation.md](storage_validation.md) records the actual database checks, and [column map](catalog/storage_fields.csv) lists every stored field and type. The supplied speech’s slide 5 on PDF pages 6–7 describes CSV, SQLite, JSON, audit logs and dashboard tiers. Slides 6–7 describe the processing and quality steps. The accompanying presentation’s storage slide uses placeholder copy and its 67% graphic has no supplied measurement definition. The [earlier SQLite ETL schema](reference/prior_etl_schema.sql) and [combined-envelope specification](../data%20acquisition/catalog/combined_envelope_specification.md) document prior project designs. This package adds typed storage for the current combined data release.
