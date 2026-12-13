
import json
import csv
import re
from pathlib import Path
from datetime import datetime

BASE = Path(r"C:\Ishimwe_29129_EventStyleProject")
SOURCE = BASE / "data/raw/data.json.json"
OUT = BASE / "data/processed"
OUT.mkdir(parents=True, exist_ok=True)


def clean(v):
    if v is None or str(v).strip() == "":
        return None
    return str(v).strip()


def number(v):
    v = clean(v)
    if v is None:
        return None
    match = re.search(r"\d+(?:\.\d+)?", v)
    return float(match.group()) if match else None


def height_inches(v):
    v = clean(v)
    if not v:
        return None
    m = re.search(r"(\d+)\s*'\s*(\d+)", v)
    return int(m.group(1)) * 12 + int(m.group(2)) if m else None


def parse_date(v):
    v = clean(v)
    if not v:
        return None
    for fmt in ("%B %d, %Y", "%b %d, %Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(v, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    return None


def save(name, rows, fields):
    with open(OUT / name, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


customers = {}
products = {}
categories = {}
occasions = {}
variants = {}
product_categories = set()
measurements = []
reviews = []
rejected = []

review_id = 0
variant_id = 0

with open(SOURCE, encoding="utf-8") as f:
    for line_no, line in enumerate(f, 1):
        try:
            r = json.loads(line)

            user = clean(r.get("user_id"))
            item = clean(r.get("item_id"))
            cat = clean(r.get("category"))
            fit = clean(r.get("fit"))
            size = number(r.get("size"))
            date = parse_date(r.get("review_date"))

            if any(x is None for x in [user, item, cat, fit, size, date]):
                raise ValueError("Missing required field")

            if fit not in ("fit", "small", "large"):
                raise ValueError("Invalid fit")

            rating_raw = clean(r.get("rating"))
            rating_num = number(rating_raw)
            rating = int(rating_num) if rating_num is not None else None

            if rating is not None and not 1 <= rating <= 10:
                raise ValueError("Invalid rating")

            age_num = number(r.get("age"))
            age = int(age_num) if age_num is not None else None

            customers.setdefault(user, {"customer_id": user})
            products.setdefault(item, {"product_id": item})

            if cat not in categories:
                categories[cat] = {
                    "category_id": len(categories) + 1,
                    "category_name": cat
                }

            cat_id = categories[cat]["category_id"]
            product_categories.add((item, cat_id))

            variant_key = (item, int(size))
            if variant_key not in variants:
                variant_id += 1
                variants[variant_key] = {
                    "variant_id": variant_id,
                    "product_id": item,
                    "size_code": int(size)
                }

            occasion = clean(r.get("rented for"))
            occasion_id = None

            if occasion:
                if occasion not in occasions:
                    occasions[occasion] = {
                        "occasion_id": len(occasions) + 1,
                        "occasion_name": occasion
                    }
                occasion_id = occasions[occasion]["occasion_id"]

            review_id += 1

            measurements.append({
                "measurement_id": review_id,
                "customer_id": user,
                "observation_date": "",
                "age": age,
                "height": height_inches(r.get("height")),
                "weight": number(r.get("weight")),
                "bust_size": clean(r.get("bust size")),
                "body_type": clean(r.get("body type"))
            })

            reviews.append({
                "review_id": review_id,
                "measurement_id": review_id,
                "variant_id": variants[variant_key]["variant_id"],
                "category_id": cat_id,
                "occasion_id": occasion_id,
                "fit": fit,
                "rating": rating,
                "review_date": date,
                "review_summary": clean(r.get("review_summary")),
                "review_text": clean(r.get("review_text"))
            })

        except Exception as e:
            rejected.append({
                "line_number": line_no,
                "reason": str(e)
            })


save("customer.csv", list(customers.values()), ["customer_id"])
save("customer_measurement.csv", measurements,
     ["measurement_id", "customer_id", "observation_date",
      "age", "height", "weight", "bust_size", "body_type"])
save("product.csv", list(products.values()), ["product_id"])
save("category.csv", list(categories.values()),
     ["category_id", "category_name"])
save("product_category.csv",
     [{"product_id": p, "category_id": c}
      for p, c in sorted(product_categories)],
     ["product_id", "category_id"])
save("product_variant.csv", list(variants.values()),
     ["variant_id", "product_id", "size_code"])
save("occasion.csv", list(occasions.values()),
     ["occasion_id", "occasion_name"])
save("review.csv", reviews,
     ["review_id", "measurement_id", "variant_id",
      "category_id", "occasion_id", "fit", "rating",
      "review_date", "review_summary", "review_text"])
save("rejected_records.csv", rejected, ["line_number", "reason"])

print("\nDATA PREPARATION COMPLETE")
print("Customers:", len(customers))
print("Measurements:", len(measurements))
print("Products:", len(products))
print("Categories:", len(categories))
print("Product-category links:", len(product_categories))
print("Product variants:", len(variants))
print("Occasions:", len(occasions))
print("Reviews:", len(reviews))
print("Rejected records:", len(rejected))
print("Output folder:", OUT)
