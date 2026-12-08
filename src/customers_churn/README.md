# Customer Churn Analysis & Data Cleaning

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-purple)
![Pytest](https://img.shields.io/badge/Tests-41%20Passed-brightgreen)
![Status](https://img.shields.io/badge/Status-Completed-success)

An end-to-end customer data cleaning, validation and churn analysis project developed using Python, Pandas and Pytest.

## 1. Project Overview

This project focuses on processing raw customer data, improving data quality, validating customer records and performing customer churn analysis.

The objective is to identify customer retention patterns, calculate revenue loss, analyze customer behavior across different business categories and generate meaningful business insights.

The project uses a sample dataset containing 25 customer records with intentional data quality issues. After cleaning and preprocessing, 24 unique customer records are available for analysis.

The implementation includes modular Python scripts, reusable validation functions, business metric calculations and automated unit testing to improve code reliability and data integrity.

This project was developed as part of my structured 60-day Data Engineering learning roadmap.

## 2. Project Highlights

| Metric | Result |
|---|---:|
| Original customer records | 25 |
| Cleaned customer records | 24 |
| Dataset columns | 11 |
| Remaining missing values | 0 |
| Remaining duplicate records | 0 |
| Automated tests passed | 41 |
| Overall customer churn rate | 33.33% |
| Total monthly revenue | ₹20,554.17 |
| Monthly revenue lost | ₹7,000.00 |
| Revenue loss percentage | 34.06% |

## 3. Project Objectives

- Load and process structured customer data.
- Identify and resolve data quality issues.
- Handle missing and invalid values.
- Detect and remove duplicate records.
- Standardize customer information.
- Validate customer records before analysis.
- Calculate customer churn metrics.
- Analyze churn across multiple business dimensions.
- Calculate monthly revenue and revenue loss.
- Identify high-churn customer categories.
- Generate a consolidated customer churn report.
- Develop reusable Python functions.
- Implement automated unit tests using Pytest.

## 4. Technologies Used

| Technology / Tool | Purpose |
|---|---|
| Python | Programming and data processing |
| Pandas | Data cleaning, transformation and analysis |
| Pytest | Automated unit testing |
| CSV | Input and output data storage |
| VS Code | Development environment |
| Git | Version control |
| GitHub | Source code management and documentation |

## 5. Project Architecture

```mermaid
flowchart TD
    A[Raw Customer CSV] --> B[Data Loading and Inspection]
    B --> C[Data Cleaning]
    C --> D[Missing Value Handling]
    C --> E[Duplicate Removal]
    C --> F[Data Type Conversion]
    C --> G[Data Standardization]
    D --> H[Cleaned Customer CSV]
    E --> H
    F --> H
    G --> H
    H --> I[Data Validation]
    I --> J{Validation Passed?}
    J -->|Yes| K[Customer Churn Analysis]
    J -->|No| L[Validation Error]
    K --> M[Category-Based Analysis]
    K --> N[Revenue Analysis]
    M --> O[Final Customer Churn Report]
    N --> O
    P[Pytest Unit Tests] --> Q[Reusable Utility Functions]
    Q --> I
    Q --> K
```

The project separates data cleaning, validation, metric calculation and automated testing into dedicated modules.

## 6. Project Structure

```text
customers_churn/
│
├── README.md
│
├── data/
│   └── customer.csv
│
├── output/
│   └── cleaned_customers.csv
│
├── src/
│   ├── __init__.py
│   ├── churn_analysis.py
│   ├── churn_metrics.py
│   └── churn_utils.py
│
└── tests/
    └── test_churn.py
```

### File Responsibilities

| File | Purpose |
|---|---|
| customer.csv | Original customer dataset |
| cleaned_customers.csv | Cleaned and standardized customer dataset |
| churn_analysis.py | Data loading, cleaning and preprocessing |
| churn_metrics.py | Churn calculations, revenue analysis and final reporting |
| churn_utils.py | Reusable data validation and calculation functions |
| test_churn.py | Automated unit tests |
| __init__.py | Python package initialization |
| README.md | Technical documentation and execution instructions |

The cleaned dataset is generated during project execution.

## 7. Dataset Description

The dataset contains 11 columns representing customer information, subscription details, payment behavior and churn status.

| Column | Description |
|---|---|
| customer_id | Unique customer identifier |
| customer_name | Customer name |
| age | Customer age |
| gender | Customer gender |
| city | Customer city |
| subscription | Subscription category |
| monthly_charges | Monthly customer charges |
| tenure_months | Customer tenure in months |
| payment_method | Customer payment method |
| contract_type | Monthly or Yearly contract |
| churn | Customer churn status (Yes/No) |

### Dataset Characteristics

- Original records: 25
- Total columns: 11
- Data format: CSV
- Dataset type: Sample customer dataset
- Analysis target: Customer churn
- Intentional data quality issues: Missing values, duplicates, invalid ages and inconsistent categories

## 8. Data Cleaning and Preprocessing

The raw dataset contained several data quality issues that needed to be resolved before performing customer churn analysis.

### Cleaning Operations

| Data Quality Issue | Cleaning Strategy |
|---|---|
| Missing customer names | Replace with Unknown |
| Missing monthly charges | Replace with the mean monthly charge |
| Duplicate records | Remove duplicate rows |
| Invalid age data types | Convert age values into numeric format |
| Out-of-range ages | Replace with missing values before imputation |
| Missing or invalid ages | Replace with the median of valid ages |
| Inconsistent customer names | Standardize name formatting |
| Inconsistent city names | Standardize city formatting |
| Invalid subscription categories | Replace with Unknown |

### Data Cleaning Workflow

1. Load the original CSV dataset using Pandas.
2. Inspect the dataset structure and column information.
3. Identify missing values.
4. Identify duplicate records.
5. Replace missing customer names with Unknown.
6. Replace missing monthly charges using mean imputation.
7. Remove duplicate records.
8. Convert age values into numeric format.
9. Identify invalid and out-of-range age values.
10. Calculate the median using valid customer ages.
11. Replace invalid or missing ages with the calculated median.
12. Standardize customer names and city names.
13. Validate and standardize subscription categories.
14. Export the cleaned dataset as cleaned_customers.csv.

### Data Cleaning Results

| Metric | Before Cleaning | After Cleaning |
|---|---:|---:|
| Customer records | 25 | 24 |
| Dataset columns | 11 | 11 |
| Duplicate records | 1 | 0 |
| Missing values | 2 | 0 |

### Additional Cleaning Results

| Metric | Result |
|---|---:|
| Median valid customer age | 29 years |
| Final Premium subscriptions | 9 |
| Final Standard subscriptions | 7 |
| Final Basic subscriptions | 7 |
| Unknown subscriptions | 1 |

Mean and median imputation were selected as simple preprocessing strategies for this learning project. In larger or production datasets, imputation strategies should be evaluated against business requirements and data distributions.

## 9. Data Validation

A reusable utility module, churn_utils.py, was created to separate validation and calculation logic from the main analysis scripts.

### Customer Data Validation

The validate_customer_data() function checks the following conditions:

| Validation Category | Validation Rule |
|---|---|
| Dataset structure | Required columns must be present |
| Dataset completeness | Dataset must not be empty |
| Customer identifiers | Customer IDs must not be missing |
| Customer uniqueness | Duplicate customer IDs are not allowed |
| Churn status | Only Yes and No are accepted |
| Monthly charges | Values must not be missing or negative |
| Customer tenure | Values must be valid and greater than zero |
| Subscription | Values must belong to accepted categories |
| Contract type | Values must belong to accepted contract types |
| Payment method | Values must belong to accepted payment methods |
| Gender | Values must belong to accepted categories |
| City | Values must belong to accepted city categories |

Validation is performed before calculating customer churn metrics to reduce the risk of generating reports from invalid data.

### Reusable Churn Rate Calculation

The calculate_churn_rate() function calculates the percentage of customers who have churned.

**Formula:**

```text
Churn Rate (%) = (Churned Customers / Total Customers) × 100
```

The function also handles edge cases and invalid inputs, including:

- Negative customer counts.
- Negative churned customer counts.
- Churned customers exceeding total customers.
- Zero total customers with nonzero churned customers.
- Zero total customers and zero churned customers.

For the zero-customer case, the function returns 0 when both customer counts are zero.

## 10. Customer Churn Analysis

The cleaned and validated dataset is used to perform customer churn analysis across multiple business dimensions.

### Overall Customer Churn

| Metric | Result |
|---|---:|
| Total customers | 24 |
| Retained customers | 16 |
| Churned customers | 8 |
| Customer retention rate | 66.67% |
| Customer churn rate | 33.33% |

### Churn by Subscription Type

| Subscription | Churn Rate |
|---|---:|
| Basic | 0.00% |
| Premium | 11.11% |
| Standard | 85.71% |
| Unknown | 100.00% |

Standard has the highest observed churn rate among known subscription categories.

The Unknown category contains only one customer and represents missing or invalid subscription information. It is excluded from the highest-churn subscription comparison used for business interpretation.

### Churn by Contract Type

| Contract Type | Churn Rate |
|---|---:|
| Monthly | 45.45% |
| Yearly | 23.08% |

Monthly contract customers have a higher observed churn rate than yearly contract customers.

### Churn by Payment Method

| Payment Method | Churn Rate |
|---|---:|
| Credit Card | 50.00% |
| Debit Card | 16.67% |
| UPI | 30.00% |

Credit Card users have the highest observed churn rate among the payment methods analyzed.

### Churn by City

| City | Churn Rate |
|---|---:|
| Ahmedabad | 0.00% |
| Mumbai | 83.33% |
| Pune | 50.00% |
| Surat | 14.29% |
| Vadodara | 0.00% |

Mumbai has the highest observed churn rate among the cities in the sample dataset.

### Churn by Gender

| Gender | Churn Rate |
|---|---:|
| Female | 41.67% |
| Male | 25.00% |

These results describe the sample dataset and do not establish gender as a cause of customer churn.

### Churn by Customer Tenure

| Tenure Category | Churn Rate |
|---|---:|
| New | 44.44% |
| Medium | 25.00% |
| Long-term | 33.33% |

New customers have the highest observed churn rate among the tenure categories.

### Average Monthly Charges by Churn Status

| Customer Status | Average Monthly Charges |
|---|---:|
| Retained customers | ₹847.14 |
| Churned customers | ₹875.00 |

## 11. Revenue Analysis

The project calculates monthly customer revenue and estimates the monthly revenue associated with churned customers.

### Revenue Metrics

| Metric | Amount |
|---|---:|
| Total monthly revenue | ₹20,554.17 |
| Retained monthly revenue | ₹13,554.17 |
| Monthly revenue lost | ₹7,000.00 |
| Revenue loss percentage | 34.06% |
| Revenue retention percentage | 65.94% |

### Revenue Calculation Logic

**Total Monthly Revenue**

```text
Total Revenue = Sum of Monthly Charges for All Customers
```

**Retained Monthly Revenue**

```text
Retained Revenue = Sum of Monthly Charges for Retained Customers
```

**Monthly Revenue Lost**

```text
Revenue Lost = Sum of Monthly Charges for Churned Customers
```

**Revenue Loss Percentage**

```text
Revenue Loss (%) = (Revenue Lost / Total Revenue) × 100
```

### Revenue Reconciliation

```text
Total Revenue = Retained Revenue + Lost Revenue

₹20,554.17 = ₹13,554.17 + ₹7,000.00
```

The revenue totals reconcile successfully.

Revenue loss in this project represents the monthly charges associated with churned customers in the sample dataset. It is not an audited financial loss or a forecast of future revenue.

## 12. Highest Churn Categories

The project identifies the category with the highest observed churn rate across six business dimensions.

| Business Dimension | Highest Churn Group | Churn Rate |
|---|---|---:|
| Subscription | Standard | 85.71% |
| Contract type | Monthly | 45.45% |
| Payment method | Credit Card | 50.00% |
| City | Mumbai | 83.33% |
| Gender | Female | 41.67% |
| Customer tenure | New | 44.44% |

The Unknown subscription category is excluded from the business comparison.

## 13. Automated Unit Testing

![Tests](https://img.shields.io/badge/Pytest-41%2F41%20Passed-brightgreen)

Automated unit tests were implemented using Pytest to verify the reliability of reusable customer validation and churn calculation functions.

### Test Coverage Areas

#### Dataset Validation

- Valid customer datasets.
- Missing required columns.
- Empty datasets.
- Missing customer IDs.
- Duplicate customer IDs.

#### Churn Validation

- Valid churn values.
- Missing churn values.
- Invalid churn values.

#### Revenue Validation

- Missing monthly charges.
- Negative monthly charges.
- Zero monthly charges.

#### Customer Tenure Validation

- Valid tenure values.
- Missing tenure values.
- Zero tenure values.
- Negative tenure values.

#### Business Rule Validation

- Valid and invalid subscription categories.
- Valid and invalid contract types.
- Valid and invalid payment methods.
- Valid and invalid gender values.
- Valid and invalid city values.

#### Calculation and Edge Case Testing

- Valid churn rate calculations.
- Negative customer counts.
- Negative churned customer counts.
- Zero-customer scenarios.
- Churned customers exceeding total customers.
- Invalid function inputs.
- Expected exception handling.

### Testing Techniques

- Pytest fixtures.
- Parametrized tests.
- Assertions.
- Exception testing.
- Positive test cases.
- Negative test cases.
- Edge case testing.

### Latest Recorded Test Results

| Metric | Result |
|---|---:|
| Total tests | 41 |
| Passed | 41 |
| Failed | 0 |
| Test pass rate | 100% |

A 100% test pass rate indicates that all implemented test cases passed. It does not represent 100% source code coverage.

### Run Unit Tests

From the customers_churn project directory:

```bash
python -m pytest tests -v
```

## 14. Business Insights

Based on the cleaned sample dataset, the following observations were identified:

1. Standard subscription customers have the highest churn rate among known subscription categories.
2. Monthly contract customers have a higher churn rate than yearly contract customers.
3. Credit Card users have the highest observed churn rate among payment methods.
4. Mumbai has the highest observed churn rate among the analyzed cities.
5. New customers have a higher churn rate than medium-tenure and long-term customers.
6. Churned customers account for approximately 34.06% of the total monthly charges in the dataset.

### Business Recommendations

| Observation | Recommended Investigation |
|---|---|
| High Standard subscription churn | Investigate subscription benefits, pricing and customer satisfaction |
| High monthly contract churn | Explore customer retention incentives and yearly contract benefits |
| High Credit Card churn | Investigate payment experience and customer feedback |
| High Mumbai churn | Review customer satisfaction and service-related issues |
| High new customer churn | Improve onboarding and early customer support |

These recommendations are potential areas for further investigation rather than confirmed solutions.

The dataset contains only 24 cleaned customer records. The findings describe observed patterns and do not establish that any particular category causes customer churn.

## 15. Installation and Setup

### Prerequisites

- Python 3.10 or a compatible version
- Git
- VS Code or another Python development environment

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

Alternatively, install only the dependencies required for this project:

```bash
python -m pip install pandas pytest
```

### Step 6: Verify Dependencies

```bash
python -m pip check
```

### Step 7: Navigate to the Project Directory

```bash
cd src/customers_churn
```

## 16. How to Run the Project

### Step 1: Execute Data Cleaning

From the customers_churn project directory:

```bash
python src/churn_analysis.py
```

This script performs customer data cleaning and generates the cleaned customer dataset.

### Step 2: Execute Customer Churn Analysis

```bash
cd src
python churn_metrics.py
```

The script loads the cleaned dataset, validates customer records and generates the final customer churn report.

### Step 3: Execute Automated Unit Tests

Return to the customers_churn project directory:

```bash
cd ..
python -m pytest tests -v
```

Pytest executes the automated test suite and displays the test results.

### Expected Execution Workflow

```text
Raw Customer Dataset
        |
        v
Data Cleaning and Preprocessing
        |
        v
Cleaned Customer Dataset
        |
        v
Customer Data Validation
        |
        v
Churn and Revenue Calculations
        |
        v
Final Customer Churn Report
```

## 17. Sample Final Report

```text
========== CUSTOMER CHURN ANALYSIS ==========

Total Customers: 24
Retained Customers: 16
Churned Customers: 8
Overall Churn Rate: 33.33%

========== REVENUE ANALYSIS ==========

Total Monthly Revenue: ₹20,554.17
Retained Monthly Revenue: ₹13,554.17
Monthly Revenue Lost: ₹7,000.00
Revenue Loss Percentage: 34.06%

========== HIGHEST CHURN CATEGORIES ==========

Subscription: Standard (85.71%)
Contract Type: Monthly (45.45%)
Payment Method: Credit Card (50.00%)
City: Mumbai (83.33%)
Gender: Female (41.67%)
Customer Tenure: New (44.44%)

========== DATA QUALITY SUMMARY ==========

Original Records: 25
Cleaned Records: 24
Remaining Missing Values: 0
Remaining Duplicate Records: 0

========== AUTOMATED TESTING ==========

Total Tests: 41
Passed: 41
Failed: 0
```

This is a consolidated representation of the recorded project results. The actual scripts may display the individual sections using different formatting.

## 18. Data Engineering Skills Demonstrated

| Skill Area | Practical Implementation |
|---|---|
| Data ingestion | Reading structured CSV datasets |
| Data profiling | Inspecting dataset structure and missing values |
| Data cleaning | Handling missing, duplicate and invalid records |
| Data transformation | Data type conversion and standardization |
| Data quality | Applying reusable validation rules |
| Missing value handling | Mean and median imputation |
| Data aggregation | Pandas GroupBy operations |
| Business logic | Churn and revenue calculations |
| Data analysis | Category-based customer analysis |
| Data reconciliation | Comparing revenue totals |
| Modular programming | Separating cleaning, validation and analysis |
| Exception handling | Handling invalid calculation and validation inputs |
| Automated testing | Pytest unit tests |
| Code reliability | Assertions and edge case testing |
| Data export | Writing cleaned datasets into CSV files |
| Documentation | Technical project README |
| Version control | Git and GitHub |

## 19. Project Achievements

- Successfully processed 25 original customer records.
- Produced 24 cleaned and unique customer records.
- Eliminated missing values and duplicate records from the cleaned dataset.
- Implemented reusable customer data validation functions.
- Analyzed customer churn across six business dimensions.
- Calculated customer retention and churn metrics.
- Calculated monthly revenue and revenue loss.
- Identified high-churn customer categories.
- Developed a consolidated customer churn report.
- Implemented 41 passing automated unit tests.
- Organized the project into modular Python components.
- Documented the complete data-processing workflow.

## 20. Current Limitations

- The project uses a small sample dataset.
- Mean and median imputation may influence the analysis results.
- The current implementation processes CSV data only.
- Results are generated through local Python scripts.
- Database integration is not currently implemented.
- Structured logging is not currently implemented.
- Automated tests primarily cover validation and calculation functions.
- The complete data-cleaning workflow does not yet have dedicated automated tests.
- Business findings cannot be generalized to larger customer populations without further analysis.

## 21. Future Improvements

The following improvements may be implemented as part of future learning milestones:

- Add automated tests for data-cleaning functions.
- Add structured execution logging.
- Implement more comprehensive data quality reporting.
- Introduce rejected record management.
- Process larger customer datasets.
- Integrate PostgreSQL for persistent data storage.
- Perform customer analysis using SQL.
- Implement repeatable data ingestion workflows.
- Add data processing performance benchmarks.
- Develop an automated customer data-processing pipeline.

These improvements are not part of the current completed implementation.

## 22. Author

**Manan Modi**

GitHub: [@mrmodi](https://github.com/mrmodi)

Main Repository: [Data Engineering Practice](https://github.com/mrmodi/data-engineering-practice)

**Career Focus:** Junior Data Engineer

**Technical Focus:** Python | Pandas | Data Cleaning | Data Quality | Pytest | Data Engineering

---

*This project was developed as part of my structured Data Engineering learning journey, focusing on practical data processing, reliable data validation, automated testing and reusable programming.*