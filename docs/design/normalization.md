# EventStyle — Data Normalization and Logical Design

## 1. Introduction

The objective of this document is to transform the RentTheRunway Clothing Fit Feedback dataset into related relational tables in Third Normal Form (3NF).

The design is based on the original dataset, the data quality assessment and the business requirements identified during Phase I.

The original dataset contains 192,544 records and 15 distinct attributes.

## 2. Entity Identification

### 2.1 Identified Entities

| Entity | Description |
|---|---|
| CUSTOMER | Represents a unique customer identity. |
| CUSTOMER_MEASUREMENT | Stores customer measurement and profile observations. |
| PRODUCT | Represents a clothing product or design. |
| CATEGORY | Represents a clothing classification. |
| PRODUCT_CATEGORY | Resolves the many-to-many relationship between products and categories. |
| PRODUCT_VARIANT | Represents a product and size combination. |
| OCCASION | Represents the purpose for which clothing was rented. |
| REVIEW | Represents customer feedback about a product variant. |

### 2.2 Justification of Entity Separation

**CUSTOMER**

The dataset contains 105,571 distinct customer identifiers. Customer identity is separated from review information to avoid unnecessary repetition.

**CUSTOMER_MEASUREMENT**

Customer measurements are separated to support measurement history and future changes. Historical measurement dates are not available in the source dataset and must not be fabricated.

**PRODUCT**

The dataset contains 5,850 distinct product identifiers. Products exist independently of individual customer reviews.

**CATEGORY and PRODUCT_CATEGORY**

Five products are associated with multiple category labels. The proposed business model supports multiple classifications through a junction table. Potential categorization errors remain subject to investigation.

**PRODUCT_VARIANT**

A total of 5,404 products are associated with multiple size codes. Product-size combinations are therefore represented separately from product identity.

**OCCASION**

Rental occasions are represented as controlled classifications to support consistent categorization and outfit recommendations.

**REVIEW**

Reviews connect customers to product variants and contain feedback attributes. A surrogate identifier is proposed because the source dataset does not provide a unique review identifier.


### 2.3 Entity Relationships

| Parent entity | Related entity | Relationship |
|---|---|---|
| CUSTOMER | CUSTOMER_MEASUREMENT | One-to-many |
| CUSTOMER_MEASUREMENT | REVIEW | One-to-many; mandatory measurement reference |
| PRODUCT | PRODUCT_VARIANT | One-to-many |
| PRODUCT | PRODUCT_CATEGORY | One-to-many |
| CATEGORY | PRODUCT_CATEGORY | One-to-many |
| PRODUCT_VARIANT | REVIEW | One-to-many |
| CATEGORY | REVIEW | One-to-many |
| OCCASION | REVIEW | One-to-many; optional occasion reference |

Customer identity is retrieved through CUSTOMER_MEASUREMENT rather than being stored redundantly in REVIEW.

The many-to-many relationship between PRODUCT and CATEGORY is resolved through PRODUCT_CATEGORY.

### 2.4 Design Scope and Limitations

The identified entities represent information supported by the real dataset and relevant business requirements.

Operational entities such as reservations, payments, physical inventory and rental returns will be designed separately based on the Phase I business process.

The proposed entities and relationships remain subject to verification during normalization.

No raw data has been modified during entity identification.

## 3. Original Data Structure (UNF)

### 3.1 Raw Dataset Structure

The original dataset is stored in JSON Lines (JSONL) format. Each line contains a JSON object representing a clothing rental review.

The dataset contains 192,544 records and 15 distinct attributes.

The original logical structure is represented as:

```text
RAW_CLOTHING_REVIEW (
    user_id,
    item_id,
    age,
    height,
    weight,
    bust size,
    body type,
    category,
    size,
    rented for,
    fit,
    rating,
    review_date,
    review_summary,
    review_text
)
```

The source does not provide an explicit primary key for individual reviews.

### 3.2 Representative Real Records

