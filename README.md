# Data Engineering Practice Repository

A hands-on learning repository documenting my journey toward becoming a Data Engineer through practical implementation, structured learning, database programming, data processing and real-world projects.

This repository follows a structured 60-day Data Engineering learning roadmap, focusing on developing strong programming, SQL, database management, data quality and data engineering fundamentals.

My approach emphasizes learning concepts step by step, writing clean and reusable code, implementing practical solutions, testing data integrity and building projects that demonstrate industry-relevant technical skills.

## Portfolio at a Glance

| Project | Key recorded results | Documentation |
|---|---|---|
| Employee Data Quality Pipeline | 10 raw records, 3 accepted, 7 rejected; duplicate-safe repeated loading | [View project](./src/data_quality/) |
| Python and PostgreSQL Integration | 9 practical scripts covering connectivity, batch loading, COPY and transactions | [View project](./src/postgresql_practise/) |
| Customer Churn Analysis | 25 raw records, 24 cleaned, 41 passing tests, 33.33% churn | [View project](./src/customers_churn/) |
| Sales Data Management | 6 orders, 11 units, ₹214,500 revenue | [View project](./src/sales_data_management/) |
| PostgreSQL Query Optimization | Indexing experiment on 1,000,000 records | See SQL performance section below |

## Learning Progress

