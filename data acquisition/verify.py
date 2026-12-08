"""Verify the acquisition release against the packaged source extracts."""

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
csv.field_size_limit(10_000_000)


def csv_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        yield from csv.DictReader(stream)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def verify():
    manifest = list(csv_rows(ROOT / "catalog/file_manifest.csv"))
    for row in manifest:
        path = ROOT / row["packaged_path"]
        check(path.stat().st_size == int(row["bytes"]), f"Unexpected file size: {path}. Pull the Git LFS file if applicable.")
        with path.open("rb") as stream:
            check(hashlib.file_digest(stream, "sha256").hexdigest() == row["sha256"], f"Hash mismatch: {path}")

    lineage = {row["table"]: row for row in csv_rows(ROOT / "catalog/combined_lineage.csv")}
    source_iterators = {table: iter(csv_rows(ROOT / row["validated_extract"])) for table, row in lineage.items()}
    counts = Counter()
    for row in csv_rows(ROOT / "datasets/combined/combined_dataset.csv"):
        name = row["table_name"]
        counts[name] += 1
        ordinal = counts[name]
        check(row["record_id"] == f"{name}:{ordinal}" and row["source_row"] == str(ordinal), f"Invalid record ID or ordinal in {name}")
        check(row["source_file"] == lineage[name]["envelope_source_file"], f"Unexpected source path in {name}")
        payload = json.loads(row["payload_json"])
        check(payload == next(source_iterators[name], None), f"Payload mismatch: {name}:{ordinal}")
        key = json.loads(row["source_key_json"])
        check(key and all(payload.get(field) == value for field, value in key.items()), f"Candidate key mismatch in {name}:{ordinal}")
    check(counts == {table: int(row["accepted_rows"]) for table, row in lineage.items()}, "Source row counts are inconsistent.")
    check(all(next(source, None) is None for source in source_iterators.values()), "At least one source has records left over.")
    print(f"Verified {sum(counts.values()):,} combined records across {len(counts)} sources and {len(manifest)} file checksums.")


if __name__ == "__main__":
    try:
        verify()
    except (OSError, ValueError, KeyError) as error:
        sys.exit(str(error))
