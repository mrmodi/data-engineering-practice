# Customer Churn Analysis & Data Cleaning

## 1. Project Overview

This project focuses on cleaning customer data, validating data quality, and performing customer churn analysis using Python and Pandas.

The objective is to identify customer churn patterns, calculate revenue loss, analyze customer behavior across different categories, and generate meaningful business insights.

The project uses a sample dataset containing 25 customer records with intentional data-quality issues. After cleaning, 24 unique customer records are available for analysis.

The project also includes reusable Python functions and automated unit tests using Pytest to validate customer data and ensure reliable calculations.

## 2. Project Objectives

- Clean and prepare raw customer data.
- Handle missing and invalid values.
- Remove duplicate records.
- Validate customer data before analysis.
- Analyze customer churn rate.
- Identify churn patterns across different customer categories.
- Calculate monthly revenue and revenue loss.
- Generate a final customer churn report.
- Write unit tests to verify data validation and churn calculations.

## 3. Technologies Used

- Python
- Pandas
- Pytest
- VS Code
- Git and GitHub

## 4. Project Structure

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
│   ├── churn_analysis.py
│   ├── churn_metrics.py
│   └── churn_utils.py
│
└── tests/
    └── test_churn.py
```

## 5. Dataset Description

The dataset contains the following columns:

| Column | Description |
|---|---|
| customer_id | Unique customer ID |
| customer_name | Customer name |
| age | Customer age |
| gender | Customer gender |
| city | Customer city |
| subscription | Subscription category |
| monthly_charges | Monthly customer charges |
| tenure_months | Customer tenure in months |
| payment_method | Payment method |
| contract_type | Monthly or Yearly contract |
| churn | Customer churn status (Yes/No) |

## 6. Data Cleaning Process

The raw dataset contained several data-quality issues.

The following cleaning operations were performed:

1. Loaded the raw CSV dataset using Pandas.
2. Replaced missing customer names with `Unknown`.
3. Replaced missing monthly charges with the column average.
4. Removed duplicate records.
5. Converted age values into numeric format.
6. Handled invalid and out-of-range ages using the median of valid ages.
7. Standardized customer names and city names.
8. Validated subscription categories and replaced invalid categories with `Unknown`.
9. Saved the cleaned dataset as `cleaned_customers.csv`.

### Data Cleaning Results

| Metric | Result |
|---|---:|
| Original records | 25 |
| Cleaned records | 24 |
| Total columns | 11 |
| Duplicate records remaining | 0 |
| Missing values remaining | 0 |

## 7. Customer Churn Analysis

The cleaned dataset was used to perform the following analyses.

### Customer Churn Metrics

- Total customers
- Churned customers
- Customer churn rate
- Churn distribution

### Category-Based Churn Analysis

- Churn by subscription type
- Churn by contract type
- Churn by payment method
- Churn by city
- Churn by gender
- Churn by customer tenure

### Revenue Analysis

- Average monthly charges by churn status
- Monthly revenue from churned customers
- Monthly revenue from retained customers
- Total monthly revenue
- Revenue loss percentage

### Highest Churn Identification

The project identifies the category with the highest churn rate for subscription, contract type, payment method, city, gender, and customer tenure.

## 8. Data Validation and Unit Testing

A reusable utility module, `churn_utils.py`, was created to keep validation and calculation logic separate from the main analysis scripts.

### Data Validation

The `validate_customer_data()` function checks:

- Required columns are present.
- Dataset is not empty.
- Customer IDs are not missing or duplicated.
- Churn values are valid (`Yes` or `No`).
- Monthly charges are not missing or negative.
- Tenure values are valid and greater than zero.
- Subscription categories are valid.
- Contract types are valid.
- Payment methods are valid.
- Gender values are valid.
- City values are valid.

### Churn Rate Calculation

The reusable `calculate_churn_rate()` function calculates the percentage of customers who have churned.

It also handles invalid inputs, including negative customer counts, zero total customers with nonzero churned customers, and churned customer counts greater than total customers.

### Unit Testing with Pytest

Automated tests were written in `tests/test_churn.py`.

The test suite covers:

- Valid customer datasets.
- Missing required columns.
- Empty datasets.
- Missing and duplicate customer IDs.
- Missing and invalid churn values.
- Missing and negative monthly charges.
- Invalid tenure values.
- Valid and invalid subscription categories.
- Valid and invalid contract types.
- Valid and invalid payment methods.
- Valid and invalid gender and city values.
- Churn rate calculations.
- Edge cases and invalid function inputs.

**Latest test result: 41 passed.**

Run the test suite using:

```powershell
python -m pytest -v
```

## 9. Key Findings

The following findings were obtained from the cleaned dataset.

### Overall Customer Churn

| Metric | Result |
|---|---:|
| Total customers | 24 |
| Retained customers | 16 |
| Churned customers | 8 |
| Customer churn rate | 33.33% |

### Revenue Analysis

| Metric | Amount |
|---|---:|
| Total monthly revenue | ₹20,554.17 |
| Retained monthly revenue | ₹13,554.17 |
| Monthly revenue lost | ₹7,000.00 |
| Revenue loss percentage | 34.06% |

### Highest Churn Categories

| Category | Highest churn group | Churn rate |
|---|---|---:|
| Subscription | Standard | 85.71% |
| Contract type | Monthly | 45.45% |
| Payment method | Credit Card | 50.00% |
| City | Mumbai | 83.33% |
| Gender | Female | 41.67% |
| Tenure | New | 44.44% |

## 10. Business Insights

Based on the analysis:

1. Standard subscription customers have the highest churn rate among subscription categories.
2. Monthly contract customers have a higher churn rate than yearly contract customers.
3. Credit Card users have the highest churn rate among payment methods.
4. Mumbai has the highest customer churn rate among the cities analyzed.
5. New customers have a higher churn rate than medium-tenure customers.

### Business Recommendations

- Investigate why Standard subscription customers are leaving.
- Explore incentives for customers to choose yearly contracts.
- Collect feedback from customers who use Credit Card payments.
- Investigate customer satisfaction in Mumbai.
- Improve onboarding and support for new customers.

**Note:** This is a small sample dataset. The findings show patterns in the available data and do not establish that any category causes customer churn.

## 11. How to Run the Project

### Step 1: Clone the repository

```bash
git clone https://github.com/mrmodi/data-analytics-practice.git
```

### Step 2: Navigate to the project directory

```bash
cd data-analytics-practice/src/customers_churn
```

### Step 3: Activate the virtual environment

From the repository root, on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install pandas pytest
```