Five representative records were selected from the original dataset to demonstrate repeated customer identities, product identities, product sizes, category associations and missing attributes.

The following tables display different attribute groups from the same five original records. Source line numbers are external references used for traceability and are not original JSON attributes.

#### Customer and Product Information

| Source line | user_id | item_id | category | size |
|---:|---|---|---|---:|
| 185 | 585892 | 2130194 | pullover | 8 |
| 491 | 585892 | 2915685 | sweater | 8 |
| 5246 | 80528 | 1788819 | maxi | 20 |
| 5914 | 469514 | 1788819 | dress | 16 |
| 10129 | 872154 | 1788819 | maxi | 16 |

#### Customer Measurement Information

| Source line | age | height | weight | bust size | body type |
|---:|---|---|---|---|---|
| 185 | 47 | 5' 3" | 115lbs | Missing | straight & narrow |
| 491 | 47 | 5' 3" | 115lbs | Missing | straight & narrow |
| 5246 | 32 | 5' 4" | Missing | Missing | athletic |
| 5914 | 23 | 5' 5" | 155lbs | Missing | Missing |
| 10129 | 49 | 5' 6" | Missing | 36a | Missing |

#### Review and Occasion Information

| Source line | rented for | fit | rating | review_date |
|---:|---|---|---|---|
| 185 | everyday | large | 8 | October 13, 2016 |
| 491 | work | fit | 8 | January 31, 2017 |
| 5246 | party | small | 10 | June 26, 2017 |
| 5914 | vacation | fit | 10 | March 22, 2017 |
| 10129 | wedding | fit | 10 | October 11, 2017 |

The review_summary and review_text attributes are retained in the original dataset but their values are omitted from the published examples to minimize unnecessary redistribution of user-generated content.

"Missing" represents an absent source attribute, not a literal value stored in the original dataset.

### 3.3 Observed Structural Characteristics

1. Customer 585892 appears in two reviews associated with different products.
2. Product 1788819 appears in multiple reviews with different size codes.
3. Product 1788819 is associated with both dress and maxi category labels.
4. Customer measurement information is repeated across some reviews.
5. Some customer measurement attributes are absent.
6. Individual reviews do not have explicit unique identifiers.

### 3.4 Initial Normalization Assessment

Unlike conventional unnormalized structures containing nested objects or repeating groups, the original dataset consists of flat JSON objects containing scalar values.

Consequently, the transition to First Normal Form will focus on establishing a relational representation with uniquely identifiable rows and atomic attributes.

Repeated information across different records will be investigated through functional dependency analysis during subsequent normalization stages.

No raw records have been cleaned, deleted or modified at this stage.

## 4. First Normal Form (1NF)

### 4.1 Objective

The objective of First Normal Form is to establish a relational structure containing atomic attribute values without nested repeating groups.

Each review record must also be uniquely identifiable.

### 4.2 Assessment of the Original Structure

The original JSON Lines dataset already contains flat objects with scalar attribute values. No nested arrays or repeating groups were identified.

Therefore, no repeating-group decomposition is required at this stage.

Missing source attributes are represented as NULL in the proposed relational structure.

Numeric measurements and dates represented as strings require conversion during the implementation phase but do not automatically constitute violations of First Normal Form.

### 4.3 Primary Key Identification

The original dataset does not provide a unique review identifier.

The user_id attribute cannot serve as the primary key because a customer can submit multiple reviews.

Similarly, item_id cannot serve as the primary key because a product can receive multiple reviews.

The uniqueness of combinations involving customer identifiers, product identifiers and review dates has not been established.

A surrogate primary key named review_id is therefore introduced.

### 4.4 First Normal Form Relation

```text
CLOTHING_REVIEW_1NF (
    review_id [PK],
    user_id,
    item_id,
    age,
    height,
    weight,
    bust_size,
    body_type,
    category,
    size,
    rented_for,
    fit,
    rating,
    review_date,
    review_summary,
    review_text
)
```

