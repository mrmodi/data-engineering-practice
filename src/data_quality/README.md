# Day 13 — Employee Data Quality & Validation Pipeline

A modular Python and PostgreSQL practice pipeline that validates raw employee records, separates accepted and rejected data, records rejection reasons, generates quality metrics and loads valid records into a relational database using repeat-safe insertion.

## Business problem

Raw employee datasets may contain missing fields, duplicate identifiers, invalid numeric values and business-rule violations. Loading these records directly into a database can cause unreliable reporting and failed transactions. This exercise demonstrates a controlled validation workflow before database loading, while preserving rejected records for investigation.

## Objectives

- Implement five categories of data validation using Pandas.
- Preserve original rejected values and attach actionable rejection reasons.
- Export accepted and rejected records separately.
- Generate quality metrics and reconcile record counts.
- Apply PostgreSQL constraints and transactional loading.
- Support dry runs and repeat-safe insertion.
- Capture operational events through file and console logging.

## Technology stack

Python, Pandas, PostgreSQL, psycopg2-binary, SQL, pathlib, logging, decimal, getpass, CSV and Git.

## Architecture

```mermaid
flowchart TD
    A[Raw employee CSV] --> B[Load and inspect]
    B --> C[Five validation categories]
    C --> D[Combine masks and assign reasons]
    D --> E[Valid records]
    D --> F[Rejected records with reasons]
    E --> G[Valid CSV]
    F --> H[Rejected CSV]
    E --> I[Quality metrics and reconciliation]
    F --> I
    G --> J{Dry run?}
    J -->|No| K[PostgreSQL transactional load]
    J -->|Yes| L[Skip database load]
    K --> M[Execution report]
    L --> M
    I --> M
```

Logging is shared across the validation, export and database-loading modules.

## Folder structure

```text
data_quality/
├── README.md
├── main.py
├── data_quality.py
├── database_loader.py
├── logger_config.py
├── data/
│   └── employees_raw.csv
├── output/
│   ├── .gitkeep
│   ├── valid_employees.csv       # generated locally
│   └── rejected_employees.csv    # generated locally
├── logs/
│   ├── .gitkeep
│   └── data_quality.log          # generated locally
└── sql/
    ├── create_table.sql
    └── verification.sql
```

Generated CSV outputs and runtime logs are excluded from Git. The synthetic input dataset and empty directory placeholders are included for reproducibility.

## Validation rules

| Category | Rule | Rejection reason |
|---|---|---|
| Completeness | Employee ID and name must not be null | `missing_employee_id_or_name` |
| Uniqueness | Keep first occurrence of each raw employee ID | `duplicate_employee_id` |
| Numeric validity | ID, age and salary must be convertible to numeric values and non-null | `invalid_or_missing_numeric_value` |
| Range and integer validity | ID: integer 1–2,147,483,647; age: integer 18–65; salary: 0–1,000,000 | `invalid_range_or_integer_value` |
| Business rules | Department must be IT, HR, Finance or Sales | `invalid_department` |

The five Boolean masks are combined with OR, so a record is rejected if any rule fails. Rejection reasons are appended with semicolons when a row fails multiple categories. The original raw data is preserved in rejected output, including invalid strings such as `ABC`.

## Module responsibilities

### data_quality.py

| Function | Responsibility |
|---|---|
| `load_raw_data` | Read the source CSV and log its record count. |
| `inspect_data` | Display shape, types, missing values and exact duplicates. |
| `validate_missing_values` | Identify missing mandatory fields. |
| `validate_duplicates` | Detect repeated employee IDs. |
| `validate_data_types` | Convert numeric columns on a copy and detect invalid values. |
| `validate_ranges` | Check numeric bounds and integer requirements. |
| `validate_business_rules` | Validate allowed departments. |
| `combine_validation_masks` | Build a unified rejection mask. |
| `separate_records` | Separate converted valid rows from original rejected rows. |
| `assign_rejection_reasons` | Attach one or more rule failure reasons. |
| `export_records` | Write valid and rejected CSV files. |
| `generate_quality_metrics` | Calculate counts, rates and rule failures. |

### database_loader.py

- `get_db_connection`: connect to PostgreSQL using interactive password input.
- `prepare_records`: convert validated rows into Python tuples using integer IDs and ages and Decimal salary values.
- `insert_records`: execute parameterized batch insertion and count inserted and skipped records.
- `load_valid_records`: manage transactions, rollback on errors and close database resources.

### logger_config.py

Configures a named logger with INFO-level logging, timestamps, severity levels and messages. Writes to both the console and an append-mode log file, and removes existing handlers when reconfigured to prevent duplicate messages.

### main.py

Orchestrates validation, rejection management, reconciliation, CSV export, quality reporting and database loading. `run_pipeline(dry_run=True)` skips the database load while still producing local outputs and logs. The current script entry point uses `dry_run=False` for actual loading.

## Actual execution results

| Metric | Result |
|---|---:|
| Raw records | 10 |
| Valid records | 3 |
| Rejected records | 7 |
| Acceptance rate | 30.00% |
| Rejection rate | 70.00% |
| Missing mandatory values | 1 |
| Duplicate employee IDs | 1 |
| Invalid or missing numeric values | 1 |
| Invalid range or integer values | 3 |
| Invalid departments | 1 |
| Total validation category failures | 7 |

Acceptance rate = valid records / raw records × 100. Rejection rate = rejected records / raw records × 100. For an empty dataset, the current implementation reports both rates as zero. Rule failure counts can exceed the number of rejected records when a record fails multiple categories.

