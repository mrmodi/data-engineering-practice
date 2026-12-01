# clean_customers.py
# Cleans a messy customers CSV file using pandas.
#
# Input file : customers.csv  (columns: id, name, city, age, joined)
# Output file: customers_clean.csv

import pandas as pd

INPUT_FILE = "customers.csv"
OUTPUT_FILE = "customers_clean.csv"

# ---------------------------------------------------------------
# Step 1: Load the data
# ---------------------------------------------------------------
df = pd.read_csv(INPUT_FILE)

print("Raw data:")
print(df)
print("Rows before cleaning:", len(df))

# ---------------------------------------------------------------
# Step 2: Clean the text columns (name and city)
# - strip() removes extra spaces at the start and end
# - title() makes the first letter of each word a capital letter
# ---------------------------------------------------------------
df["name"] = df["name"].str.strip().str.title()
df["city"] = df["city"].str.strip().str.title()

# A name that only had spaces is now an empty string.
# Turn it into a proper missing value.
df["name"] = df["name"].replace("", pd.NA)

# ---------------------------------------------------------------
# Step 3: Fix the age column
# Text such as "abc" cannot be a number, so it becomes NaN (missing).
# ---------------------------------------------------------------
df["age"] = pd.to_numeric(df["age"], errors="coerce")

# ---------------------------------------------------------------
# Step 4: Fix the joined column (convert text to real dates)
# format="mixed" lets pandas read different date styles.
# A date that cannot be read becomes NaT (missing date).
# ---------------------------------------------------------------
df["joined"] = pd.to_datetime(df["joined"], format="mixed", errors="coerce")

# ---------------------------------------------------------------
# Step 5: Remove duplicate rows
# We do this after cleaning the text, so "Asha " and "Asha"
# are treated as the same.
# ---------------------------------------------------------------
df = df.drop_duplicates()
# Renumber the rows 0, 1, 2... after removing a row
df = df.reset_index(drop=True)

# ---------------------------------------------------------------
# Step 6: Fill missing names
# ---------------------------------------------------------------
df["name"] = df["name"].fillna("Unknown")

# ---------------------------------------------------------------
# Step 7: Add new columns
# ---------------------------------------------------------------
df["joined_year"] = df["joined"].dt.year
df["joined_month"] = df["joined"].dt.month

# is_adult: True if age is 18 or more, False if below 18.
# If the age is missing we do not know, so we leave it empty (None).
def check_adult(age):
    if pd.isnull(age):
        return None
    return age >= 18


df["is_adult"] = df["age"].map(check_adult)

# ---------------------------------------------------------------
# Step 8: Look at the cleaned data
# ---------------------------------------------------------------
print("\nCleaned data:")
print(df)
print("\nRows after cleaning:", len(df))

print("\nMissing values in each column:")
print(df.isnull().sum())

print("\nAge summary:")
print("Count:", df["age"].count())
print("Mean :", df["age"].mean())
print("Min  :", df["age"].min())
print("Max  :", df["age"].max())
print("Sum  :", df["age"].sum())

print("\nFirst 3 rows (name and age):")
print(df[["name", "age"]].head(3))

print("\nCustomers living in Surat:")
print(df.loc[df["city"] == "Surat"])

# ---------------------------------------------------------------
# Step 9: Save the cleaned data
# index=False means do not write the row numbers to the file
# ---------------------------------------------------------------
df.to_csv(OUTPUT_FILE, index=False)
print("\nSaved cleaned data to", OUTPUT_FILE)
