import pandas as pd

# 1. Load dataset
df = pd.read_csv("../data/customer.csv")


# 2. Handle missing values
df["customer_name"] = df["customer_name"].fillna("Unknown")

average_charges = df["monthly_charges"].mean()
df["monthly_charges"] = df["monthly_charges"].fillna(average_charges)

# 3. Remove duplicate records
df = df.drop_duplicates()

# 4. Clean age column
df["age"] = pd.to_numeric(df["age"], errors="coerce")

valid_ages = df["age"].between(18, 100)

median_age = df.loc[valid_ages, "age"].median()

df.loc[~valid_ages, "age"] = float("nan")
df["age"] = df["age"].fillna(median_age)


# 5. Standardize text columns
df["customer_name"] = df["customer_name"].str.strip().str.title()
df["city"] = df["city"].str.strip().str.title()


# 6. Validate subscription categories
valid_subscriptions = ["Basic", "Standard", "Premium"]

df.loc[
    ~df["subscription"].isin(valid_subscriptions),
    "subscription"
] = "Unknown"


# 7. Display final cleaning summary
print("========== CUSTOMER DATA CLEANING SUMMARY ==========")
print(f"Total customers: {len(df)}")
print(f"Total columns: {len(df.columns)}")
print(f"Duplicate records: {df.duplicated().sum()}")
print(f"Missing values: {df.isnull().sum().sum()}")

print("\nSubscription Distribution:")
print(df["subscription"].value_counts())

# Save cleaned dataset
df.to_csv("../../output/cleaned_customers.csv", index=False)
print("\nCleaned dataset saved successfully.")
