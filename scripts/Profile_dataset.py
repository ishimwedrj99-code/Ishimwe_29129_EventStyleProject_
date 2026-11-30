import re
from datetime import datetime
import hashlib
import json
from pathlib import Path
from collections import Counter , defaultdict

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET = BASE_DIR / "data" / "raw" / "data.json.json"

fields = set()
populated = Counter()
total_records = 0

seen_records = set()
duplicate_count = 0

customers = set()
products = set()
field_types = defaultdict(Counter)

format_issues = Counter()
format_checked = Counter()

invalid_examples = defaultdict(set)

categorical_values = defaultdict(Counter)

patterns = {
    "age": r"[0-9]+",
    "rating": r"[0-9]+(?:\.[0-9]+)?",
    "weight": r"[0-9]+(?:\.[0-9]+)?\s*lbs",
    "height": r"[0-9]+\s*'\s*[0-9]+\s*\""
}

categorical_fields = {
    "category",
    "fit",
    "body type",
    "rented for"
}

suspicious_values = Counter()
suspicious_examples = defaultdict(set)

earliest_date = None
latest_date = None

def flag_suspicious(issue, value):

    suspicious_values[issue] += 1

    if len(suspicious_examples[issue]) < 5:
        suspicious_examples[issue].add(str(value))

product_categories = defaultdict(set)
product_sizes = defaultdict(set)

customer_ages = defaultdict(set)
customer_weights = defaultdict(set)        

with DATASET.open("r", encoding="utf-8") as file:
    for line in file:
        record = json.loads(line)
        total_records += 1
        canonical_record = json.dumps(
            record,
            sort_keys=True,
            ensure_ascii=False,
            separators=(",", ":")
        )

        fingerprint = hashlib.sha256(
            canonical_record.encode("utf-8")
        ).digest()

        if fingerprint in seen_records:
            duplicate_count += 1
        else:
            seen_records.add(fingerprint)

        customers.add(record["user_id"])
        products.add(record["item_id"])
        user_id = record["user_id"]
        item_id = record["item_id"]

        product_categories[item_id].add(
            record["category"]
        )

        product_sizes[item_id].add(
            record["size"]
        )

        age = record.get("age")
        weight = record.get("weight")

        if age is not None and str(age).strip():
            customer_ages[user_id].add(age)

        if weight is not None and str(weight).strip():
            customer_weights[user_id].add(weight)

        fields.update(record.keys())

        for field, value in record.items():

            if value is None:
                continue

            if isinstance(value, str) and not value.strip():
                continue

            populated[field] += 1
            data_type = type(value).__name__
            field_types[field][data_type] += 1
            if field in patterns:

                format_checked[field] += 1

                if not re.fullmatch(
                    patterns[field], str(value)
                ):
                    format_issues[field] += 1

                    if len(invalid_examples[field]) < 5:
                        invalid_examples[field].add(str(value))

            elif field == "review_date":

                format_checked[field] += 1

                try:
                    datetime.strptime(
                        value, "%B %d, %Y"
                    )

                except (ValueError, TypeError):
                    format_issues[field] += 1

                    if len(invalid_examples[field]) < 5:
                        invalid_examples[field].add(str(value))

            if field in categorical_fields:
                categorical_values[field][value] += 1

            if field == "age":

                age = int(value)

                if age == 0:
                    flag_suspicious("Zero age", value)

                elif age < 13:
                    flag_suspicious("Childhood age", value)

                elif age < 18:
                    flag_suspicious("Teenage age", value)

                elif age > 120:
                    flag_suspicious("Age above 120", value)

                elif age > 100:
                    flag_suspicious("Age between 101-120", value)

            elif field == "height":

                measurements = re.findall(r"[0-9]+", value)

                feet = int(measurements[0])
                inches = int(measurements[1])

                total_inches = feet * 12 + inches

                if inches > 11:
                    flag_suspicious("Invalid inches", value)

                if not 48 <= total_inches <= 84:
                    flag_suspicious("Unusual height", value)

            elif field == "size":

                if value < 0:
                    flag_suspicious("Negative size", value)

            elif field == "review_date":

                review_date = datetime.strptime(
                    value, "%B %d, %Y"
                )

                if earliest_date is None or review_date < earliest_date:
                    earliest_date = review_date

                if latest_date is None or review_date > latest_date:
                    latest_date = review_date        

print("===== MISSING VALUE REPORT =====")
print("Total records:", total_records)

print(f"\n{'Field':<20}{'Missing':>10}{'Percentage':>15}")

for field in sorted(fields):
    missing = total_records - populated[field]
    percentage = missing / total_records * 100

    print(f"{field:<20}{missing:>10}{percentage:>14.2f}%")

print("\n===== DUPLICATE RECORD REPORT =====")

print("Total records:", total_records)
print("Unique records:", len(seen_records))
print("Duplicate records:", duplicate_count)

print(
    f"Duplicate percentage: "
    f"{duplicate_count / total_records * 100:.2f}%"
)

print("\n===== ENTITY STATISTICS =====")

print("Distinct customers:", len(customers))
print("Distinct products:", len(products))
print("\n===== DATA TYPE REPORT =====")

for field in sorted(fields):

    print(f"\nField: {field}")

    for data_type, count in field_types[field].items():
        print(f"  {data_type}: {count:,}")

print("\n===== FORMAT CONSISTENCY REPORT =====")

for field in sorted(format_checked):

    print(f"\nField: {field}")
    print("Values checked:", format_checked[field])
    print("Format issues:", format_issues[field])

    if invalid_examples[field]:
        print("Examples:", sorted(invalid_examples[field]))


print("\n===== CATEGORICAL VALUE REPORT =====")

for field in sorted(categorical_values):

    print(f"\nField: {field}")

    for value, count in categorical_values[field].most_common():
        print(f"  {value!r}: {count:,}")        


print("\n===== DOMAIN VALIDATION REPORT =====")

checks = [
    "Zero age",
    "Childhood age",
    "Teenage age",
    "Age between 101-120",
    "Age above 120",
    "Rating outside 1-10",
    "Unusual weight",
    "Invalid inches",
    "Unusual height",
    "Negative size"
]

for issue in checks:

    print(f"\n{issue}: {suspicious_values[issue]:,}")

    if suspicious_examples[issue]:
        print("Examples:", sorted(suspicious_examples[issue]))

print("\n===== REVIEW DATE RANGE =====")

print("Earliest review:", earliest_date)
print("Latest review:", latest_date)

print("\n===== DATA RELATIONSHIP REPORT =====")

relationships = {
    "Products with multiple categories": product_categories,
    "Products with multiple sizes": product_sizes,
    "Customers with multiple ages": customer_ages,
    "Customers with multiple weights": customer_weights
}

for description, mapping in relationships.items():

    multiple_values = {
        identifier: values
        for identifier, values in mapping.items()
        if len(values) > 1
    }

    print(f"\n{description}: {len(multiple_values):,}")
    print("Identifiers assessed:", len(mapping))

    for identifier, values in list(
        multiple_values.items()
    )[:5]:

        print(identifier, ":", sorted(values))