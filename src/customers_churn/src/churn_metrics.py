
import pandas as pd
from churn_utils import validate_customer_data

# ==================================================
# 1. LOAD CLEANED DATASET
# ==================================================

file_path = "../output/cleaned_customers.csv"

try:
    df = pd.read_csv(file_path)

except FileNotFoundError:
    raise FileNotFoundError(
        f"Dataset not found: {file_path}"
    )

except pd.errors.EmptyDataError:
    raise ValueError("Dataset file is empty")

# ==================================================
# 2. VALIDATE DATASET
# ==================================================


validate_customer_data(df)

print("Customer dataset validation successful!")



required_columns = [
    "customer_id",
    "monthly_charges",
    "tenure_months",
    "subscription",
    "contract_type",
    "payment_method",
    "city",
    "gender",
    "churn"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )

if df.empty:
    raise ValueError("Dataset contains no customers")

if df["customer_id"].isnull().any():
    raise ValueError("Customer ID contains missing values")

if df["customer_id"].duplicated().any():
    raise ValueError("Duplicate customer IDs found")

if df["churn"].isnull().any():
    raise ValueError("Churn column contains missing values")

if not df["churn"].isin(["Yes", "No"]).all():
    raise ValueError("Invalid churn values found")

if df["monthly_charges"].isnull().any():
    raise ValueError("Monthly charges contain missing values")

if (df["monthly_charges"] < 0).any():
    raise ValueError("Monthly charges cannot be negative")

if df["tenure_months"].isnull().any():
    raise ValueError("Tenure contains missing values")

if (df["tenure_months"] <= 0).any():
    raise ValueError("Tenure must be greater than zero")


# ==================================================
# 3. CUSTOMER CHURN ANALYSIS
# ==================================================

total_customers = len(df)

churned_customers = (df["churn"] == "Yes").sum()

churn_rate = (churned_customers / total_customers) * 100


# ==================================================
# 4. CHURN RATE BY CATEGORY
# ==================================================

def calculate_category_churn(column):

    return (
        df.groupby(column)["churn"]
        .apply(lambda x: (x == "Yes").sum() / len(x) * 100)
    )


subscription_churn_rate = calculate_category_churn("subscription")

contract_churn_rate = calculate_category_churn("contract_type")

payment_churn_rate = calculate_category_churn("payment_method")

city_churn_rate = calculate_category_churn("city")

gender_churn_rate = calculate_category_churn("gender")


# ==================================================
# 5. CHURN RATE BY CUSTOMER TENURE
# ==================================================

df["tenure_group"] = pd.cut(
    df["tenure_months"],
    bins=[0, 12, 36, float("inf")],
    labels=["New", "Medium", "Long-term"]
)

tenure_churn_rate = (
    df.groupby("tenure_group", observed=True)["churn"]
    .apply(lambda x: (x == "Yes").sum() / len(x) * 100)
)


# ==================================================
# 6. REVENUE ANALYSIS
# ==================================================

churned_revenue = df.loc[
    df["churn"] == "Yes",
    "monthly_charges"
].sum()

retained_revenue = df.loc[
    df["churn"] == "No",
    "monthly_charges"
].sum()

total_revenue = df["monthly_charges"].sum()

revenue_loss_percentage = (
    churned_revenue / total_revenue * 100
    if total_revenue > 0 else 0
)


# ==================================================
# 7. IDENTIFY HIGHEST CHURN CATEGORIES
# ==================================================

valid_subscription_rates = subscription_churn_rate.drop(
    "Unknown", errors="ignore"
)

if valid_subscription_rates.empty:
    raise ValueError("No valid subscription categories found")

if any(rate.empty for rate in [
    contract_churn_rate,
    payment_churn_rate,
    city_churn_rate,
    gender_churn_rate,
    tenure_churn_rate
]):
    raise ValueError("Unable to calculate one or more category churn rates")


highest_valid_subscription = valid_subscription_rates.idxmax()
highest_valid_churn_rate = valid_subscription_rates.max()

highest_churn_contract = contract_churn_rate.idxmax()
highest_contract_churn_rate = contract_churn_rate.max()

highest_churn_payment = payment_churn_rate.idxmax()
highest_payment_churn_rate = payment_churn_rate.max()

highest_churn_city = city_churn_rate.idxmax()
highest_city_churn_rate = city_churn_rate.max()

highest_churn_gender = gender_churn_rate.idxmax()
highest_gender_churn_rate = gender_churn_rate.max()

highest_churn_tenure = tenure_churn_rate.idxmax()
highest_tenure_churn_rate = tenure_churn_rate.max()


# ==================================================
# 8. FINAL CUSTOMER CHURN REPORT
# ==================================================

print("\n========== FINAL CUSTOMER CHURN REPORT ==========")

print(f"Total Customers: {total_customers}")
print(f"Churned Customers: {churned_customers}")
print(f"Customer Churn Rate: {churn_rate:.2f}%")

print(f"\nTotal Monthly Revenue: ₹{total_revenue:.2f}")
print(f"Retained Monthly Revenue: ₹{retained_revenue:.2f}")
print(f"Monthly Revenue Lost: ₹{churned_revenue:.2f}")
print(f"Revenue Loss Percentage: {revenue_loss_percentage:.2f}%")

print("\n========== KEY FINDINGS ==========")

print(
    f"1. Highest subscription churn: "
    f"{highest_valid_subscription} ({highest_valid_churn_rate:.2f}%)"
)

print(
    f"2. Highest contract churn: "
    f"{highest_churn_contract} ({highest_contract_churn_rate:.2f}%)"
)

print(
    f"3. Highest payment method churn: "
    f"{highest_churn_payment} ({highest_payment_churn_rate:.2f}%)"
)

print(
    f"4. Highest city churn: "
    f"{highest_churn_city} ({highest_city_churn_rate:.2f}%)"
)

print(
    f"5. Highest gender churn: "
    f"{highest_churn_gender} ({highest_gender_churn_rate:.2f}%)"
)

print(
    f"6. Highest tenure group churn: "
    f"{highest_churn_tenure} ({highest_tenure_churn_rate:.2f}%)"
)

print("=" * 52)
