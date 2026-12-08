# Sales Data Management System

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Data Processing](https://img.shields.io/badge/Focus-Data%20Processing-orange)
![Dependencies](https://img.shields.io/badge/External%20Dependencies-None-brightgreen)
![Status](https://img.shields.io/badge/Status-Completed-success)

A Python-based sales data processing and business reporting system developed using core Python programming, reusable functions and built-in data structures.

## 1. Project Overview

The Sales Data Management System processes structured sales records to generate meaningful business metrics and consolidated sales reports.

The project demonstrates how Python functions, dictionaries, lists, sets, loops and conditional statements can be used to perform data aggregation, filtering, customer analysis, revenue calculations and product performance analysis.

Unlike projects that rely on external data-processing libraries, this implementation uses core Python functionality to strengthen fundamental programming and data-processing skills.

This project was developed as part of my structured 60-day Data Engineering learning roadmap.

## 2. Project Highlights

| Metric | Result |
|---|---:|
| Total sales records | 6 |
| Unique customers | 4 |
| Unique cities | 3 |
| Unique product categories | 4 |
| Total units sold | 11 |
| Total sales revenue | ₹214,500 |
| Average order value | ₹35,750 |
| Highest-spending customer | Rahul |
| Highest customer spending | ₹101,500 |
| Highest revenue-generating product | Laptop |
| External Python dependencies | None |

The results are based on the sample sales dataset used in the project.

## 3. Project Objectives

- Process structured sales transaction records.
- Identify unique customers and cities.
- Calculate total company revenue.
- Calculate customer-wise revenue.
- Calculate city-wise revenue.
- Calculate product-wise revenue.
- Track product quantities sold.
- Identify the highest-spending customer.
- Identify the highest-revenue order.
- Identify best-selling products.
- Identify low-selling products.
- Count orders placed by each customer.
- Calculate total units sold.
- Organize processing logic into reusable functions.
- Generate a consolidated sales report.

## 4. Technologies and Concepts Used

| Technology / Concept | Purpose |
|---|---|
| Python | Programming and data processing |
| Lists | Storing sales transaction records |
| Dictionaries | Representing records and aggregated results |
| Sets | Identifying unique customers and cities |
| Tuples | Returning multiple values from functions |
| Functions | Organizing reusable processing logic |
| For loops | Iterating through sales records |
| Conditional statements | Applying filtering and business rules |
| Return statements | Returning calculated results |
| sum() | Calculating aggregated values |
| max() | Identifying maximum values |
| len() | Counting records and unique elements |
| Dictionary methods | Accessing aggregated keys and values |
| List methods | Collecting filtered results |
| Git and GitHub | Version control and documentation |
| VS Code | Development environment |

The project does not require Pandas, NumPy or other third-party Python libraries.

## 5. Project Architecture

```mermaid
flowchart TD
    A[Raw Sales Records] --> B[Python List of Dictionaries]
    B --> C[Reusable Processing Functions]
    C --> D[Customer Analysis]
    C --> E[City Analysis]
    C --> F[Product Analysis]
    C --> G[Revenue Analysis]
    C --> H[Order Analysis]
    D --> I[Consolidated Sales Report]
    E --> I
    F --> I
    G --> I
    H --> I
    I --> J[Business Insights]
```

The architecture represents the logical flow of sales data from the original records through reusable processing functions to the final business report.

## 6. Project Structure

```text
sales-data-management/
│
├── sales_report.py
└── README.md
```

### File Responsibilities

| File | Description |
|---|---|
| sales_report.py | Sales records, reusable functions, business calculations and consolidated reporting |
| README.md | Project documentation, results and execution instructions |

## 7. Dataset Description

The project uses sample sales records stored in a Python list of dictionaries.

Each dictionary represents an individual sales record.

| Field | Description |
|---|---|
| order_id | Unique order identifier |
| customer | Customer name |
| city | Customer city |
| product | Product name |
| quantity | Number of units purchased |
| price | Selling price per unit |

### Illustrative Record Structure

```python
{
    "order_id": 1,
    "customer": "Example Customer",
    "city": "Surat",
    "product": "Laptop",
    "quantity": 1,
    "price": 50000
}
```

The example above illustrates the data structure used by the project.

### Dataset Characteristics

- Sales records: 6
- Customer categories: 4
- Cities: 3
- Product categories: 4
- Fields per record: 6
- Storage format: Python list of dictionaries
- Processing method: In-memory Python operations
- Dataset type: Sample sales data

## 8. Core Features

### 8.1 Total Sales Analysis

Calculates overall sales performance, including:

- Total number of orders.
- Total sales revenue.
- Unique customers.
- Unique cities.
- Total product units sold.

Revenue for an individual sales record is calculated using:

```text
Order Revenue = Quantity × Unit Price
```

Total revenue is calculated by aggregating the revenue of all sales records.

### 8.2 Customer Analysis

Processes sales records to:

- Calculate revenue generated by each customer.
- Count orders placed by each customer.
- Identify the highest-spending customer.
- Analyze customer purchasing activity.

### 8.3 City-wise Sales Analysis

Groups sales records by city and calculates the total revenue generated by each location.

This demonstrates basic geographical sales aggregation using Python dictionaries.

### 8.4 Product Revenue Analysis

Calculates the revenue generated by each product category.

This helps identify which products contribute the most to overall sales revenue.

### 8.5 Product Quantity Analysis

Calculates the total quantity sold for each product.

Product quantity analysis is kept separate from product revenue analysis because a product with the highest number of units sold does not necessarily generate the highest revenue.

### 8.6 Best-Selling Product Identification

Identifies products with the highest total quantity sold.

The logic supports multiple products sharing the same maximum sales quantity.

### 8.7 Low-Selling Product Identification

Identifies products with relatively low sales quantities according to the implemented business rule.

### 8.8 Order Analysis

Processes individual sales records to identify high-value orders and calculate customer order frequencies.

### 8.9 Consolidated Sales Report

Combines the individual processing functions into a complete sales report.

The report presents customer, city, product, revenue and order metrics in a structured format.

## 9. Reusable Python Functions

The project separates business calculations into reusable functions to improve readability, maintainability and code organization.

| Function | Responsibility |
|---|---|
| calculate_total_revenue() | Calculates total sales revenue |
| calculate_customer_revenue() | Aggregates revenue by customer |
| calculate_city_revenue() | Aggregates revenue by city |
| find_highest_spending_customer() | Identifies the customer with maximum spending |
| calculate_product_revenue() | Aggregates revenue by product |
| calculate_product_quantity() | Calculates total units sold per product |
| count_customer_orders() | Counts orders for each customer |
| find_best_selling_product() | Identifies products with the highest quantity sold |
| find_low_selling_products() | Identifies products with low sales quantities |

### Benefits of Modular Programming

- Reduces repeated code.
- Separates individual business calculations.
- Makes functions easier to understand.
- Simplifies debugging.
- Supports future automated testing.
- Allows individual calculations to be reused in other projects.

## 10. Data Processing Workflow

The project follows a structured processing approach.

1. Define the original sales records.
2. Iterate through the sales dataset.
3. Identify unique customers and cities.
4. Calculate individual order revenue.
5. Aggregate total sales revenue.
6. Calculate customer-wise revenue.
7. Calculate city-wise revenue.
8. Calculate product-wise revenue.
9. Calculate product quantities.
10. Identify the highest-spending customer.
11. Identify best-selling and low-selling products.
12. Count customer orders.
13. Calculate total units sold.
14. Generate the consolidated sales report.

## 11. Overall Sales Analysis

| Metric | Result |
|---|---:|
| Total orders | 6 |
| Unique customers | 4 |
| Unique cities | 3 |
| Unique products | 4 |
| Total units sold | 11 |
| Total revenue | ₹214,500 |
| Average order value | ₹35,750 |

### Average Order Value

```text
Average Order Value = Total Revenue / Total Orders

₹214,500 / 6 = ₹35,750
```

The average order value is an additional metric derived from the recorded sales results.

## 12. Customer Revenue Analysis

| Customer | Total Revenue | Revenue Contribution |
|---|---:|---:|
| Rahul | ₹101,500 | 47.32% |
| Priya | ₹23,000 | 10.72% |
| Amit | ₹50,000 | 23.31% |
| Neha | ₹40,000 | 18.65% |
| **Total** | **₹214,500** | **100.00%** |

### Highest-Spending Customer

| Metric | Result |
|---|---|
| Customer | Rahul |
| Total spending | ₹101,500 |
| Total orders | 2 |
| Revenue contribution | 47.32% |

Rahul contributes approximately 47.32% of the total sales revenue in the sample dataset.

## 13. City-wise Revenue Analysis

| City | Total Revenue | Revenue Contribution |
|---|---:|---:|
| Surat | ₹141,500 | 65.97% |
| Mumbai | ₹23,000 | 10.72% |
| Delhi | ₹50,000 | 23.31% |
| **Total** | **₹214,500** | **100.00%** |

### Key Observation

Surat generates the highest revenue among the three cities, contributing approximately 65.97% of total sales revenue.

## 14. Product Revenue Analysis

| Product | Total Revenue | Revenue Contribution |
|---|---:|---:|
| Laptop | ₹150,000 | 69.93% |
| Mobile | ₹60,000 | 27.97% |
| Mouse | ₹1,500 | 0.70% |
| Keyboard | ₹3,000 | 1.40% |
| **Total** | **₹214,500** | **100.00%** |

### Highest Revenue-Generating Product

| Metric | Result |
|---|---|
| Product | Laptop |
| Total revenue | ₹150,000 |
| Units sold | 3 |
| Revenue contribution | 69.93% |

Laptops contribute the largest share of total revenue in the sample dataset.

## 15. Product Quantity Analysis

| Product | Units Sold | Quantity Contribution |
|---|---:|---:|
| Laptop | 3 | 27.27% |
| Mobile | 3 | 27.27% |
| Mouse | 3 | 27.27% |
| Keyboard | 2 | 18.18% |
| **Total** | **11** | **100.00%** |

Individual percentages may not add up to exactly 100% because of rounding.

### Best-Selling Products

The following products share the highest sales quantity:

| Product | Units Sold |
|---|---:|
| Laptop | 3 |
| Mobile | 3 |
| Mouse | 3 |

The project identifies all products sharing the maximum quantity rather than returning only one product.

### Low-Selling Products

| Product | Units Sold |
|---|---:|
| Keyboard | 2 |

Keyboard has the lowest observed sales quantity in the sample dataset and is identified as a low-selling product by the implemented logic.

### Revenue vs. Quantity Analysis

Laptop, Mobile and Mouse have identical sales quantities but generate significantly different revenue.

This demonstrates why product performance should be evaluated using both revenue and quantity metrics.

## 16. Customer Order Analysis

| Customer | Total Orders | Total Spending |
|---|---:|---:|
| Rahul | 2 | ₹101,500 |
| Priya | 2 | ₹23,000 |
| Amit | 1 | ₹50,000 |
| Neha | 1 | ₹40,000 |
| **Total** | **6** | **₹214,500** |

Rahul and Priya placed the highest number of orders.

However, Rahul generated substantially more revenue despite placing the same number of orders as Priya.

This demonstrates the difference between order frequency and customer spending.

## 17. Data Reconciliation

Reconciliation helps confirm that independently aggregated results match the original dataset totals.

### Customer Revenue Reconciliation

```text
₹101,500 + ₹23,000 + ₹50,000 + ₹40,000
= ₹214,500
```

### City Revenue Reconciliation

```text
₹141,500 + ₹23,000 + ₹50,000
= ₹214,500
```

### Product Revenue Reconciliation

```text
₹150,000 + ₹60,000 + ₹1,500 + ₹3,000
= ₹214,500
```

### Product Quantity Reconciliation

```text
3 + 3 + 3 + 2 = 11 units
```

### Customer Order Reconciliation

```text
2 + 2 + 1 + 1 = 6 orders
```

### Reconciliation Summary

| Validation | Expected | Calculated | Result |
|---|---:|---:|---|
| Customer revenue total | ₹214,500 | ₹214,500 | Matched |
| City revenue total | ₹214,500 | ₹214,500 | Matched |
| Product revenue total | ₹214,500 | ₹214,500 | Matched |
| Product quantity total | 11 | 11 | Matched |
| Customer order total | 6 | 6 | Matched |

These reconciliation checks are calculated from the recorded project results. They demonstrate consistency between the reported metrics and do not represent a separate automated validation module.

## 18. Sample Final Sales Report

```text
========== SALES REPORT ==========

Total Orders: 6
Unique Customers: 4
Unique Cities: 3

Total Revenue: ₹214500

Customer Revenue:
Rahul: ₹101500
Priya: ₹23000
Amit: ₹50000
Neha: ₹40000

Highest Spending Customer: Rahul
Total Spending: ₹101500

City Revenue:
Surat: ₹141500
Mumbai: ₹23000
Delhi: ₹50000

Product Revenue:
Laptop: ₹150000
Mobile: ₹60000
Mouse: ₹1500
Keyboard: ₹3000

Product Quantity:
Laptop: 3
Mobile: 3
Mouse: 3
Keyboard: 2

Best Selling Product(s): Laptop, Mobile, Mouse
Total Quantity: 3

Low Selling Products: ['Keyboard']

Customer Orders:
Rahul: 2
Priya: 2
Amit: 1
Neha: 1

Total Products Sold: 11

==================================
```

The output above represents the recorded sales report generated by the project.

## 19. Business Insights

Based on the sample sales dataset:

1. Rahul is the highest-spending customer, contributing 47.32% of total revenue.
2. Surat is the highest revenue-generating city, contributing 65.97% of total revenue.
3. Laptop is the highest revenue-generating product, contributing 69.93% of total revenue.
4. Laptop, Mobile and Mouse share the highest sales quantity.
5. Keyboard has the lowest observed sales quantity.
6. Rahul and Priya placed the same number of orders but generated different revenue.
7. Product sales quantity and revenue measure different aspects of business performance.

### Potential Business Recommendations

| Observation | Recommended Investigation |
|---|---|
| High revenue contribution from Rahul | Explore customer retention opportunities |
| High revenue concentration in Surat | Investigate geographical sales performance |
| High laptop revenue contribution | Monitor product demand and inventory requirements |
| Low keyboard sales quantity | Investigate pricing, demand and product availability |
| Different spending among repeat customers | Analyze customer purchasing behavior |

The dataset contains only six sample sales records. These observations demonstrate analytical techniques and should not be generalized into real business decisions without additional data.

## 20. Installation and Setup

### Prerequisites

- Python 3
- Git
- VS Code or another Python development environment

No external Python packages are required.

### Step 1: Clone the Repository

```bash
git clone https://github.com/mrmodi/data-engineering-practice.git
```

### Step 2: Navigate to the Repository

```bash
cd data-engineering-practice
```

### Step 3: Verify Python Installation

```bash
python --version
```

### Step 4: Open the Project Directory

Navigate to the directory containing sales_report.py.

## 21. How to Run the Project

Execute the following command from the project directory:

```bash
python sales_report.py
```

The program will process the sample sales records, execute the reusable calculation functions and display the consolidated sales report in the terminal.

## 22. Data Engineering Skills Demonstrated

| Skill Area | Practical Implementation |
|---|---|
| Structured data processing | Processing lists of dictionaries |
| Data aggregation | Calculating revenue by customer, city and product |
| Data filtering | Selecting records based on conditions |
| Unique value identification | Using sets to identify unique customers and cities |
| Data grouping | Aggregating records using dictionaries |
| Business logic | Applying revenue and sales calculation rules |
| Data transformation | Calculating revenue from quantity and unit price |
| Metric calculation | Computing sales and customer performance metrics |
| Record counting | Calculating customer order frequencies |
| Maximum value identification | Finding highest-spending customers |
| Tie handling | Identifying multiple best-selling products |
| Data reconciliation | Comparing independently aggregated totals |
| Modular programming | Organizing calculations into reusable functions |
| Reporting | Generating consolidated business reports |
| Documentation | Maintaining technical project documentation |
| Version control | Git and GitHub |

## 23. Relationship to SQL and Pandas

The project implements foundational data-processing logic using core Python.

Many of these operations have equivalent implementations in SQL and Pandas.

| Operation | Core Python Approach | Equivalent SQL Concept |
|---|---|---|
| Unique customers | Sets | DISTINCT |
| Total revenue | Loops and aggregation | SUM() |
| Customer revenue | Dictionary aggregation | GROUP BY |
| Customer order count | Dictionary counters | COUNT() |
| Highest customer spending | max() | MAX() |
| Filter sales records | Conditional statements | WHERE |
| Product classification | Conditional logic | CASE WHEN |
| Product ranking | Maximum value comparison | Ranking functions |

SQL and Pandas are not used in the current implementation. The comparison demonstrates how foundational Python concepts relate to more advanced data engineering techniques.

## 24. Learning Outcomes

Through this project, I developed practical experience in:

- Writing reusable Python functions.
- Processing structured business records.
- Working with lists, dictionaries, sets and tuples.
- Performing data aggregation without external libraries.
- Grouping records by business dimensions.
- Calculating revenue and product quantities.
- Identifying maximum values.
- Handling multiple matching results.
- Filtering records using conditional statements.
- Returning multiple values from functions.
- Counting customer orders.
- Separating business logic into individual functions.
- Generating structured business reports.
- Understanding the relationship between Python and SQL data-processing operations.

## 25. Project Achievements

- Processed six structured sales records.
- Calculated ₹214,500 in total sales revenue.
- Analyzed four unique customers.
- Analyzed sales across three cities.
- Calculated revenue and quantities for four product categories.
- Identified the highest-spending customer.
- Identified multiple best-selling products.
- Calculated customer order frequencies.
- Calculated 11 total product units sold.
- Implemented reusable Python calculation functions.
- Generated a consolidated sales report.
- Completed the project without external Python dependencies.

## 26. Current Limitations

- The project uses a small sample dataset.
- Sales records are stored directly in Python data structures.
- External CSV and JSON ingestion is not currently implemented.
- Database integration is not currently implemented.
- Comprehensive missing-value and duplicate-record validation is not implemented.
- Automated unit tests are not currently implemented.
- Structured logging is not currently implemented.
- Reports are displayed in the terminal rather than exported to files.
- Performance has not been benchmarked against larger datasets.
- Revenue calculations represent gross sales revenue rather than profit.
- Business findings are limited to the available sample records.

## 27. Future Improvements

### Data Ingestion and Processing

- Load sales records from CSV files.
- Process JSON-based sales records.
- Retrieve sales data from external APIs.
- Implement Pandas-based data processing.
- Process larger sales datasets.

### Data Quality

- Validate required fields.
- Handle missing and invalid values.
- Detect duplicate order identifiers.
- Validate product prices and quantities.
- Implement rejected record management.
- Add automated data reconciliation checks.

### Code Reliability

- Add automated unit tests using Pytest.
- Implement exception handling.
- Add structured execution logging.
- Benchmark processing performance.

### Database Integration

- Store sales records in PostgreSQL.
- Implement parameterized SQL queries.
- Use transaction management.
- Prevent duplicate database inserts.
- Perform SQL-based sales analysis.

### Reporting

- Export processed results into CSV and JSON files.
- Generate persistent business reports.
- Automate repeatable sales data-processing workflows.

These improvements are potential future extensions and are not part of the current completed implementation.

## 28. Author

**Manan Modi**

GitHub: [@mrmodi](https://github.com/mrmodi)

Main Repository: [Data Engineering Practice](https://github.com/mrmodi/data-engineering-practice)

**Career Focus:** Junior Data Engineer

**Technical Focus:** Python | Data Processing | Data Aggregation | Business Logic | Data Engineering

---

*This project was developed as part of my structured 60-day Data Engineering learning roadmap, focusing on practical Python programming, structured data processing, reusable business logic and automated reporting.*