Attribute names containing spaces have been standardized for the proposed relational structure.

### 4.5 Representative Records in 1NF

#### Customer and Product Attributes

| review_id (PK) | user_id | item_id | category | size |
|---:|---|---|---|---:|
| 1 | 585892 | 2130194 | pullover | 8 |
| 2 | 585892 | 2915685 | sweater | 8 |
| 3 | 80528 | 1788819 | maxi | 20 |
| 4 | 469514 | 1788819 | dress | 16 |
| 5 | 872154 | 1788819 | maxi | 16 |

#### Customer Measurement Attributes

| review_id | age | height | weight | bust_size | body_type |
|---:|---|---|---|---|---|
| 1 | 47 | 5' 3" | 115lbs | NULL | straight & narrow |
| 2 | 47 | 5' 3" | 115lbs | NULL | straight & narrow |
| 3 | 32 | 5' 4" | NULL | NULL | athletic |
| 4 | 23 | 5' 5" | 155lbs | NULL | NULL |
| 5 | 49 | 5' 6" | NULL | 36a | NULL |

#### Review Attributes

| review_id | rented_for | fit | rating | review_date |
|---:|---|---|---|---|
| 1 | everyday | large | 8 | October 13, 2016 |
| 2 | work | fit | 8 | January 31, 2017 |
| 3 | party | small | 10 | June 26, 2017 |
| 4 | vacation | fit | 10 | March 22, 2017 |
| 5 | wedding | fit | 10 | October 11, 2017 |

The tables above are separate presentations of attribute groups belonging to the same logical relation. They are not separate database tables.

Review summaries and review texts remain part of the relation but are omitted from the published examples.

### 4.6 Source Record Traceability

| Generated review_id | Original source line |
|---:|---:|
| 1 | 185 |
| 2 | 491 |
| 3 | 5246 |
| 4 | 5914 |
| 5 | 10129 |

The generated identifiers are illustrative identifiers used for the normalization demonstration.

### 4.7 Functional Dependency

The introduced primary key establishes the following functional dependency:

```text
review_id → all remaining review attributes
```

Every review identifier uniquely determines the attributes of its associated record.

### 4.8 Justification of Transformation

No repeating-group dependency was removed because the original dataset already contains scalar values without nested repeating groups.

The transformation establishes a relational representation with uniquely identifiable rows, consistent attribute names and explicit representation of missing values.

All original attributes are retained.

The 189 duplicate record occurrences identified during data profiling remain a data quality concern. Their actual treatment is deferred to Phase IV.

No original dataset records have been modified or deleted.

The proposed relation satisfies First Normal Form.

## 5. Second Normal Form (2NF)

### 5.1 Objective

The objective of Second Normal Form is to eliminate partial functional dependencies.

A relation satisfies Second Normal Form when it is already in First Normal Form and every non-prime attribute is fully functionally dependent on every candidate key.

### 5.2 Primary Key Analysis

The relation established during First Normal Form uses review_id as its primary key.

The primary key consists of a single attribute.

No alternative composite candidate key has been established from the original dataset.

### 5.3 Partial Dependency Assessment

The following functional dependency was established during First Normal Form:

```text
review_id → all remaining review attributes
```

Because the established candidate key consists of a single attribute, no partial dependency on a proper subset of that key exists.

Consequently, no decomposition is required to achieve Second Normal Form under the current key assumptions.

### 5.4 Second Normal Form Relation

```text
CLOTHING_REVIEW_2NF (
    review_id [PK],
    user_id,
    item_id,
    age,
    height,
    weight,
    bust_size,
    body_type,
    category,
    size,
    rented_for,
    fit,
    rating,
    review_date,
    review_summary,
    review_text
)
```

### 5.5 Representative Records in 2NF

