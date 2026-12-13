# EventStyle – Event Fashion Management System

## 1. Student Information

- **Name:** Ishimwe Janvier
- **Student ID:** 29129
- **Group:** TUE
- 
- **Oracle PDB:** `TUE_29129_JANVIER_EVTSTYLE_DB`

## 2. Project Description

EventStyle is a database application aimed at assisting clothing vendors in managing their customers' profiles, body measurements, clothing products, clothing sizes, fashion tastes, and customer comments.

The application seeks to assist clothing vendors in understanding their customers, managing product information and making clothing size suggestions based on customer information.

## 3. Problem Statement

Clothing vendors may find it difficult to keep record of customers' measurements, be aware of their customers' preferences, know about sizes of their products and use customers' feedback to make appropriate clothing suggestions for their clients.

EventStyle solves all these problems using a structured relational database and PL/SQL.
## 4. Objectives of the Project

### Objective

To create a database-based system that will enable clothing vendors to effectively manage information about customers, their measurements, products, sizes, and reviews.

### Specific Objectives

1. To store and manage information about customers and their body measurements.
2. To structure information about clothing products, their categories and sizes.
3. To store customers' reviews and clothing fit feedback.
4. To use PL/SQL procedures and functions to carry out database operations.
5. To keep an audit trail of customer review changes.
6. To enable data-based clothing size recommendations.

## 5. Dataset and its Source

**Dataset:** RentTheRunWay Clothing Fit Feedback Dataset.

