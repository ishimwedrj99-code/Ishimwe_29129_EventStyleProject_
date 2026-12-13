# EventStyle – Fashion Management System

## Innovation Overview

EventStyle is a Streamlit-based fashion management interface connected to an Oracle Database.

The innovation provides a user-friendly interface for exploring fashion products, customer records, reviews and registering new reviews.

## Technologies

- Python
- Streamlit
- Oracle Database
- python-oracledb
- SQL and PL/SQL

## Main Features

1. Dashboard displaying live database statistics.
2. Customer record exploration.
3. Product and product variant exploration.
4. Review browsing and filtering.
5. Review registration through the PL/SQL package `PKG_EVENTSTYLE`.

## Database Connection

The application connects to the `TUE_29129_JANVIER_EVTSTYLE_DB` Oracle PDB using Python's `python-oracledb` driver.

The database password is entered through the application's password input.

## Running the Application

From the project root:

```powershell
.\.venv\Scripts\python.exe -m streamlit run innovation/app.py
```

The Oracle database and listener must be running before launching the application.

## Innovation Value

EventStyle brings database operations into an accessible interface, reducing the need for users to interact directly with SQL commands when exploring and registering fashion reviews.