| review_id (PK) | user_id | item_id | category | size | rating |
|---:|---|---|---|---:|---:|
| 1 | 585892 | 2130194 | pullover | 8 | 8 |
| 2 | 585892 | 2915685 | sweater | 8 | 8 |
| 3 | 80528 | 1788819 | maxi | 20 | 10 |
| 4 | 469514 | 1788819 | dress | 16 | 10 |
| 5 | 872154 | 1788819 | maxi | 16 | 10 |

The table displays selected attributes from the same five source records used during First Normal Form.

All remaining attributes and values are retained unchanged as documented in Section 4.5.

### 5.6 Justification of Transformation

No partial dependency was removed because none was identified with respect to the established single-attribute candidate key.

The relational structure therefore remains unchanged between First Normal Form and Second Normal Form.

### 5.7 Remaining Data Redundancy

Although the relation satisfies Second Normal Form under the established key assumptions, redundancy remains.

For example, customer 585892 appears in multiple reviews with repeated customer profile and measurement values.

Product 1788819 also appears in multiple reviews with different size codes and category labels.

These observations require further functional dependency analysis and consideration of the business rules.

The remaining dependencies and entity relationships will be evaluated during Third Normal Form.

No original dataset records have been modified or deleted.

## 6. Third Normal Form (3NF)

### 6.1 Objective

Third Normal Form aims to eliminate inappropriate functional dependencies between attributes and reduce redundancy.

A relation satisfies Third Normal Form when, for every non-trivial functional dependency X → A, either X is a superkey or A is a prime attribute.

The transformation also considers independent business entities, many-to-many relationships and the operational requirements established during Phase I.

### 6.2 Functional Dependency Analysis

The data relationship assessment established the following observations:

| Potential dependency | Assessment |
|---|---|
| user_id → age | No conflicting populated values observed |
| user_id → weight | No conflicting populated values observed |
| item_id → category | Does not hold |
| item_id → size | Does not hold |
| (item_id, size) → category | Does not hold |
| review_id → remaining review attributes | Established through the generated identifier |

Observed dependencies within the current dataset do not necessarily represent permanent business rules.

Customer measurements can change over time. Therefore, customer identity and measurement observations are represented separately.

Product identifiers do not uniquely determine size or category, requiring separate modeling of product variants and category associations.

### 6.3 Proposed Third Normal Form Relations

The proposed logical relations are:

```text
CUSTOMER (
    customer_id [PK]
)

CUSTOMER_MEASUREMENT (
    measurement_id [PK],
    customer_id [FK],
    observation_date,
    age,
    height,
    weight,
    bust_size,
    body_type
)

PRODUCT (
    product_id [PK]
)

CATEGORY (
    category_id [PK],
    category_name [UNIQUE]
)

PRODUCT_CATEGORY (
    product_id [PK, FK],
    category_id [PK, FK]
)

PRODUCT_VARIANT (
    variant_id [PK],
    product_id [FK],
    size_code,
    UNIQUE(product_id, size_code)
)

OCCASION (
    occasion_id [PK],
    occasion_name [UNIQUE]
)

REVIEW (
    review_id [PK],
    measurement_id [FK],
    variant_id [FK],
    category_id [FK],
    occasion_id [FK],
    fit,
    rating,
    review_date,
    review_summary,
    review_text
)
```

### 6.4 Representative Real Records in 3NF

The following relations are populated using the same five source records presented in Sections 3, 4 and 5.

Generated identifiers are used for demonstration purposes.

#### CUSTOMER

| customer_id (PK) |
|---|
| 585892 |
| 80528 |
| 469514 |
| 872154 |

#### CUSTOMER_MEASUREMENT

| measurement_id (PK) | customer_id (FK) | age | height | weight | bust_size | body_type |
|---:|---|---:|---|---|---|---|
| 1 | 585892 | 47 | 5' 3" | 115lbs | NULL | straight & narrow |
| 2 | 80528 | 32 | 5' 4" | NULL | NULL | athletic |
| 3 | 469514 | 23 | 5' 5" | 155lbs | NULL | NULL |
| 4 | 872154 | 49 | 5' 6" | NULL | 36a | NULL |