- **Original source:** [UCSD McAuley Lab – Clothing Fit Dataset](https://cseweb.ucsd.edu/~jmcauley/datasets.html#clothing_fit)
- **Alternative source:** [Kaggle – Clothing Fit Dataset](https://www.kaggle.com/datasets/rmisra/clothing-fit-dataset-for-size-recommendation)
- **File format:** JSON Lines (JSONL)
- **File size:** About 123.25 MB
- **Valid entries:** 192,544
- **Rejected entries while preparing dataset in Python:** 0
- **Documentation of the dataset:** [`data/dataset_card.md`](data/dataset_card.md)

The dataset was processed by Python and converted into the structured CSV format to be loaded into the Oracle database.

**Remark:** The original dataset consists of customer reviews and clothing fit feedback. EventStyle provides organization of this information into normalized relational tables.
## 6. Database Design

EventStyle utilizes a relational database that is built around eight principal entities:

1. CUSTOMER
2. CUSTOMER_MEASUREMENT
3. PRODUCT
4. CATEGORY
5. PRODUCT_CATEGORY
6. PRODUCT_VARIANT
7. OCCASION
8. REVIEW

A relational database design involves the use of primary keys and foreign keys.

### Design Documents

- **Entity Relationship Diagram (ERD):** [docs/design/erd.png](docs/design/erd.png)
- **Modifiable ERD:** [docs/design/erd.drawio](docs/design/erd.drawio)
- **Normalization:** [docs/design/normalization.md](docs/design/normalization.md)
- **Data Dictionary:** [docs/design/Data_dictonary.md](docs/design/Data_dictonary.md)
## 7. How to Run the Project

### Prerequisites

To run the project, make sure that:

- Oracle Database is installed.
- Oracle SQL Developer or SQL*Plus.
- Oracle CDB is accessible with the necessary administrative rights.
- Python is installed for dataset preparation.

### Step 1: Create the Pluggable Database

Execute:

`database/setup/01_create_pdb.sql`

This script creates and opens the EventStyle Pluggable Database (PDB) and saves its state.

### Step 2: Create the Database Administrator

Execute:

`database/setup/02_create_user.sql`

This script creates and sets up the `JANVIER_ADMIN` database user.

### Step 3: Setup Tablespaces

Execute:

`database/setup/03_tablespaces.sql`

This script creates the EventStyle data, index and temporary tablespaces and sets up the respective quotas.

### Step 4: Configure Archive Logging

Execute:

`database/setup/04_archive_log.sql`

This script setups the ARCHIVELOG mode for database recovery.

**Note:** This is an administrative task at CDB level. Read the instructions in the script about the need for backup and use of SYSDBA rights. Do not repeat the execution of this script casually.

### Step 5: Check the Database Configuration

Execute:

`database/setup/05_verify.sql`

This script verifies the PDB, administrator configuration, tablespaces, quotas and archive logging.

### Step 6: Proceed with Database Implementation

After the setup scripts have been run, connect to the EventStyle PDB via `JANVIER_ADMIN` and run the database table creation, data loading and PL/SQL scripts as indicated in their documentation.

**Note:** In case if the PDB and the configuration are already available, do not run the scripts blindly for PDB creation.
## 8. PL/SQL Implementation

EventStyle implements PL/SQL in order to perform database manipulations, obtain information, implement business rules and maintain audit history.

### Stored Procedure

- `ADD_CUSTOMER_REVIEW` – adds customer review based on the latest customer measurement and provided product, size, category and review information.

### Function

- `GET_PRODUCT_AVERAGE_RATING` – computes average rating of the product considering reviews.

### Package

- `PKG_EVENTSTYLE` – collects review operations within one package.
  - `REGISTER_REVIEW` – adds review.
  - `AVERAGE_RATING` – obtains a product average rating.

### Cursors

The following cursors are used in the project:
- Explicit cursor to select product rating summary.
- Parameterized cursor to select reviews by product.

### Database Triggers

- `TRG_REVIEW_CATEGORY_PRODUCT` – verifies that category of a review is related to the product that belongs to selected variant.
- `TRG_REVIEW_AUDIT` – logs insertion, update and deletion of a review in audit table.

### Audit Log

The following columns are included in `REVIEW_AUDIT` audit log table:
- Audit ID
- Review ID
- Action Type
- Action Date
- Database user who performed action
- Old rating
- New rating

## 9. Database Administration and Protection

This section covers database administration and protection related configurations:

- Dedicated EventStyle Pluggable Database.
- Configured database administrator account.
- Data, indexes and temporary tablespaces.
- Tablespaces quotas for the administrator.
- ARCHIVELOG configuration to provide recovery capabilities.
- Review audit logging via database trigger.
- Referential integrity and validation triggers.

**Note:** ARCHIVELOG and RMAN backups provide recovery and high availability facilities but they are not
## 10. Data Pipeline

EventStyle's data pipeline converts the original clothing-fit dataset into the structured information saved in the Oracle database.

### Pipeline Steps

1. **Raw Data Acquisition:** Get the RentTheRunWay dataset in JSONL format.
2. **Data Exploration:** Explore dataset structure, fields, missing data, and duplicates using Python.
3. **Data Preparation:** Prepare the source records using Python.
4. **Data Transformation:** Separate records into structured CSV files for eight database entities.
5. **Data Load to DB:** Load prepared CSV files into Oracle tables.
6. **Data Processing in DB:** Process information using SQL and PL/SQL procedures, functions, packages, cursors, and triggers.
7. **Final Results:** Obtain product ratings, customer reviews, and other relevant information through database queries.

### Implementation Challenges

- Handling missing data in the original dataset.
- Transforming JSONL records into normalized relational tables.
- Maintaining connections between customers, measurements, products, categories, variants, and reviews.
- Processing review records that were not imported by SQL Developer.
- Making sure of consistency of categories and products when registering reviews.

### Possible Improvements

- Automate data extraction and loading instead of manual CSV file imports.
- Improve data validation and recovery of skipped records.
- Implement user-friendly application that connects to the Oracle database.
- Improve role-based access control.
- Implement better clothes-size suggestions based on customers' measurements and clothing-fit experience.

## 11. Innovation

This project attempts to enhance the standard clothing inventory and customer management by using customers' measurements and clothing-fit experience.

The innovation implementation and demonstration will be presented in the `innovation/` directory.