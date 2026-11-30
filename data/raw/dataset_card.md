# EventStyle — Dataset Card

## 1. Dataset Identification

- **Dataset:** RentTheRunway Clothing Fit Feedback
- **Source:** University of California, San Diego (UCSD) Recommender Systems Datasets
- **Source URL:** https://cseweb.ucsd.edu/~jmcauley/datasets.html#clothing_fit
- **Raw file:** data/raw/data.json.json
- **Format:** JSON Lines (JSONL)
- **Licence:** Pending verification
- **Original collection date:** Pending verification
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

Pending completion of Phase II Task 2.