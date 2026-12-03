# EventStyle — Logical Data Dictionary

## 1. Introduction

This document defines the entities, attributes, key constraints, optionality and integrity requirements of the EventStyle normalized dataset model.

The logical design is derived from the RentTheRunway Clothing Fit Feedback dataset and the normalization process documented in `normalization.md`.

Oracle-specific data types, column sizes and physical implementation details are deferred until Phase IV.

## 2. Conventions

| Term | Meaning |
|---|---|
| PK | Primary key |
| FK | Foreign key |
| UQ | Unique constraint |
| Required: Yes | A value must be provided |
| Required: No | A missing value is permitted |
| Unique: Yes | The individual attribute must be unique |
| Unique: No | The individual attribute may contain repeated values |
| — | No individual key designation |

Composite constraints are documented separately at the entity level.

## 3. Entity Definitions

### 3.1 CUSTOMER

**Purpose:** Represents distinct customers identified in the original dataset.

| Attribute | Description | Key | Required | Unique | Rules / References |
|---|---|---|---|---|---|
| customer_id | Unique customer identifier | PK | Yes | Yes | Derived from the original user_id attribute. Preserve identifier representation. |

**Relationships:**

- One customer may have zero or many measurement snapshots.
- Each measurement snapshot must belong to exactly one customer.

### 3.2 CUSTOMER_MEASUREMENT

**Purpose:** Stores reported customer profile and measurement information while supporting multiple measurement snapshots for each customer.

| Attribute | Description | Key | Required | Unique | Rules / References |
|---|---|---|---|---|---|
| measurement_id | Unique measurement snapshot identifier | PK | Yes | Yes | Generated identifier. |
| customer_id | Customer associated with the snapshot | FK | Yes | No | References CUSTOMER.customer_id. |
| observation_date | Date on which measurements were recorded, if known | — | No | No | NULL for historical records because actual measurement dates are unavailable. |
| age | Reported customer age | — | No | No | Expressed in completed years. Suspicious values require investigation. |
| height | Reported customer height | — | No | No | Expressed in total inches after conversion. |
| weight | Reported customer weight | — | No | No | Expressed in pounds after conversion. |
| bust_size | Reported bust sizing label | — | No | No | Preserve the original alphanumeric sizing convention. |
| body_type | Reported body classification | — | No | No | Preserve source classification unless a correction is justified. |

**Business rules:**

- Every measurement snapshot must reference an existing customer.
- Individual measurement attributes may be missing.
- Identical historical measurement snapshots belonging to the same customer may be shared between reviews.
- Different reported measurement values must be preserved separately.
- New measurements must not overwrite historical snapshots referenced by existing reviews.
- Measurement dates must not be fabricated from review dates.

### 3.3 PRODUCT

**Purpose:** Represents distinct clothing products identified in the original dataset.

| Attribute | Description | Key | Required | Unique | Rules / References |
|---|---|---|---|---|---|
| product_id | Unique clothing product identifier | PK | Yes | Yes | Derived from the original item_id attribute. Preserve identifier representation. |

**Relationships:**

- One product may have zero or many product variants.
- One product may have zero or many product-category associations.

### 3.4 CATEGORY

**Purpose:** Stores distinct clothing classification labels.

| Attribute | Description | Key | Required | Unique | Rules / References |
|---|---|---|---|---|---|
| category_id | Unique category identifier | PK | Yes | Yes | Generated identifier. |
| category_name | Clothing classification label | UQ | Yes | Yes | Derived from the original category attribute. Ambiguous labels require investigation before standardization. |

**Relationships:**

- One category may be associated with zero or many products through PRODUCT_CATEGORY.
- One category may be referenced by zero or many reviews.

### 3.5 PRODUCT_CATEGORY

**Purpose:** Resolves the many-to-many relationship between products and clothing categories.

| Attribute | Description | Key | Required | Unique | Rules / References |
|---|---|---|---|---|---|
| product_id | Product participating in the association | PK, FK | Yes | No | References PRODUCT.product_id. |
| category_id | Category participating in the association | PK, FK | Yes | No | References CATEGORY.category_id. |

