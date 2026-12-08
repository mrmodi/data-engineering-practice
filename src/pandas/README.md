# Customer Data Cleaning with Pandas

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Cleaning-purple)
![Data Quality](https://img.shields.io/badge/Focus-Data%20Quality-orange)
![Status](https://img.shields.io/badge/Status-Completed-success)

A Python-based data cleaning and preprocessing project using Pandas to transform messy customer records into a structured and standardized dataset.

## 1. Project Overview

This project demonstrates foundational data cleaning, preprocessing and transformation techniques using Python and Pandas.

The script reads a messy customers.csv file, resolves common data quality issues, standardizes customer information, creates derived columns and exports a cleaned dataset.

The objective is to understand how raw data can be prepared for downstream analysis and data engineering workflows.

This project was developed as part of my structured 60-day Data Engineering learning roadmap and uses synthetic customer data only.

## 2. Project Highlights

| Metric | Result |
|---|---:|
| Original records | 7 |
| Cleaned records | 6 |
| Duplicate records removed | 1 |
| Duplicate records remaining | 0 |
| Original columns | 5 |
| Final columns | 8 |
| Derived columns created | 3 |
| Missing or invalid ages retained | 2 |
| Records removed | 14.29% |

The results above are based on the sample dataset documented in this project.

## 3. Project Objectives

- Load structured CSV data using Pandas.
- Identify common data quality issues.
- Standardize inconsistent text values.
- Handle missing customer information.
- Convert invalid numeric values safely.
- Parse inconsistent date formats.
- Identify and remove duplicate records.
- Create derived columns.
- Generate basic data quality summaries.
- Export cleaned data into a CSV file.
- Understand the importance of preserving data accuracy.

## 4. Technologies Used

| Technology / Tool | Purpose |
|---|---|
| Python | Programming and data processing |
| Pandas | Data cleaning and transformation |
| CSV | Input and output data format |
| VS Code | Development environment |
| Git | Version control |
| GitHub | Source code management and documentation |

## 5. Data Processing Workflow

```mermaid
flowchart TD
    A[Raw Customer CSV] --> B[Load Dataset]
    B --> C[Text Standardization]
    C --> D[Numeric Type Conversion]
    D --> E[Date Parsing]
    E --> F[Duplicate Removal]
    F --> G[Missing Name Handling]
    G --> H[Derived Column Creation]
    H --> I[Data Quality Summary]
    I --> J[Cleaned Customer CSV]
```

The script performs each processing step sequentially, transforming the raw dataset into a cleaner and more consistent format.

## 6. Project Structure

```text
.
├── clean_customers.py
├── customers.csv
└── README.md
```

### Generated Output

```text
customers_clean.csv
```

### File Responsibilities

| File | Description |
|---|---|
| clean_customers.py | Data cleaning, transformation and export logic |
| customers.csv | Original synthetic customer dataset |
| customers_clean.csv | Generated cleaned customer dataset |
| README.md | Project documentation and execution instructions |

The cleaned CSV file is generated when the script is executed.

## 7. Dataset Description

The original dataset contains five columns.

| Column | Description |
|---|---|
| id | Customer identifier |
| name | Customer name |
| city | Customer city |
| age | Customer age |
| joined | Customer joining date |

### Data Quality Issues

The sample dataset contains intentional data quality problems, including:

- Extra whitespace.
- Inconsistent capitalization.
- Missing customer names.
- Missing customer ages.
- Invalid numeric values.
- Duplicate records.
- Mixed date formats.

These issues represent common challenges encountered when processing raw datasets.

## 8. Data Cleaning Operations

| Problem in Raw Data | Cleaning Strategy |
|---|---|
| Extra spaces, such as " Asha " | Remove leading and trailing whitespace |
| Inconsistent capitalization, such as RAVI or surat | Convert names and cities to Title Case |
| Blank text values | Convert blank values into missing values |
| Duplicate rows | Remove exact duplicates after text standardization |
| Missing customer names | Replace with Unknown |
| Invalid ages, such as abc | Convert to numeric values using coercion |
| Missing ages | Preserve missing values |
| Mixed date formats | Parse dates using format="mixed" |
| Unparseable dates | Convert invalid dates into NaT |

### Pandas Functions Used

| Function / Method | Purpose |
|---|---|
| pd.read_csv() | Load CSV data |
| str.strip() | Remove unnecessary whitespace |
| str.title() | Standardize text capitalization |
| pd.to_numeric() | Convert values into numeric format |
| pd.to_datetime() | Convert values into datetime format |
| drop_duplicates() | Remove duplicate rows |
| fillna() | Replace selected missing values |
| isna() | Identify missing values |
| to_csv() | Export the cleaned dataset |

## 9. Data Transformation

In addition to cleaning existing columns, the script creates three derived columns.

| Derived Column | Description |
|---|---|
| joined_year | Extracts the year from the joining date |
| joined_month | Extracts the month number from the joining date |
| is_adult | Indicates whether the customer is at least 18 years old |

### Adult Classification Rules

| Age Condition | is_adult |
|---|---|
| Age is 18 or above | True |
| Age is below 18 | False |
| Age is missing or invalid | Missing |

Missing ages are intentionally preserved so that customers with unknown ages are not incorrectly classified.

## 10. Sample Input Dataset

The original customers.csv file contains the following synthetic records:

```csv
id,name,city,age,joined
1,  Asha ,Surat,25,2024-01-05
2,RAVI,surat,,2024-02-10
3,Meena,Mumbai,31,05/03/2024
3,Meena,Mumbai,31,05/03/2024
4,Kiran,Pune,abc,2024-04-01
5,,Delhi,29,2024-05-15
6,Neha,  SURAT ,17,2024-06-20
```

### Original Data Quality Summary

| Metric | Count |
|---|---:|
| Total records | 7 |
| Total columns | 5 |
| Duplicate rows | 1 |
| Missing customer names | 1 |
| Missing ages | 1 |
| Invalid numeric ages | 1 |

## 11. Cleaned Output Dataset

The script generates customers_clean.csv.

```csv
id,name,city,age,joined,joined_year,joined_month,is_adult
1,Asha,Surat,25.0,2024-01-05,2024,1,True
2,Ravi,Surat,,2024-02-10,2024,2,
3,Meena,Mumbai,31.0,2024-05-03,2024,5,True
4,Kiran,Pune,,2024-04-01,2024,4,
5,Unknown,Delhi,29.0,2024-05-15,2024,5,True
6,Neha,Surat,17.0,2024-06-20,2024,6,False
```

### Before and After Comparison

| Metric | Before Cleaning | After Cleaning |
|---|---:|---:|
| Total records | 7 | 6 |
| Total columns | 5 | 8 |
| Duplicate rows | 1 | 0 |
| Missing customer names | 1 | 0 |
| Invalid non-numeric ages | 1 | 0 |
| Missing ages | 1 | 2 |
| Derived columns | 0 | 3 |

The number of missing ages increases because the invalid age value is converted into a missing numeric value.

This is intentional and prevents invalid information from being treated as accurate customer data.

### Record Reconciliation

```text
Original Records = Cleaned Records + Removed Duplicate Records

7 = 6 + 1
```

All original records are accounted for.

### Adult Classification Summary

| Classification | Customer Count |
|---|---:|
| Adult | 3 |
| Under 18 | 1 |
| Unknown | 2 |
| Total | 6 |

## 12. How the Script Works

The script is organized into sequential processing steps, with comments explaining each operation.

### Step 1: Data Ingestion

Load the original customers.csv file using Pandas.

### Step 2: Text Standardization

Remove unnecessary whitespace and standardize customer names and cities.

### Step 3: Numeric Conversion

Convert customer ages into numeric values using:

```python
pd.to_numeric(errors="coerce")
```

Invalid numeric values become missing values instead of causing the conversion to fail.

### Step 4: Date Conversion

Convert mixed joining date formats using:

```python
pd.to_datetime(format="mixed", errors="coerce")
```

Unparseable dates become NaT.

### Step 5: Duplicate Removal

Remove exact duplicate records using:

```python
drop_duplicates()
```

Duplicate detection is performed after standardization and type conversion.

### Step 6: Missing Name Handling

Replace missing customer names with Unknown.

### Step 7: Derived Column Creation

Create joined_year, joined_month and is_adult.

### Step 8: Data Quality Reporting

Display:

- Cleaned customer records.
- Missing-value counts.
- Basic customer age statistics.

### Step 9: Data Export

Save the processed dataset as customers_clean.csv.

## 13. Data Cleaning Decisions

### Preserving Missing Ages

Missing and invalid ages are not replaced with zero, the mean or the median.

A fabricated age could be mistaken for genuine customer information and lead to incorrect downstream analysis.

The corresponding is_adult value remains missing.

### Handling Mixed Date Formats

The script uses mixed-format date parsing with month-first interpretation.

For example:

```text
05/03/2024 → 2024-05-03
```

This represents 3 May 2024 rather than 5 March 2024.

For real-world datasets, ambiguous date formats should be confirmed with the data provider before processing.

### Duplicate Detection

Only exact duplicate rows are removed after cleaning and standardization.

Records with the same customer ID but different details are not automatically removed.

Business-specific rules would be required to resolve conflicting customer records.

### Missing Customer Names

Missing customer names are replaced with Unknown.

This allows the remaining customer information to be retained without inventing a customer name.

### Data Privacy

The dataset is synthetic and intended exclusively for learning purposes.

Real customer information, personally identifiable information and confidential business data should not be committed to public repositories.

## 14. Installation and Setup

### Prerequisites

- Python 3.10 recommended
- Pandas 2.0 or newer
- Git
- VS Code or another Python development environment

Pandas 2.0 or newer is required for mixed-format date parsing.

### Step 1: Clone the Repository

```bash
git clone https://github.com/mrmodi/data-engineering-practice.git
```

### Step 2: Navigate to the Repository

```bash
cd data-engineering-practice
```

### Step 3: Create a Virtual Environment

If a virtual environment does not already exist:

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 5: Install Dependencies

From the repository root:

```bash
python -m pip install -r requirements.txt
```

Alternatively, install only the dependency required for this project:

```bash
python -m pip install "pandas>=2.0"
```

### Step 6: Open the Project Directory

Navigate to the directory containing clean_customers.py and customers.csv.

## 15. How to Run the Project

Ensure customers.csv is available in the project directory.

Execute:

```bash
python clean_customers.py
```

The script will:

1. Load the original customer dataset.
2. Perform data cleaning and transformation.
3. Generate derived columns.
4. Display the cleaned dataset and data quality information.
5. Export customers_clean.csv.

### File Configuration

The input and output filenames are defined at the beginning of the script:

- INPUT_FILE
- OUTPUT_FILE

These values can be modified if different filenames are required.

The script can be rerun using the original input dataset to regenerate the cleaned output.

## 16. Data Engineering Skills Demonstrated

| Skill Area | Practical Implementation |
|---|---|
| Data ingestion | Reading structured CSV datasets |
| Data cleaning | Resolving common data quality issues |
| Data standardization | Normalizing customer names and cities |
| Data type conversion | Converting text into numeric and datetime values |
| Missing value handling | Preserving or replacing missing values appropriately |
| Duplicate detection | Identifying and removing exact duplicate records |
| Data transformation | Creating derived columns |
| Date processing | Handling mixed date formats |
| Business logic | Classifying customers based on age |
| Data profiling | Inspecting missing values and age statistics |
| Data reconciliation | Accounting for removed and retained records |
| Data export | Writing cleaned datasets into CSV files |
| Data privacy | Using synthetic data for public documentation |

## 17. Learning Outcomes

Through this project, I developed practical experience in:

- Loading and processing CSV datasets using Pandas.
- Understanding common data quality problems.
- Cleaning and standardizing inconsistent text.
- Handling missing and invalid values.
- Performing numeric and datetime conversions.
- Identifying and removing duplicate records.
- Creating derived columns.
- Applying conditional classification logic.
- Preserving data accuracy during preprocessing.
- Generating basic data quality summaries.
- Exporting processed datasets.
- Understanding the importance of documenting data-cleaning decisions.

These concepts provide a foundation for more advanced data validation, database integration and data engineering pipelines.

## 18. Current Limitations

- The project uses a small synthetic dataset.
- Only exact duplicate records are removed.
- Customer ID uniqueness is not independently enforced.
- Missing ages remain unresolved.
- Numeric age conversion does not necessarily detect unrealistic age ranges.
- Ambiguous dates require confirmation from the data provider.
- Processing logic is contained within a single Python script.
- Automated unit tests are not currently implemented.
- Structured logging and rejected record management are not currently implemented.
- Database integration is not currently implemented.

## 19. Future Improvements

### Python and Data Quality

- Organize cleaning operations into reusable functions.
- Add automated unit tests using Pytest.
- Validate required dataset columns.
- Implement customer ID uniqueness checks.
- Validate acceptable customer age ranges.
- Add structured execution logging.
- Introduce rejected record management.
- Generate detailed data quality reports.

### Database Integration

- Load cleaned customer records into PostgreSQL.
- Implement parameterized SQL queries.
- Add transaction management.
- Prevent duplicate database inserts.
- Perform source-to-database record reconciliation.

### Advanced Data Engineering

- Process larger datasets.
- Add performance benchmarking.
- Explore dedicated data quality frameworks.
- Implement automated data-processing pipelines.
- Explore workflow scheduling and orchestration.

These improvements are potential future extensions and are not part of the current implementation.

## 20. Author

**Manan Modi**

GitHub: [@mrmodi](https://github.com/mrmodi)

Main Repository: [Data Engineering Practice](https://github.com/mrmodi/data-engineering-practice)

**Career Focus:** Junior Data Engineer

**Technical Focus:** Python | Pandas | Data Cleaning | Data Transformation | Data Quality | Data Engineering

---

*This project was developed as part of my structured 60-day Data Engineering learning roadmap, focusing on practical data cleaning, transformation and reliable data preparation.*