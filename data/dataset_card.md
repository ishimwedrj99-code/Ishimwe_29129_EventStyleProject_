# EventStyle — Dataset Card

## 1. Dataset Identification

- **Dataset:** RentTheRunway Clothing Fit Feedback
- **Source:** University of California, San Diego (UCSD) Recommender Systems Datasets
- **Source URL:** https://cseweb.ucsd.edu/~jmcauley/datasets.html#clothing_fit
- **Raw file:** data/raw/data.json.json
- **Format:** JSON Lines (JSONL)
- **Licence:** Pending verification
- **Original collection date:** Not explicitly specified
- **Inspection date:** November 30, 2026

## 2. Dataset Statistics

| Property | Value |
|---|---:|
| File size (bytes) | 123,251,881 |
| Valid records | 192,544 |
| Distinct fields | 15 |
| Invalid JSON records | 0 |
| Blank lines | 0 |

## 3. Record Description

Each record represents a clothing rental review containing customer identifiers, clothing product identifiers, reported body measurements, clothing size, rental occasion, fit feedback, rating and review information.

## 4. Relevance to EventStyle

The dataset supports customer profiling, measurement history, clothing categorization, product sizing, rental occasions and customer feedback.

It does not directly provide complete reservation transactions, payment records, physical inventory quantities or delivery records.

## 5. Raw Data Preservation

The original file is retained without modification. Initial inspection was performed using Python in read-only mode.

## 6. Privacy Assessment

The dataset contains numeric user identifiers rather than dedicated customer name or contact fields. Free-text reviews require further assessment for potentially identifying information.

## 7. Data Quality Assessment

### 7.1 Missing Values

A total of 192,544 records were analyzed using a Python profiling script. Absent fields, null values, empty strings and whitespace-only strings were classified as missing values.

| Field | Missing values | Percentage |
|---|---:|---:|
| age | 960 | 0.50% |
| body type | 14,637 | 7.60% |
| bust size | 18,411 | 9.56% |
| category | 0 | 0.00% |
| fit | 0 | 0.00% |
| height | 677 | 0.35% |
| item_id | 0 | 0.00% |
| rating | 82 | 0.04% |
| rented for | 10 | 0.01% |
| review_date | 0 | 0.00% |
| review_summary | 16 | 0.01% |
| review_text | 2 | <0.01% |
| size | 0 | 0.00% |
| user_id | 0 | 0.00% |
| weight | 29,982 | 15.57% |

**Findings:**

- Customer measurement attributes contain the highest proportions of missing values.
- Customer and product identifiers are present in every record.
- Missing measurement and review attributes must be accommodated during database design and data migration.
- No missing values were replaced or removed during this assessment.

### 7.2 Duplicate Record Assessment

Duplicate records were identified by converting each JSON record into a consistent representation and generating a SHA-256 fingerprint. All attributes were included in the comparison.

| Property | Result |
|---|---:|
| Total records | 192,544 |
| Unique records | 192,355 |
| Duplicate records beyond the first occurrence | 189 |
| Duplicate percentage | 0.10% |
| Distinct customer identifiers | 105,571 |
| Distinct product identifiers | 5,850 |

**Findings:**

- The dataset contains 189 repeated records beyond their first occurrence.
- Customer and product identifiers occur across multiple review records.
- Repeated customer or product identifiers alone do not constitute duplicate records.
- No duplicate records were removed during this assessment.

### 7.3 Data Type Assessment

All 192,544 records were examined to identify the data types of populated attributes.

| Finding | Result |
|---|---:|
| Total fields examined | 15 |
| Fields containing string values | 14 |
| Fields containing integer values | 1 |
| Fields containing mixed populated data types | 0 |
| Populated age values stored as text | 191,584 |
| Populated rating values stored as text | 192,462 |
| Populated weight values stored as text | 162,562 |
| Populated height values stored as text | 191,867 |
| Review dates stored as text | 192,544 |

**Findings:**

- The populated values within each field have consistent JSON data types.
- Age and rating are represented as strings despite their numeric meaning.
- Weight and height are represented as textual measurements containing unit notation.
- Review dates are stored as strings and require date conversion.
- Clothing size is already represented as an integer.
- Customer and product identifiers are stored as strings.

### 7.4 Format Consistency Assessment

Populated values were assessed using regular expressions and calendar date validation.

| Field | Values checked | Format issues |
|---|---:|---:|
| age | 191,584 | 0 |
| height | 191,867 | 0 |
| rating | 192,462 | 0 |
| review_date | 192,544 | 0 |
| weight | 162,562 | 0 |

All checked values conform to the expected formats. However, format consistency does not establish the semantic validity of individual values.

#### Categorical Inconsistencies

| Field | Observed value | Records | Issue |
|---|---|---:|---|
| category | trouser | 55 | Potential singular/plural inconsistency |
| category | trousers | 18 | Potential singular/plural inconsistency |
| category | for | 7 | Suspicious category label |
| category | tee | 22 | Potential synonym |
| category | t-shirt | 13 | Potential synonym |
| rented for | party: cocktail | 1 | Potential categorization inconsistency |

The fit attribute contains three distinct values: fit, small and large.

The listed categorical inconsistencies require further investigation before standardization.

**Cleaning status:** Deferred to Phase IV. No values were modified.