**Table-level constraint:**

```text
PRIMARY KEY (product_id, category_id)
```

**Business rules:**

- Each product-category combination must be unique.
- Both referenced records must exist.
- A product may be associated with multiple categories.
- A category may be associated with multiple products.
- Neither attribute is individually unique.

### 3.6 PRODUCT_VARIANT

**Purpose:** Represents a distinct clothing size variation of a product.

| Attribute | Description | Key | Required | Unique | Rules / References |
|---|---|---|---|---|---|
| variant_id | Unique product variant identifier | PK | Yes | Yes | Generated identifier. |
| product_id | Product associated with the variant | FK | Yes | No | References PRODUCT.product_id. |
| size_code | Clothing size code associated with the variant | — | Yes | No | Preserve the original integer size code. |

**Table-level constraint:**

```text
UNIQUE (product_id, size_code)
```

**Business rules:**

- Every variant must belong to an existing product.
- Each product-size combination must be unique.
- The original size code must not be converted to a different sizing system without verification.
- A product variant represents a product-size combination, not an individual physical garment or stock unit.

### 3.7 OCCASION

**Purpose:** Stores distinct rental purposes reported in the original dataset.

| Attribute | Description | Key | Required | Unique | Rules / References |
|---|---|---|---|---|---|
| occasion_id | Unique occasion identifier | PK | Yes | Yes | Generated identifier. |
| occasion_name | Reported rental purpose | UQ | Yes | Yes | Derived from the original rented for attribute. |

**Business rules:**

- Each occasion name must be unique.
- Missing rental purposes are represented through a NULL occasion reference in REVIEW.
- Unverified categorical inconsistencies must not be automatically merged.

### 3.8 REVIEW

**Purpose:** Stores historical clothing fit feedback and connects the related customer measurement, product variant, category and rental occasion information.

| Attribute | Description | Key | Required | Unique | Rules / References |
|---|---|---|---|---|---|
| review_id | Unique review identifier | PK | Yes | Yes | Generated identifier. |
| measurement_id | Measurement snapshot associated with the review | FK | Yes | No | References CUSTOMER_MEASUREMENT.measurement_id. |
| variant_id | Product variant evaluated in the review | FK | Yes | No | References PRODUCT_VARIANT.variant_id. |
| category_id | Clothing category recorded in the review | FK | Yes | No | References CATEGORY.category_id. |
| occasion_id | Reported purpose for renting the clothing | FK | No | No | References OCCASION.occasion_id when present. |
| fit | Customer's reported assessment of clothing fit | — | Yes | No | Observed values: fit, small and large. |
| rating | Customer's reported numerical rating | — | No | No | Convert to a numeric value. Proposed validation range: 1–10. |
| review_date | Date associated with the review | — | Yes | No | Convert the original textual date during Phase IV. |
| review_summary | Short summary of the customer's feedback | — | No | No | Preserve subject to privacy assessment. |
| review_text | Detailed customer feedback | — | No | No | Preserve subject to privacy assessment. |

**Business rules:**

- Every review must reference a valid measurement snapshot.
- Every review must reference a valid product variant.
- Every review must reference a valid clothing category.
- The recorded category must belong to the product associated with the selected variant.
- The occasion reference is optional.
- Customer identity is retrieved through CUSTOMER_MEASUREMENT.
- Product identity is retrieved through PRODUCT_VARIANT.
- Missing ratings must not be replaced with zero or fabricated values.
- Personal information contained in textual feedback must be assessed before migration and publication.

## 4. Foreign Key Reference Summary