![Learning Progress](https://img.shields.io/badge/Learning%20Progress-21.67%25-blue)
![Days Completed](https://img.shields.io/badge/Days%20Completed-13%2F60-green)
![Python](https://img.shields.io/badge/Python-3.10-blue)
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-blue)
![Status](https://img.shields.io/badge/Status-Actively%20Learning-green)

| Metric | Current Progress |
|---|---|
| Total roadmap duration | 60 days |
| Days completed | 13 |
| Remaining days | 47 |
| Overall progress | 21.67% |
| Next milestone | Day 14 — Comprehensive Revision Project |
| Career objective | Junior Data Engineer |

## Learning Roadmap

I follow a structured 60-day checklist as my primary learning roadmap. The original learning sequence is maintained so that each topic builds on previously acquired knowledge.

### 1. Python Programming — Days 1–7

**Status: Completed**

Topics covered:

- Python fundamentals
- Variables and data types
- Conditional statements
- Loops and iterations
- Lists, dictionaries, tuples and sets
- Functions and reusable programming
- Python libraries
- JSON handling
- REST API fundamentals
- File handling
- Exception handling
- Practical Python programming exercises
- Modular code organization

### 2. SQL and Database Fundamentals — Days 8–11

**Status: Completed**

Developed practical SQL skills using PostgreSQL and interview-oriented database exercises.

#### SQL Fundamentals

- SELECT, FROM and DISTINCT
- WHERE and filtering
- ORDER BY and sorting
- Aggregate functions
- GROUP BY and HAVING
- INNER JOIN
- LEFT JOIN
- CROSS JOIN
- SELF JOIN
- CASE WHEN
- NULL handling
- COALESCE and NULLIF

#### Intermediate and Advanced SQL

- Scalar subqueries
- IN and NOT IN subqueries
- Correlated subqueries
- EXISTS and NOT EXISTS
- Nested subqueries
- Common Table Expressions (CTEs)
- Window functions
- ROW_NUMBER()
- RANK()
- DENSE_RANK()
- PARTITION BY
- Running totals

#### SQL Performance Fundamentals

- Database indexes
- Sequential scans
- Index scans
- EXPLAIN
- EXPLAIN ANALYZE
- Query execution plans
- Basic query performance optimization

#### Practical Performance Experiment

Performed an indexing experiment using a PostgreSQL table containing 1,000,000 records.

| Query Execution Method | Observed Execution Time |
|---|---:|
| Parallel sequential scan | Approximately 156 ms |
| Index scan | Approximately 0.090 ms |

This experiment demonstrated how appropriate indexing can significantly improve selective database queries.

Execution times are specific to the local practice environment and query conditions. The figures above are retained from the recorded practice experiment; they should not be combined with measurements from other benchmark runs.

### 3. Python and PostgreSQL Integration — Day 12

**Status: Completed**

Implemented database connectivity and data loading operations using Python and psycopg2.

Topics covered:

- PostgreSQL database connectivity
- Database connections and cursors
- Secure password input using getpass()
- Parameterized SQL queries
- Single record insertion
- Multiple record insertion
- Batch insertion using executemany()
- Reading CSV datasets
- Loading CSV data into PostgreSQL
- Bulk loading using PostgreSQL COPY
- Database exception handling
- Transaction management
- Commit and rollback operations
- Batch insertion error handling
- Database integrity verification

[View Day 12 — PostgreSQL Practice](./src/postgresql_practise/)

### 4. Data Quality and Validation — Day 13

**Status: Completed**

Implemented an end-to-end employee data quality and validation pipeline using Python, Pandas and PostgreSQL.

Topics covered:

- Data quality fundamentals
- Missing value detection
- Duplicate record detection
- Data type validation
- Numeric range validation
- Business rule validation
- Boolean validation masks
- Multiple rejection reasons
- Valid and rejected record separation
- Rejected record management
- Data quality metrics
- Structured logging
- PostgreSQL constraints
- Transaction-safe database loading
- Idempotent database operations
- Record reconciliation
- Pipeline orchestration
- Dry-run and actual execution modes
- SQL-based data integrity verification

[View Day 13 — Data Quality Pipeline](./src/data_quality/)

### 5. Pandas and Data Manipulation

**Status: Fundamentals completed and actively practising**

Topics covered:

- Pandas Series and DataFrames
- Reading and writing CSV files
- Dataset inspection
- Selecting and filtering records
- Data cleaning and preprocessing
- Missing value handling
- Duplicate record removal
- Data type conversion
- Outlier handling
- Grouping and aggregation
- Boolean masking
- Data standardization
- Data validation
- Data transformation
- Practical data-processing exercises

### 6. Linux Fundamentals

**Status: Practising**

Developing command-line skills used in data engineering environments, including filesystem navigation, file operations and essential Linux commands.

### 7. Unit Testing and Code Reliability

**Status: Practised through projects**

Topics covered:

- Unit testing fundamentals
- Pytest
- Assertions
- Fixtures
- Parametrized tests
- Exception testing
- Testing reusable functions
- Data validation testing
- Debugging failed tests
- Edge case handling

### 8. Upcoming Data Engineering Concepts

**Status: Planned according to the learning roadmap**

Future learning will focus on developing more advanced data engineering skills while maintaining the original roadmap sequence.

The next milestone is a comprehensive Day 14 revision project that combines previously learned concepts.

Planned project features include:

- CSV and JSON data processing
- REST API integration
- Advanced data validation
- Data quality scoring
- Rejected record management
- PostgreSQL integration
- Logging and exception handling
- Automated testing
- Performance benchmarking

These features are planned for future implementation.

---

## Projects and Practical Implementations

### 1. Employee Data Quality and Validation Pipeline

**Day 13 — Completed**

**Technologies:** Python, Pandas, PostgreSQL, psycopg2, SQL, Logging

[View Project and Documentation](./src/data_quality/)

#### Project Overview

Developed a modular employee data validation pipeline that processes raw employee records, identifies data quality issues, separates valid and invalid records, generates quality metrics and loads validated records into PostgreSQL.

The pipeline demonstrates practical data engineering concepts including validation, rejected record management, database integrity, transaction handling and repeatable execution.

#### Pipeline Architecture

```mermaid
flowchart TD
    A[Raw Employee CSV] --> B[Load and Inspect Data]
    B --> C[Data Quality Validation]
    C --> D[Combine Validation Results]
    D --> E[Valid Records]
    D --> F[Rejected Records]
    E --> G[Validated CSV]
    F --> H[Rejected CSV with Reasons]
    G --> I[PostgreSQL Loading]
    I --> J[SQL Verification]
    D --> K[Quality Metrics]
    K --> L[Execution Report]
    J --> L
```

#### Key Features

- Five categories of data quality validation.
- Detection of missing mandatory values.
- Duplicate employee ID detection.
- Numeric data type conversion and validation.
- Numeric range and integer validation.
- Department business rule validation.
- Multiple rejection reasons for invalid records.
- Preservation of original rejected data.
- Separate valid and rejected CSV exports.
- Data quality metrics and execution summaries.
- File and console logging.
- PostgreSQL primary key and CHECK constraints.
- Parameterized batch database insertion.
- Transaction management and rollback.
- Idempotent loading using ON CONFLICT DO NOTHING.
- Record reconciliation and SQL verification.
- Dry-run and actual database loading modes.

#### Execution Results

| Metric | Result |
|---|---:|
| Total raw records | 10 |
| Valid records | 3 |
| Rejected records | 7 |
| Acceptance rate | 30.00% |
| Rejection rate | 70.00% |
| Missing mandatory value failures | 1 |
| Duplicate record failures | 1 |
| Invalid numeric value failures | 1 |
| Invalid range failures | 3 |
| Invalid department failures | 1 |
| Total validation rule failures | 7 |
| Final PostgreSQL records | 3 |
| Duplicate IDs in PostgreSQL | 0 |
| Total validated employee salary | 190,000.00 |
| Average validated employee salary | 63,333.33 |

The intentionally invalid synthetic dataset was designed to test multiple data quality scenarios.

#### Idempotency Verification

| Metric | Initial Successful Load | Repeated Execution |
|---|---:|---:|
| Valid records supplied | 3 | 3 |
| New records inserted | 3 | 0 |
| Existing employee IDs skipped | 0 | 3 |
| Final database records | 3 | 3 |
| Duplicate employee IDs | 0 | 0 |

Repeated executions successfully preserved the existing database records without creating duplicates.

The current conflict-handling strategy skips existing employee IDs rather than updating their values.

#### Skills Demonstrated

Data validation, modular pipeline development, rejected record management, database integration, transaction management, logging, idempotency, data reconciliation and data integrity verification.

---

### 2. Python and PostgreSQL Integration

**Day 12 — Completed**

**Technologies:** Python, PostgreSQL, psycopg2, SQL, CSV

[View Project and Documentation](./src/postgresql_practise/)

#### Project Overview

Developed a collection of practical database programming exercises demonstrating how Python applications communicate with PostgreSQL, insert records, process CSV datasets and manage database transactions.

The exercises progress from basic database connectivity to batch insertion, bulk loading and database error recovery.

#### Key Features

- PostgreSQL connectivity using psycopg2.
- Secure runtime password input.
- Database cursor management.
- Single and multiple record insertion.
- Parameterized SQL queries.
- CSV file processing.
- Batch insertion using executemany().
- Bulk loading using PostgreSQL COPY.
- Exception handling for database operations.
- Transaction management using commit and rollback.
- Batch insertion error handling.
- Verification of database integrity after failed operations.

#### Practical Implementations

| Python Script | Purpose |
|---|---|
| db_connection.py | PostgreSQL connection and connectivity verification |
| insert_data.py | Single record insertion |
| insert_multiple_data.py | Multiple record insertion |
| csv_loader.py | CSV data loading |
| bulk_csv_loader.py | Bulk CSV loading |
| exception_handling.py | Database exception handling |
| transactions.py | Transaction management |
| batch_exception_handling.py | Batch insertion failure handling |
| bulk_error_handling.py | Bulk loading failure handling |

#### Project Achievements

- Successfully established Python and PostgreSQL connectivity.
- Implemented parameterized SQL queries.
- Loaded structured employee datasets into PostgreSQL.
- Practised multiple database insertion methods.
- Implemented batch and bulk data loading.
- Verified transaction commit and rollback behavior.
- Preserved previously committed records during failed transactions.
- Practised secure database credential handling.

#### Skills Demonstrated

Database programming, SQL integration, CSV ingestion, batch processing, bulk loading, exception handling, transaction management and database integrity.

---

### 3. Customer Churn Analysis and Data Cleaning

**Status: Completed**

**Technologies:** Python, Pandas, Pytest

[View Project and Documentation](./src/customers_churn/)

#### Project Overview

Developed a customer data cleaning, validation and churn analysis project to identify customer retention patterns, analyze subscription behavior and calculate revenue loss associated with customer churn.

The project combines data preprocessing, business metric calculations, reusable functions, data validation and automated testing.

#### Data Cleaning and Preprocessing

- Handled missing customer names.
- Handled missing monthly charges.
- Removed duplicate customer records.
- Converted invalid numeric values.
- Detected and corrected invalid age values.
- Standardized customer names and city names.
- Standardized subscription categories.
- Exported cleaned customer datasets.
- Implemented reusable data validation functions.

#### Customer Churn Analysis

Analyzed customer churn across multiple business dimensions:

- Subscription type
- Contract type
- Payment method
- Customer city
- Gender
- Customer tenure
- Monthly charges
- Customer retention
- Revenue loss

#### Project Results

| Metric | Result |
|---|---:|
| Original customer records | 25 |
| Cleaned customer records | 24 |
| Duplicate records after cleaning | 0 |
| Missing values after cleaning | 0 |
| Retained customers | 16 |
| Churned customers | 8 |
| Overall churn rate | 33.33% |
| Total monthly revenue | ₹20,554.17 |
| Retained monthly revenue | ₹13,554.17 |
| Monthly revenue lost | ₹7,000.00 |
| Revenue loss percentage | 34.06% |
| Passing unit tests | 41 |

#### Key Business Findings

| Business Dimension | Highest Observed Churn Category | Churn Rate |
|---|---|---:|
| Subscription | Standard | 85.71% |
| Contract | Monthly | 45.45% |
| Payment method | Credit Card | 50.00% |
| City | Mumbai | 83.33% |
| Gender | Female | 41.67% |
| Tenure | New customers | 44.44% |

The subscription comparison excludes the Unknown category because it contains insufficient information for meaningful business interpretation.

These findings are based on a small synthetic practice dataset and are not intended to represent general customer behavior.

#### Testing and Validation

Implemented 41 passing automated tests covering:

- Churn rate calculations
- Missing required columns
- Empty datasets
- Missing customer IDs
- Duplicate customer IDs
- Invalid churn values
- Missing and negative monthly charges
- Invalid customer tenure
- Invalid business categories
- Exception handling and edge cases

#### Skills Demonstrated

Data cleaning, data transformation, business analytics, data validation, revenue analysis, reusable Python functions, automated testing and code reliability.

---

### 4. Sales Data Management System

**Status: Completed**

**Technologies:** Python

[View Project](./src/sales_data_management/)

#### Project Overview

Developed a Python-based sales data management system to process structured sales records, calculate business metrics and generate consolidated sales reports.

The project focuses on applying Python programming fundamentals to practical business data-processing problems.

#### Key Features

- Identify unique customers and cities.
- Calculate total sales revenue.
- Calculate revenue generated by each customer.
- Calculate revenue generated by each city.
- Identify the highest revenue order.
- Identify the highest-spending customer.
- Calculate total product quantities.
- Calculate revenue by product.
- Count customer orders.
- Identify best-selling products.
- Identify low-selling products.
- Filter sales records by product.
- Generate consolidated sales reports.

#### Recorded Sales Results

| Metric | Result |
|---|---:|
| Total orders | 6 |
| Unique customers | 4 |
| Unique cities | 3 |
| Product categories | 4 |
| Total units sold | 11 |
| Total revenue | ₹214,500 |
| Average order value (derived) | ₹35,750 |
| Highest-spending customer | Rahul — ₹101,500 |
| Highest revenue product | Laptop — ₹150,000 |
| Best-selling products by quantity | Laptop, Mobile, Mouse — 3 units each |
| Low-selling product | Keyboard — 2 units |

Customer, city and product revenue totals each reconcile to ₹214,500. These are documentation-level checks of the recorded sample results, not a separate automated validation module.

#### Technical Implementation

Developed reusable Python functions for individual business calculations and combined their outputs into a final sales report.

The implementation demonstrates the use of:

- Lists and dictionaries
- Loops and conditional statements
- Functions and return values
- Data filtering
- Data aggregation
- Sorting and comparisons
- Business metric calculations
- Modular programming
- Formatted output generation

#### Skills Demonstrated

Python programming, structured data processing, business logic implementation, reusable functions, problem-solving and report generation.

---

## Additional Foundational Practice Projects

| Practice project | Concepts demonstrated | Recorded or expected results |
|---|---|---|
| Python Conditional Statements | Branching, logical operators and business rules | 10 exercises |
| Python Loops and Data Validation | Iteration, filtering, counters and sets | 3 exercises |
| Random User Data Fetcher | HTTP GET, REST API, JSON and nested dictionaries | Username and country extracted per successful request |
| Customer Data Cleaning with Pandas | Text standardization, numeric conversion, mixed dates and derived columns | Sample: 7 input rows, 6 output rows, 3 derived columns |

These exercises establish the foundations for the larger projects above. See their individual README files for implementation details.

## Repository Structure

```text
data-engineering-practice/
│
├── src/
│   │
│   ├── sales_data_management/
│   │   └── Sales processing exercises
│   │
│   ├── customers_churn/
│   │   ├── data/
│   │   ├── output/
│   │   ├── src/
│   │   ├── tests/
│   │   └── README.md
│   │
│   ├── postgresql_practise/
│   │   ├── data/
│   │   ├── db_connection.py
│   │   ├── insert_data.py
│   │   ├── insert_multiple_data.py
│   │   ├── csv_loader.py
│   │   ├── bulk_csv_loader.py
│   │   ├── exception_handling.py
│   │   ├── transactions.py
│   │   ├── batch_exception_handling.py
│   │   ├── bulk_error_handling.py
│   │   └── README.md
│   │
│   └── data_quality/
│       ├── data/
│       │   └── employees_raw.csv
│       ├── logs/
│       │   └── .gitkeep
│       ├── output/
│       │   └── .gitkeep
│       ├── sql/
│       │   ├── create_table.sql
│       │   └── verification.sql
│       ├── data_quality.py
│       ├── database_loader.py
│       ├── logger_config.py
│       ├── main.py
│       └── README.md
│
├── data/
├── tests/
├── .gitignore
├── requirements.txt
└── README.md
```

Individual projects may contain their own datasets, source code, SQL scripts, tests, generated outputs and documentation.

Local virtual environments, Python cache files, runtime logs, sensitive configuration files and selected generated outputs are excluded from version control.

---

## Technologies and Tools

| Technology / Tool | Purpose |
|---|---|
| Python | Programming and data processing |
| Pandas | Data manipulation, cleaning and validation |
| SQL | Database querying and data analysis |
| PostgreSQL | Relational database management |
| psycopg2 | Python and PostgreSQL integration |
| Pytest | Automated unit testing |
| Python Logging | Application monitoring and execution logs |
| JSON | Structured data handling |
| Requests | REST API communication |
| REST APIs | External data exchange |
| CSV | Structured data ingestion and export |
| Linux | Command-line operations |
| PowerShell | Local development and command-line operations |
| Git | Version control |
| GitHub | Source code management and portfolio documentation |
| GitHub Desktop | Repository and commit management |
| VS Code | Development environment |

Additional technologies will be introduced according to the learning roadmap.

## Data Engineering Skills Demonstrated

| Skill Area | Practical Implementation |
|---|---|
| Python programming | Reusable functions and modular code |
| SQL querying | Joins, subqueries, CTEs and window functions |
| Query optimization | Indexes and execution plan analysis |
| Data ingestion | CSV loading and PostgreSQL bulk loading |
| Data transformation | Cleaning, conversion and standardization |
| Data quality | Missing values, duplicates and business rules |
| Rejected record management | Invalid record separation and rejection reasons |
| Database integration | Python and PostgreSQL connectivity |
| Batch processing | Multiple record insertion and COPY operations |
| Transaction management | Commit, rollback and exception handling |
| Idempotency | Duplicate-safe repeated database loading |
| Data reconciliation | Input, output and database record verification |
| Logging | File and console execution monitoring |
| Unit testing | Automated testing using Pytest |
| Version control | Git commits and GitHub repository management |
| Documentation | Project READMEs and technical implementation reports |

---

## Installation and Setup

### Prerequisites

- Python 3.10 or a compatible version
- Git
- PostgreSQL for database-related exercises
- VS Code or another Python development environment

### 1. Clone the Repository

```bash
git clone https://github.com/mrmodi/data-engineering-practice.git
```

### 2. Navigate to the Repository

```bash
cd data-engineering-practice
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Verify Dependencies

```bash
python -m pip check
```

### 7. Configure PostgreSQL

For database-related exercises:

- Install and start PostgreSQL.
- Create a local practice database.
- Configure the database name, host, port and username in the relevant Python scripts.
- Create the required database tables.
- Enter the PostgreSQL password when prompted.

Passwords are requested at runtime using getpass() rather than being stored directly in the source code.

Refer to the individual project README files for detailed database configuration instructions.

## Running the Projects

Start each example from the repository root with the virtual environment activated.

### Day 12 — PostgreSQL Practice

```powershell
cd src/postgresql_practise
python db_connection.py
```

Run the remaining scripts according to the instructions in the project README.

### Day 13 — Data Quality Pipeline

Execute the table creation script in PostgreSQL before running the pipeline.

```powershell
cd src/data_quality
python main.py
```

The pipeline performs validation, generates output CSV files, reports quality metrics and loads valid records into PostgreSQL.

The current main entry point performs actual database loading. Use the dry-run configuration described in the project README to execute validation without database insertion.

### Customer Churn Unit Tests

From the repository root:

```bash
cd src/customers_churn
python -m pytest tests -v
```

Refer to the individual project documentation for additional execution instructions.

---

## Development and Code Quality Practices

The repository emphasizes the following development practices:

- Clean and readable Python code.
- Reusable functions.
- Modular project organization.
- Meaningful variable and function names.
- Structured exception handling.
- Data validation before database insertion.
- Parameterized SQL queries.
- Transaction-safe database operations.
- Secure runtime credential input.
- Repeatable database loading.
- Data reconciliation.
- Structured application logging.
- Automated unit testing.
- Meaningful Git commit messages.
- Detailed technical documentation.

The projects are learning implementations that are progressively improved as new data engineering concepts are introduced.

## Data Security and Version Control

The repository uses synthetic practice datasets.

The following files and directories are excluded from version control where applicable:

- Python virtual environments.
- Python cache files.
- Environment variables and secret configuration files.
- Runtime logs.
- Local database files.
- IDE configuration files.
- Selected generated output datasets.
- Test cache and coverage files.

Empty project directories are preserved using .gitkeep files where necessary.

Database credentials are requested securely during execution, and parameterized SQL queries are used for database insertion operations.

## Learning Goals

My primary goals are:

- Build strong Python programming fundamentals.
- Develop intermediate and advanced SQL skills.
- Understand relational database concepts.
- Develop practical PostgreSQL programming skills.
- Become comfortable with data ingestion and transformation.
- Build reliable data validation workflows.
- Understand database transactions and data integrity.
- Develop maintainable and reusable Python code.
- Learn Linux commands used in data engineering.
- Improve data processing and query performance.
- Develop automated testing skills.
- Build practical end-to-end data engineering projects.
- Prepare for Junior Data Engineer technical interviews.
- Develop industry-relevant skills for a long-term career in Data Engineering.

## Roadmap Progress Summary

| Learning Phase | Status |
|---|---|
| Python Programming — Days 1–7 | Completed |
| SQL Fundamentals — Days 8–9 | Completed |
| Advanced SQL — Day 10 | Completed |
| SQL Indexes and Query Optimization — Day 11 | Completed |
| Python and PostgreSQL Integration — Day 12 | Completed |
| Data Quality and Validation — Day 13 | Completed |
| Comprehensive Revision Project — Day 14 | Upcoming |
| Pandas and Data Manipulation | Actively practising |
| Linux Fundamentals | Practising |
| Unit Testing | Implemented in projects |
| Advanced Data Engineering Concepts | Upcoming |

**Overall roadmap progress: 13/60 days — 21.67%**

This repository is continuously updated with new exercises, completed tasks, technical improvements, project implementations and documentation.

## Author

**Manan Modi**

GitHub: [@mrmodi](https://github.com/mrmodi)

Repository: [Data Engineering Practice](https://github.com/mrmodi/data-engineering-practice)

**Career Focus:** Junior Data Engineer

**Technical Focus:** Python | SQL | PostgreSQL | Pandas | Data Quality | Linux | Data Engineering

---

*This repository is part of my continuous learning journey toward becoming a Data Engineer. My focus is on practical implementation, problem-solving, reliable data processing and building a strong technical foundation through hands-on projects.*