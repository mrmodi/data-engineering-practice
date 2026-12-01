
def calculate_churn_rate(churned, total):

    if total < 0 or churned < 0:
        raise ValueError("Customer counts cannot be negative")

    if total == 0 and churned == 0:
        return 0

    if total == 0:
        raise ValueError("Total customers cannot be zero")

    if churned > total:
        raise ValueError("Churned customers cannot exceed total customers")

    return (churned / total) * 100


def validate_customer_data(df):

    # 1. Check required columns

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

    # 2. Check empty dataset

    if df.empty:
        raise ValueError("Dataset contains no customers")

    # 3. Validate customer ID

    if df["customer_id"].isnull().any():
        raise ValueError("Customer ID contains missing values")

    if df["customer_id"].duplicated().any():
        raise ValueError("Duplicate customer IDs found")

    # 4. Validate churn

    if df["churn"].isnull().any():
        raise ValueError("Churn column contains missing values")

    if not df["churn"].isin(["Yes", "No"]).all():
        raise ValueError("Invalid churn values found")

    # 5. Validate monthly charges

    if df["monthly_charges"].isnull().any():
        raise ValueError("Monthly charges contain missing values")

    if (df["monthly_charges"] < 0).any():
        raise ValueError("Monthly charges cannot be negative")

    # 6. Validate tenure

    if df["tenure_months"].isnull().any():
        raise ValueError("Tenure contains missing values")

    if (df["tenure_months"] <= 0).any():
        raise ValueError("Tenure must be greater than zero")

    # 7. Validate subscription

    valid_subscriptions = [
        "Basic", "Standard", "Premium", "Unknown"
    ]

    if not df["subscription"].isin(valid_subscriptions).all():
        raise ValueError("Invalid subscription values found")

    # 8. Validate contract type

    valid_contracts = ["Monthly", "Yearly"]

    if not df["contract_type"].isin(valid_contracts).all():
        raise ValueError("Invalid contract type found")

    # 9. Validate payment method

    valid_payment_methods = [
        "UPI", "Credit Card", "Debit Card", "Net Banking"
    ]

    if not df["payment_method"].isin(valid_payment_methods).all():
        raise ValueError("Invalid payment method found")

    # 10. Validate gender

    valid_genders = ["Male", "Female"]

    if not df["gender"].isin(valid_genders).all():
        raise ValueError("Invalid gender value found")

    # 11. Validate city

    valid_cities = ["Surat", "Mumbai", "Pune", "Delhi"]

    if not df["city"].isin(valid_cities).all():
        raise ValueError("Invalid city value found")

    return True