| Child entity | Foreign key | Referenced entity | Referenced attribute | Required |
|---|---|---|---|---|
| CUSTOMER_MEASUREMENT | customer_id | CUSTOMER | customer_id | Yes |
| PRODUCT_VARIANT | product_id | PRODUCT | product_id | Yes |
| PRODUCT_CATEGORY | product_id | PRODUCT | product_id | Yes |
| PRODUCT_CATEGORY | category_id | CATEGORY | category_id | Yes |
| REVIEW | measurement_id | CUSTOMER_MEASUREMENT | measurement_id | Yes |
| REVIEW | variant_id | PRODUCT_VARIANT | variant_id | Yes |
| REVIEW | category_id | CATEGORY | category_id | Yes |
| REVIEW | occasion_id | OCCASION | occasion_id | No |

## 5. Relationship Cardinality and Optionality

| Parent entity | Child entity | Parent cardinality | Child cardinality |
|---|---|---|---|
| CUSTOMER | CUSTOMER_MEASUREMENT | 1..1 | 0..N |
| CUSTOMER_MEASUREMENT | REVIEW | 1..1 | 0..N |
| PRODUCT | PRODUCT_VARIANT | 1..1 | 0..N |
| PRODUCT | PRODUCT_CATEGORY | 1..1 | 0..N |
| CATEGORY | PRODUCT_CATEGORY | 1..1 | 0..N |
| PRODUCT_VARIANT | REVIEW | 1..1 | 0..N |
| CATEGORY | REVIEW | 1..1 | 0..N |
| OCCASION | REVIEW | 0..1 | 0..N |

A cardinality of 1..1 represents exactly one related record, 0..1 represents an optional single record, and 0..N represents zero or many related records.

## 6. Integrity Constraints Summary

### 6.1 Entity Integrity

- Every entity has a primary key.
- Primary key values must be unique and non-null.
- PRODUCT_CATEGORY uses a composite primary key.

### 6.2 Referential Integrity

- Foreign key values must reference existing parent records unless the relationship explicitly permits NULL.
- REVIEW.occasion_id is the only optional foreign key within the current logical model.
- Referenced historical records must not be removed in a manner that leaves orphan records.

### 6.3 Domain Integrity

- Numerical measurements must follow their documented measurement units.
- Clothing size codes must retain their original representation.
- Fit classifications must conform to the established source domain.
- Dates must represent valid calendar dates.
- Missing values must be handled according to the cleaning checklist in `normalization.md`.

### 6.4 Business Integrity

- Duplicate product-category combinations are prohibited.
- Duplicate product-size combinations are prohibited.
- A review's category must belong to its associated product.
- Historical measurement snapshots must remain consistent with their associated reviews.
- Data transformations must remain traceable to the original dataset.

The product-category consistency rule requires additional enforcement beyond the individual foreign key relationships.

## 7. Logical Schema Summary

| Entity | Attributes | Required | Optional |
|---|---:|---:|---:|
| CUSTOMER | 1 | 1 | 0 |
| CUSTOMER_MEASUREMENT | 8 | 2 | 6 |
| PRODUCT | 1 | 1 | 0 |
| CATEGORY | 2 | 2 | 0 |
| PRODUCT_CATEGORY | 2 | 2 | 0 |
| PRODUCT_VARIANT | 3 | 3 | 0 |
| OCCASION | 2 | 2 | 0 |
| REVIEW | 10 | 6 | 4 |
| **Total** | **29** | **19** | **10** |

## 8. Supporting Documentation

- [Normalization and Field Mapping](normalization.md)
- [Logical Entity Relationship Diagram](erd.png)
- [Editable ERD](erd.drawio)
- [Dataset Card](Ishimwe_29129_EventStyleProject/data/dataset_card.md)

## 9. Scope and Future Extension

This data dictionary covers the eight normalized entities derived from the historical clothing fit feedback dataset.

Operational entities supporting rental requests, appointments, quotations, physical inventory, reservations, payments, returns and maintenance are planned as a separate logical extension.

These entities must be validated and incorporated into the implementation blueprint before their corresponding tables are created during Phase IV.

The source dataset does not contain actual EventStyle rental transactions, inventory quantities or payment records. Any operational test data must therefore be clearly identified as synthetic.

Oracle-specific physical design, data type selection, column sizes, constraint implementation and migration validation are deferred until Phase IV.