The observation_date attribute is NULL for all four imported snapshots because the original measurement dates are unknown.

Reviews 1 and 2 reference the same measurement snapshot because their customer identifier and reported profile values are identical.

This represents shared reported values, not proof that the measurements originated from the same fitting appointment.

#### PRODUCT

| product_id (PK) |
|---|
| 2130194 |
| 2915685 |
| 1788819 |

#### CATEGORY

| category_id (PK) | category_name |
|---:|---|
| 1 | pullover |
| 2 | sweater |
| 3 | maxi |
| 4 | dress |

#### PRODUCT_CATEGORY

| product_id (PK, FK) | category_id (PK, FK) |
|---|---:|
| 2130194 | 1 |
| 2915685 | 2 |
| 1788819 | 3 |
| 1788819 | 4 |

The composite primary key prevents duplicate product-category associations.

#### PRODUCT_VARIANT

| variant_id (PK) | product_id (FK) | size_code |
|---:|---|---:|
| 1 | 2130194 | 8 |
| 2 | 2915685 | 8 |
| 3 | 1788819 | 20 |
| 4 | 1788819 | 16 |

The combination of product_id and size_code constitutes an alternative candidate key.

#### OCCASION

| occasion_id (PK) | occasion_name |
|---:|---|
| 1 | everyday |
| 2 | work |
| 3 | party |
| 4 | vacation |
| 5 | wedding |

#### REVIEW

Relationship attributes:

| review_id (PK) | measurement_id (FK) | variant_id (FK) | category_id (FK) | occasion_id (FK) |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 |
| 2 | 1 | 2 | 2 | 2 |
| 3 | 2 | 3 | 3 | 3 |
| 4 | 3 | 4 | 4 | 4 |
| 5 | 4 | 4 | 3 | 5 |

Feedback attributes:

| review_id | fit | rating | review_date |
|---:|---|---|---|
| 1 | large | 8 | October 13, 2016 |
| 2 | fit | 8 | January 31, 2017 |
| 3 | small | 10 | June 26, 2017 |
| 4 | fit | 10 | March 22, 2017 |
| 5 | fit | 10 | October 11, 2017 |

Both attribute groups belong to the same REVIEW relation.

The review_summary and review_text attributes are retained in the proposed relation but their values are omitted from the published examples.

### 6.5 Functional Dependencies of the Proposed Relations

| Relation | Determinant | Dependent attributes |
|---|---|---|
| CUSTOMER | customer_id | No non-key attributes |
| CUSTOMER_MEASUREMENT | measurement_id | customer_id, observation_date, age, height, weight, bust_size, body_type |
| PRODUCT | product_id | No non-key attributes |
| CATEGORY | category_id | category_name |
| CATEGORY | category_name | category_id |
| PRODUCT_CATEGORY | (product_id, category_id) | No non-key attributes |
| PRODUCT_VARIANT | variant_id | product_id, size_code |
| PRODUCT_VARIANT | (product_id, size_code) | variant_id |
| OCCASION | occasion_id | occasion_name |
| OCCASION | occasion_name | occasion_id |
| REVIEW | review_id | measurement_id, variant_id, category_id, occasion_id and feedback attributes |

Under the proposed candidate keys and declared business dependencies, each relation satisfies Third Normal Form.

### 6.6 Justification of Entity Separation

| Separation | Dependency or design justification |
|---|---|
| CUSTOMER | Establishes an independent customer identity that can be referenced by multiple measurement snapshots. |
| CUSTOMER_MEASUREMENT | Separates measurement observations from review feedback and avoids storing customer and measurement attributes redundantly alongside measurement identifiers. |
| PRODUCT | Establishes an independent product identity. |
| PRODUCT_VARIANT | Represents multiple sizes per product and avoids redundant storage of product and size attributes alongside variant identifiers in REVIEW. |
| CATEGORY | Separates classification labels from their generated identifiers to support controlled classification. |
| PRODUCT_CATEGORY | Resolves the proposed many-to-many relationship between products and categories. |
| OCCASION | Separates rental-purpose labels from their generated identifiers to support controlled classifications. |
| REVIEW | Retains feedback attributes and references the related entities. |

