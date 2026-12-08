# Day 12 — Python & PostgreSQL Integration

A hands-on data engineering exercise demonstrating how Python applications connect to PostgreSQL, load structured records and maintain transaction integrity when database operations fail.

## Objectives

- Connect Python to PostgreSQL using psycopg2.
- Insert individual records and batches using parameterized SQL.
- Load CSV datasets using Python and PostgreSQL COPY.
- Handle database exceptions and protect data through commit and rollback.
- Verify loaded data using SQL counts and aggregate queries.

## Technology stack

Python, PostgreSQL, psycopg2-binary, CSV, SQL, getpass, Git and VS Code.

## Folder structure

```text
postgresql_practise/
├── README.md
├── db_connection.py
├── insert_data.py
├── insert_multiple_data.py
├── transactions.py
├── exception_handling.py
├── batch_exception_handling.py
├── csv_loader.py
├── bulk_csv_loader.py
├── bulk_error_handling.py
└── data/
    ├── employees.csv
    ├── employees_raw.csv
    └── invalid_employees.csv
```

## Implementation

| Script | Purpose |
|---|---|
| `db_connection.py` | Establish and test PostgreSQL connectivity. |
| `insert_data.py` | Insert an individual employee record. |
| `insert_multiple_data.py` | Insert multiple records using batch execution. |
| `transactions.py` | Practice transaction boundaries, commit and rollback. |
| `exception_handling.py` | Handle database operation failures. |
| `batch_exception_handling.py` | Practice rollback when a batch fails. |
| `csv_loader.py` | Read CSV records and load them into PostgreSQL. |
| `bulk_csv_loader.py` | Load CSV data using PostgreSQL COPY. |
| `bulk_error_handling.py` | Test invalid CSV input and transaction recovery. |

### Processing workflow

```mermaid
flowchart TD
    A[CSV or Python records] --> B[Python / psycopg2]
    B --> C[Parameterized INSERT or COPY]
    C --> D{Operation successful?}
    D -->|Yes| E[Commit transaction]
    D -->|No| F[Rollback transaction]
    E --> G[SQL verification]
    F --> G
```

### Database integration concepts

- **Parameterized SQL:** Pass values separately from SQL text using `%s` placeholders rather than interpolating user data into queries.
- **Batch insertion:** `executemany()` submits multiple parameter sets using one SQL statement.
- **Bulk loading:** PostgreSQL `COPY` loads structured CSV data directly into a table and is useful for larger datasets.
- **Transactions:** `commit()` makes successful changes persistent; `rollback()` discards uncommitted changes after a failure.
- **Exception handling:** Handle database errors and release database resources after execution.
- **Credential handling:** All nine database scripts use `getpass()` for interactive password input. Passwords are not intentionally stored in source code.

## Verified execution results

| Verification | Observed result |
|---|---:|
| Records in `python_employees` after batch loading | 13 |
| Records in `employees_bulk` after COPY | 5 |
| Records in `employees_bulk` after invalid CSV rollback | 5 |
| Total bulk employee salary | 328,000.00 |
| Average bulk employee salary | 65,600.00 |
| Minimum salary | 48,000.00 |
| Maximum salary | 85,000.00 |

The invalid CSV exercise demonstrated that previously committed data remained intact after a failed load and rollback.

## Getting started

From the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
cd .\src\postgresql_practise
```

Install and start PostgreSQL before running the scripts. The practice database used during development was `practice`. Review each script's host, port, database name, username, table requirements and CSV paths before execution. Create the required tables using the schema expected by the scripts if they do not already exist. Enter your local PostgreSQL password when prompted.

Example execution commands:

```powershell
python db_connection.py
python insert_data.py
python insert_multiple_data.py
python transactions.py
python exception_handling.py
python batch_exception_handling.py
python csv_loader.py
python bulk_csv_loader.py
python bulk_error_handling.py
```

These are individual learning exercises, not a single orchestrated pipeline. Review each script before running it; repeated execution may insert duplicate records or trigger constraints. Some error-handling scripts intentionally demonstrate failures. Use a disposable practice database.

## SQL verification

```sql
SELECT COUNT(*) FROM python_employees;
SELECT COUNT(*) FROM employees_bulk;

SELECT COUNT(*) AS total_records,
       SUM(salary) AS total_salary,
       ROUND(AVG(salary), 2) AS average_salary,
       MIN(salary) AS minimum_salary,
       MAX(salary) AS maximum_salary
FROM employees_bulk;
```

## Technical challenges and lessons

| Challenge | Approach |
|---|---|
| Connecting Python to a relational database | psycopg2 connection and cursor operations |
| Loading multiple rows | Batch insertion and COPY |
| Invalid records during loading | Exception handling and transaction rollback |
| Protecting credentials | Interactive password input with getpass |
| Confirming database state | SQL record counts and salary aggregates |

## Current limitations and future improvements

- Interactive passwords require manual execution; unattended jobs need secure configuration.
- The scripts are independent exercises rather than an automated pipeline.
- Repeat-safe loading is not guaranteed for every script.
- No measured performance comparison between INSERT and COPY is claimed.
- Future work: automated tests, reusable configuration, schema setup scripts and systematic load benchmarking.

## Data engineering skills demonstrated

Python–SQL integration, relational database connectivity, CSV ingestion, batch and bulk loading, parameterized SQL, transaction integrity, exception handling, credential hygiene and SQL reconciliation.


