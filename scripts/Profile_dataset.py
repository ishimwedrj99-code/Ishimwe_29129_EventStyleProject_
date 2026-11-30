import json
from pathlib import Path
from collections import Counter

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET = BASE_DIR / "data" / "raw" / "data.json.json"

fields = set()
populated = Counter()
total_records = 0

with DATASET.open("r", encoding="utf-8") as file:
    for line in file:
        record = json.loads(line)
        total_records += 1

        fields.update(record.keys())

        for field, value in record.items():

            if value is None:
                continue

            if isinstance(value, str) and not value.strip():
                continue

            populated[field] += 1

print("===== MISSING VALUE REPORT =====")
print("Total records:", total_records)

print(f"\n{'Field':<20}{'Missing':>10}{'Percentage':>15}")

for field in sorted(fields):
    missing = total_records - populated[field]
    percentage = missing / total_records * 100

    print(f"{field:<20}{missing:>10}{percentage:>14.2f}%")