The following transitive dependencies would arise if the corresponding attributes were redundantly retained in REVIEW after introducing the related identifiers:

```text
review_id → measurement_id → customer_id

review_id → measurement_id → measurement attributes

review_id → variant_id → product_id, size_code

review_id → category_id → category_name

review_id → occasion_id → occasion_name
```

The proposed design avoids these dependencies by storing descriptive attributes in their associated relations.

Not every entity separation represents the removal of a transitive dependency from the original dataset. Some separations are introduced to support independent entities, controlled classifications, measurement history and many-to-many relationships.

### 6.7 Source Record Reconstruction

Source line 10129 is represented by review_id 5.

Its information is reconstructed through the following associations:

| Relation | Referenced record | Retrieved information |
|---|---|---|
| REVIEW | review_id = 5 | Feedback, review date and related identifiers |
| CUSTOMER_MEASUREMENT | measurement_id = 4 | Age 49, height 5' 6", bust size 36a and missing weight and body type |
| CUSTOMER | customer_id = 872154 | Customer identity |
| PRODUCT_VARIANT | variant_id = 4 | Product 1788819, size code 16 |
| PRODUCT | product_id = 1788819 | Product identity |
| CATEGORY | category_id = 3 | maxi |
| PRODUCT_CATEGORY | (1788819, 3) | Recorded product-category association |
| OCCASION | occasion_id = 5 | wedding |

The original review information can be logically reconstructed through these relationships without selecting unrelated category associations.

The recorded category is retained directly through REVIEW.category_id to distinguish reviews associated with different categories of the same product variant.

### 6.8 Integrity Requirements

The following integrity requirements must be enforced during implementation:

- Every review must reference a valid customer measurement snapshot.
- Individual measurement attributes may contain NULL.
- Every review must reference a valid product variant.
- Every recorded review category must belong to the associated product.
- Product-size combinations must be unique.
- Product-category combinations must be unique.
- Category and occasion names must be unique within their respective relations.
- Rental occasion references may contain NULL when the source value is missing.
- Actual measurement dates must not be fabricated.

### 6.9 Normalization Summary

| Normal form | Transformation |
|---|---|
| UNF | Examined the original JSON Lines structure. |
| 1NF | Established atomic relational attributes and introduced a unique review identifier. |
| 2NF | Established that no partial dependencies exist under the declared single-attribute candidate key. |
| 3NF | Organized information into eight related relations, avoiding redundant dependencies and resolving many-to-many relationships. |

The proposed design preserves the information required to reconstruct the representative source records.

Full-dataset migration and reconstruction testing will be performed during Phase IV.

No original dataset records have been modified or deleted during normalization.

## 7. Field Mapping and Cleaning Checklist

### 7.1 Objective

This section establishes the mapping between the 15 original dataset attributes and the proposed normalized relational tables.

It identifies the required transformations and data quality treatments to be implemented during Phase IV.

No actual data cleaning or migration is performed during this phase.

### 7.2 Raw-to-Target Field Mapping