### Step 5: Run the data-cleaning script

From the `customers_churn` project directory:

```bash
python src/churn_analysis.py
```

### Step 6: Run the churn analysis script

```bash
cd src
python churn_metrics.py
```

The final report will display customer churn metrics, revenue analysis, and key business findings.

### Step 7: Run unit tests

Return to the `customers_churn` project directory:

```bash
cd ..
python -m pytest -v
```

Pytest will execute the automated test suite and display the results.

## 12. Skills Demonstrated

- Python programming
- Pandas data manipulation
- Data cleaning and preprocessing
- Handling missing values
- Duplicate detection and removal
- Data validation
- Reusable Python functions
- Exception handling
- GroupBy operations
- Aggregation and calculations
- Customer churn analysis
- Revenue analysis
- Unit testing with Pytest
- Test fixtures and parametrized tests
- Debugging and error handling
- Git and GitHub version control

## 13. Future Improvements

- Add automated data-quality checks.
- Add unit tests for data-cleaning functions.
- Explore larger customer datasets.
- Integrate SQL for customer data analysis.
- Develop an automated data-processing pipeline.

## 14. Author

**Manan Modi**

GitHub: [mrmodi](https://github.com/mrmodi)

---

*This project was developed as part of my Python, Pandas, and Data Engineering learning journey.*