### Accepted records

| Employee ID | Name | Age | Salary | Department |
|---:|---|---:|---:|---|
| 101 | Rahul | 25 | 50,000 | IT |
| 102 | Priya | 28 | 60,000 | HR |
| 109 | Meera | 32 | 80,000 | Finance |

### Rejected records

| Employee ID | Name | Issue |
|---:|---|---|
| 103 | Amit | Negative age (-5) |
| 104 | Neha | Age above maximum (150) |
| 105 | Karan | Negative salary (-20,000) |
| 106 | Riya | Non-numeric age (ABC) |
| 107 | Missing | Missing employee name |
| 108 | Jay | Invalid department (XYZ) |
| 101 | Rahul | Repeated employee ID |

Record reconciliation: **10 raw = 3 valid + 7 rejected**. The rejection-reason mask was also verified against the combined rejection mask.

## PostgreSQL design and transaction integrity

The `validated_employees` table uses an integer primary key, NOT NULL constraints, salary precision `NUMERIC(12,2)` and CHECK constraints for positive IDs, age, salary and allowed departments. These provide an additional validation layer beyond Python.

The final insertion policy uses parameterized SQL:

```sql
INSERT INTO validated_employees
    (employee_id, name, age, salary, department)
VALUES (%s, %s, %s, %s, %s)
ON CONFLICT (employee_id) DO NOTHING;
```

The `%s` placeholders are supplied by psycopg2, not executed directly in psql. Successful batches are committed; failed transactions are rolled back. Existing employee IDs are skipped rather than overwritten.

### Verified repeat execution

| Scenario | Supplied | Inserted | Skipped | Final table count |
|---|---:|---:|---:|---:|
| Initial successful load (before conflict handling was added) | 3 | 3 | 0 | 3 |
| First integrated repeat-safe run | 3 | 0 | 3 | 3 |
| Second integrated repeat-safe run | 3 | 0 | 3 | 3 |

Before adding conflict handling, a repeated insertion triggered a primary-key violation and rollback. After adding `ON CONFLICT DO NOTHING`, both integrated repeat runs completed successfully with exit code 0. This verifies repeat-safe insertion for the tested dataset, not full pipeline idempotency: output files are overwritten and logs are appended on each run.

### Final SQL verification

| Check | Result |
|---|---:|
| Total records | 3 |
| Unique employee IDs | 3 |
| Duplicate IDs | 0 |
| Missing required fields | 0 |
| Invalid numeric ranges | 0 |
| Invalid departments | 0 |
| Total salary | 190,000.00 |
| Average salary | 63,333.33 |
| Minimum salary | 50,000.00 |
| Maximum salary | 80,000.00 |

## Getting started

From the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
cd .\src\data_quality
```

Start PostgreSQL, create or select a local practice database, and review the connection settings in `database_loader.py`. Execute `sql/create_table.sql` in that same database before loading. For example, if your database is named `practice` and psql is available on PATH:

```powershell
psql -h localhost -p 5432 -U postgres -d practice -f .\sql\create_table.sql
```

Run validation without loading into PostgreSQL:

```powershell
python -c "from main import run_pipeline; run_pipeline(dry_run=True)"
```

Run the complete pipeline:

```powershell
python main.py
```

Enter the PostgreSQL password when prompted. Inspect generated files in `output/` and execution logs in `logs/`.

Verify the database using the supplied SQL script (adjust database name if necessary):

```powershell
psql -h localhost -p 5432 -U postgres -d practice -f .\sql\verification.sql
```

Additional reconciliation query:

```sql
SELECT COUNT(*) AS total_records,
       COUNT(DISTINCT employee_id) AS unique_employee_ids,
       COUNT(*) - COUNT(DISTINCT employee_id) AS duplicate_records
FROM validated_employees;
```

## Technical challenges and solutions

| Challenge | Solution |
|---|---|
| Mixed numeric and text values | `pd.to_numeric(errors="coerce")` |
| Losing original invalid values | Convert a copy and preserve raw rejected records |
| Multiple validation failures | Combine Boolean masks and append rejection reasons |
| Silent record loss | Reconcile raw, valid and rejected counts |
| Partial database transactions | Commit on success and rollback on failure |
| Duplicate inserts on repeated execution | Primary key and ON CONFLICT DO NOTHING |
| Operational troubleshooting | Structured console and file logging |
| Accidental publication of generated artifacts | Project-specific Git ignore rules |

## Current limitations and future improvements

- Duplicate detection occurs before numeric normalization; equivalent differently formatted IDs may require additional handling.
- The first duplicate occurrence is retained; conflicting records need an explicit business policy.
- Existing IDs with changed details are skipped, not updated or flagged as conflicts.
- Blank or whitespace-only names, text length and salary decimal precision need additional validation.
- Multiple-reason logic is implemented, but the current sample does not exercise overlapping failures.
- CSV outputs are overwritten on each run and the two exports are not atomic as a pair.
- Quality metrics are reported in memory and the console; no persistent metrics history is implemented.
- Automated unit tests, performance benchmarks, JSON/API ingestion and advanced quality scoring are future work, not claimed as completed features.
- Interactive credential input is intended for local practice, not unattended production execution.

## Data engineering skills demonstrated

Data profiling, Pandas validation, Boolean masking, data quality metrics, rejection management, modular Python design, logging, CSV processing, SQL constraints, parameterized batch loading, transaction management, repeat-safe insertion and record reconciliation.

