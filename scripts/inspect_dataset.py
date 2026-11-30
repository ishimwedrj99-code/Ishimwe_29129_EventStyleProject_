
import json
import hashlib
from pathlib import Path

# Locate the original dataset
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET = BASE_DIR / "data" / "raw" / "data.json.json"

total_records = 0
invalid_records = 0
blank_lines = 0
fields = set()

file_hash = hashlib.sha256()

with DATASET.open("rb") as file:

    for line in file:

        file_hash.update(line)

        if not line.strip():
            blank_lines += 1
            continue

        try:
            record = json.loads(line)

            if not isinstance(record, dict):
                raise ValueError("Expected a JSON object")

            total_records += 1
            fields.update(record.keys())

        except (ValueError, UnicodeError):
            invalid_records += 1

print("===== DATASET INSPECTION =====")

print("File:", DATASET.name)
print("File size:", DATASET.stat().st_size, "bytes")
print("Valid records:", total_records)
print("Invalid records:", invalid_records)
print("Blank lines:", blank_lines)
print("Number of fields:", len(fields))

print("\n===== DATASET FIELDS =====")

for field in sorted(fields):
    print(field)

print("\nSHA-256:", file_hash.hexdigest())