| Raw field | Target table | Target column | Required transformation |
|---|---|---|---|
| user_id | CUSTOMER | customer_id | Preserve original identifier as text. |
| item_id | PRODUCT | product_id | Preserve original identifier as text. |
| age | CUSTOMER_MEASUREMENT | age | Convert numeric string to integer. |
| height | CUSTOMER_MEASUREMENT | height | Convert feet and inches to total inches. |
| weight | CUSTOMER_MEASUREMENT | weight | Remove the lbs suffix and convert to a numeric value expressed in pounds. |
| bust size | CUSTOMER_MEASUREMENT | bust_size | Standardize surrounding whitespace while preserving the sizing label. |
| body type | CUSTOMER_MEASUREMENT | body_type | Preserve reported classification and investigate inconsistent labels. |
| category | CATEGORY | category_name | Resolve the category label to its corresponding category identifier. |
| size | PRODUCT_VARIANT | size_code | Preserve the original integer size code. |
| rented for | OCCASION | occasion_name | Resolve the rental purpose to its corresponding occasion identifier. |
| fit | REVIEW | fit | Preserve and validate the reported fit classification. |
| rating | REVIEW | rating | Convert numeric string to numeric value. |
| review_date | REVIEW | review_date | Convert textual date to DATE. |
| review_summary | REVIEW | review_summary | Preserve textual feedback, subject to privacy assessment. |
| review_text | REVIEW | review_text | Preserve textual feedback, subject to privacy assessment. |

All 15 original attributes are mapped to the proposed relational design. No complete source field is currently designated for removal.

### 7.3 Relationship Mapping

Some source attributes also establish relationships between the normalized entities.

| Source information | Target relationship | Mapping rule |
|---|---|---|
| user_id and measurement attributes | CUSTOMER_MEASUREMENT.customer_id | Associate the measurement snapshot with its customer. |
| item_id and size | PRODUCT_VARIANT | Identify or create the unique product-size combination. |
| item_id and category | PRODUCT_CATEGORY | Establish the observed product-category association. |
| Customer measurement snapshot | REVIEW.measurement_id | Reference the matching measurement snapshot. |
| item_id and size | REVIEW.variant_id | Reference the corresponding product variant. |
| category | REVIEW.category_id | Preserve the category recorded in the original review. |
| rented for | REVIEW.occasion_id | Reference the corresponding occasion, or NULL if missing. |

The original product and customer identifiers remain accessible through their associated relations.

### 7.4 Generated Attributes

| Generated attribute | Purpose |
|---|---|
| measurement_id | Uniquely identifies a customer measurement snapshot. |
| category_id | Uniquely identifies a clothing category. |
| variant_id | Uniquely identifies a product-size combination. |
| occasion_id | Uniquely identifies a rental occasion. |
| review_id | Uniquely identifies a review record. |
| observation_date | Records the measurement date when known. |

Historical measurement dates are unavailable in the original dataset. Consequently, observation_date will remain NULL for imported snapshots.

Generated identifiers will be assigned during implementation and must not be presented as original source attributes.

Original source line numbers will be retained in migration tracking records to support traceability and validation.

### 7.5 Data Conversion Examples

| Attribute | Original value | Proposed converted value |
|---|---|---|
| age | "47" | 47 |
| rating | "8" | 8 |
| height | 5' 3" | 63 inches |
| weight | "115lbs" | 115 pounds |
| bust size | "36a" | "36a" |
| size | 16 | 16 |
| review_date | "October 13, 2016" | 2016-10-13 |
| Missing weight | Absent attribute | NULL |

These examples illustrate the proposed conversions. They do not represent modifications to the original dataset.

### 7.6 Missing Value Treatment

| Attribute | Missing records | Proposed treatment |
|---|---:|---|
| age | 960 | Store NULL. |
| body type | 14,637 | Store NULL. |
| bust size | 18,411 | Store NULL. |
| height | 677 | Store NULL. |
| rating | 82 | Store NULL. |
| rented for | 10 | Allow a NULL occasion reference. |
| review_summary | 16 | Store NULL. |
| review_text | 2 | Store NULL. |
| weight | 29,982 | Store NULL. |

Missing measurements will not be replaced with zero, averages or fabricated values.

Missing attributes, explicit null values, empty strings and whitespace-only strings will be represented consistently as NULL in the target database.

### 7.7 Duplicate Record Treatment

The data quality assessment identified 189 duplicate record occurrences beyond their first occurrence.

During Phase IV:

- Verify duplicate candidates using all original attributes.
- Retain one occurrence of confirmed redundant records in the target database.
- Preserve source references and record the excluded occurrences in the migration log.
- Retain legitimate repeated reviews that contain different information.

The original raw dataset must remain unchanged.

### 7.8 Domain Validation and Suspicious Values

| Identified issue | Affected records | Proposed treatment |
|---|---:|---|
| Age equal to zero | 24 | Investigate potential placeholder values. |
| Childhood ages (1–12) | 40 | Perform contextual verification. |
| Teenage ages (13–17) | 227 | Retain unless evidence establishes an error. |
| Ages 101–120 | 65 | Investigate unusually high values. |
| Ages above 120 | 0 | No corrective action currently required. |

Suspicious values will not automatically be deleted or replaced.

Where a value is established to be invalid but its correct value cannot be determined, a NULL representation may be considered, with the original value preserved in migration evidence.

The screening thresholds are exploratory validation rules rather than established customer eligibility restrictions.

### 7.9 Categorical Standardization

| Observed issue | Record count | Proposed treatment |
|---|---:|---|
| trouser | 55 | Investigate possible equivalence with trousers. |
| trousers | 18 | Investigate possible singular/plural inconsistency. |
| for | 7 | Investigate ambiguous clothing classification. |
| tee | 22 | Investigate possible equivalence with t-shirt. |
| t-shirt | 13 | Investigate possible synonymous classification. |
| party: cocktail | 1 | Investigate whether it should be standardized to party. |

Categorical labels will only be merged or replaced when their intended meanings have been established.

Otherwise, their original values will be preserved.

### 7.10 Product Category Exceptions

Five product identifiers have multiple observed category labels.

These associations will be investigated before migration. Legitimate multiple classifications will be represented through PRODUCT_CATEGORY.

Each review will retain its recorded category association.

The migration process must ensure that REVIEW.category_id belongs to the product associated with REVIEW.variant_id.

### 7.11 Measurement Snapshot Treatment

Customer measurement snapshots may be shared between imported reviews when their customer identifiers and all reported profile values are identical, including equivalent missing values.

Different reported measurement values must be preserved in separate snapshots.

Shared historical snapshots must not be overwritten when new measurements are recorded.

Actual fitting dates must not be fabricated from review dates.

### 7.12 Privacy and Data Protection

The source dataset uses customer identifiers rather than dedicated customer names or contact attributes.

However, the identifiers are not assumed to establish complete anonymity, and review summaries and review texts may contain personal information.

Before migration and publication, identifying information must be assessed and appropriately anonymized in the derived data.

The original raw dataset must remain preserved separately.

The dataset's redistribution licence has not been explicitly established. The original download link is provided instead of publishing the raw dataset.

### 7.13 Phase IV Cleaning and Migration Checklist

- [ ] Verify the raw dataset against its original file fingerprint.
- [ ] Review personal information and anonymization requirements.
- [ ] Standardize missing values.
- [ ] Verify and resolve duplicate records.
- [ ] Convert ages and ratings to numeric values.
- [ ] Convert height to total inches.
- [ ] Extract numeric weight values in pounds.
- [ ] Preserve clothing and bust size codes.
- [ ] Convert review dates to DATE.
- [ ] Investigate suspicious age observations.
- [ ] Resolve confirmed categorical inconsistencies.
- [ ] Investigate product-category exceptions.
- [ ] Generate unique identifiers for target entities.
- [ ] Establish customer and measurement associations.
- [ ] Establish product-size combinations.
- [ ] Establish product-category associations.
- [ ] Resolve review foreign key references.
- [ ] Verify mandatory and optional relationships.
- [ ] Validate record counts and migration exceptions.
- [ ] Reconstruct representative source records from the normalized tables.
- [ ] Confirm that the original dataset remains unchanged.

All cleaning decisions, transformations and migration exceptions must be documented.

The execution of this checklist is deferred to Phase IV.