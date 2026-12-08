
import pandas as pd
import logging
from pathlib import Path

from logger_config import setup_logger


# ==================================================
# 1. CONFIGURE PROJECT PATHS
# ==================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

RAW_FILE = DATA_DIR / "employees_raw.csv"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

logger = logging.getLogger("data_quality")


# ==================================================
# 2. LOAD RAW DATASET
# ==================================================

def load_raw_data():

    logger.info("Loading raw employee dataset.")

    try:

        df = pd.read_csv(RAW_FILE)

        logger.info(
            "Dataset loaded successfully. Total records: %d",
            len(df)
        )

        return df

    except Exception:

        logger.exception("Failed to load employee dataset.")

        raise


# ==================================================
# 3. INSPECT RAW DATASET
# ==================================================

def inspect_data(df):

    print("\n========== RAW DATASET ==========")
    print(df)

    print("\n========== DATASET SHAPE ==========")
    print(df.shape)

    print("\n========== COLUMN INFORMATION ==========")
    df.info()

    print("\n========== MISSING VALUES ==========")
    print(df.isna().sum())

    print("\n========== DUPLICATE RECORDS ==========")
    print(df.duplicated().sum())

    logger.info("Dataset inspection completed successfully.")


# ==================================================
# 4. MISSING VALUE VALIDATION
# ==================================================

def validate_missing_values(df):

    logger.info("Starting missing value validation.")

    missing_mask = (
        df["employee_id"].isna()
        | df["name"].isna()
    )

    missing_count = int(missing_mask.sum())

    if missing_count > 0:

        logger.warning(
            "Records with missing mandatory values: %d",
            missing_count
        )

    else:

        logger.info("No missing mandatory values found.")

    return missing_mask


# ==================================================
# 5. DUPLICATE RECORD VALIDATION
# ==================================================

def validate_duplicates(df):

    logger.info("Starting duplicate record validation.")

    duplicate_mask = df.duplicated(
        subset=["employee_id"],
        keep="first"
    )

    duplicate_count = int(duplicate_mask.sum())

    if duplicate_count > 0:

        logger.warning(
            "Records with duplicate employee IDs: %d",
            duplicate_count
        )

    else:

        logger.info("No duplicate employee IDs found.")

    return duplicate_mask

# ==================================================
# 6. DATA TYPE VALIDATION
# ==================================================

def validate_data_types(df):

    logger.info("Starting data type validation.")

    converted_df = df.copy()

    numeric_columns = [
        "employee_id",
        "age",
        "salary"
    ]

    for col in numeric_columns:

        converted_df[col] = pd.to_numeric(
            converted_df[col],
            errors="coerce"
        )

    invalid_type_mask = (
        converted_df["employee_id"].isna()
        | converted_df["age"].isna()
        | converted_df["salary"].isna()
    )

    invalid_type_count = int(invalid_type_mask.sum())

    if invalid_type_count > 0:

        logger.warning(
            "Records with invalid or missing numeric values: %d",
            invalid_type_count
        )

    else:

        logger.info("All required numeric values are convertible.")

    return converted_df, invalid_type_mask

# ==================================================
# 7. RANGE VALIDATION
# ==================================================

def validate_ranges(converted_df):

    logger.info("Starting range validation.")

    MIN_ID = 1
    MAX_ID = 2_147_483_647

    MIN_AGE = 18
    MAX_AGE = 65

    MIN_SALARY = 0
    MAX_SALARY = 1_000_000

    # Employee ID validation
    invalid_id = converted_df["employee_id"].notna() & (
        (converted_df["employee_id"] < MIN_ID)
        | (converted_df["employee_id"] > MAX_ID)
        | (converted_df["employee_id"] % 1 != 0)
    )

    # Age validation
    invalid_age = converted_df["age"].notna() & (
        (converted_df["age"] < MIN_AGE)
        | (converted_df["age"] > MAX_AGE)
        | (converted_df["age"] % 1 != 0)
    )

    # Salary validation
    invalid_salary = converted_df["salary"].notna() & (
        (converted_df["salary"] < MIN_SALARY)
        | (converted_df["salary"] > MAX_SALARY)
    )

    # Combine all range validation masks
    invalid_range_mask = (
        invalid_id
        | invalid_age
        | invalid_salary
    )

    invalid_range_count = int(invalid_range_mask.sum())

    if invalid_range_count > 0:

        logger.warning(
            "Records violating numeric range or integer rules: %d",
            invalid_range_count
        )

    else:

        logger.info("All numeric range validations passed.")

    return invalid_range_mask


# ==================================================
# 8. BUSINESS RULE VALIDATION
# ==================================================

def validate_business_rules(df):

    logger.info("Starting business rule validation.")

    VALID_DEPARTMENTS = [
        "IT",
        "HR",
        "Finance",
        "Sales"
    ]

    invalid_department_mask = ~df["department"].isin(
        VALID_DEPARTMENTS
    )

    invalid_department_count = int(
        invalid_department_mask.sum()
    )

    if invalid_department_count > 0:

        logger.warning(
            "Records with invalid departments: %d",
            invalid_department_count
        )

    else:

        logger.info("All department validations passed.")

    return invalid_department_mask


# ==================================================
# 9. COMBINE VALIDATION MASKS
# ==================================================

def combine_validation_masks(
    missing_mask,
    duplicate_mask,
    invalid_type_mask,
    invalid_range_mask,
    invalid_department_mask
):

    logger.info("Combining all validation masks.")

    rejected_mask = (
        missing_mask
        | duplicate_mask
        | invalid_type_mask
        | invalid_range_mask
        | invalid_department_mask
    )

    total_rejected = int(rejected_mask.sum())

    total_valid = int((~rejected_mask).sum())

    logger.info(
        "Combined validation completed. "
        "Valid records: %d | Rejected records: %d",
        total_valid,
        total_rejected
    )

    return rejected_mask

# ==================================================
# 10. SEPARATE VALID AND REJECTED RECORDS
# ==================================================

def separate_records(df, converted_df, rejected_mask):

    logger.info("Separating valid and rejected records.")

    valid_records = converted_df[~rejected_mask].copy()

    rejected_records = df[rejected_mask].copy()

    logger.info(
        "Record separation completed. "
        "Valid records: %d | Rejected records: %d",
        len(valid_records),
        len(rejected_records)
    )

    return valid_records, rejected_records


# ==================================================
# 11. ASSIGN REJECTION REASONS
# ==================================================

def assign_rejection_reasons(
    df,
    missing_mask,
    duplicate_mask,
    invalid_type_mask,
    invalid_range_mask,
    invalid_department_mask
):

    logger.info("Assigning rejection reasons.")

    validation_df = df.copy()

    validation_df["rejection_reason"] = ""

    reasons_map = [
        (missing_mask, "missing_employee_id_or_name"),
        (duplicate_mask, "duplicate_employee_id"),
        (invalid_type_mask, "invalid_or_missing_numeric_value"),
        (invalid_range_mask, "invalid_range_or_integer_value"),
        (invalid_department_mask, "invalid_department")
    ]

    for mask, reason in reasons_map:

        existing = validation_df.loc[mask, "rejection_reason"]

        validation_df.loc[mask, "rejection_reason"] = existing.apply(
            lambda r: reason if r == "" else f"{r}; {reason}"
        )

    logger.info("Rejection reasons assigned successfully.")

    return validation_df


# ==================================================
# 12. EXPORT VALID AND REJECTED RECORDS
# ==================================================

def export_records(valid_records, rejected_with_reasons):

    logger.info("Starting CSV export.")

    valid_path = OUTPUT_DIR / "valid_employees.csv"

    rejected_path = OUTPUT_DIR / "rejected_employees.csv"

    try:

        clean_valid_records = valid_records.copy()

        # Convert validated whole numbers to integers
        clean_valid_records["employee_id"] = (clean_valid_records["employee_id"].astype("int64"))

        clean_valid_records["age"] = (clean_valid_records["age"].astype("int64"))

        # Export valid records
        clean_valid_records.to_csv(valid_path,index=False)

        # Export rejected records
        rejected_with_reasons.to_csv(rejected_path,index=False)

        logger.info("Valid records exported successfully: %d", len(clean_valid_records))

        logger.info("Rejected records exported successfully: %d", len(rejected_with_reasons))

        logger.info("Valid records file: %s", valid_path)

        logger.info("Rejected records file: %s", rejected_path)

        return valid_path, rejected_path

    except Exception:

        logger.exception("Failed to export employee records.")

        raise


# ==================================================
# 13. GENERATE DATA QUALITY METRICS
# ==================================================

def generate_quality_metrics(
    df,
    valid_records,
    rejected_with_reasons,
    missing_mask,
    duplicate_mask,
    invalid_type_mask,
    invalid_range_mask,
    invalid_department_mask
):

    logger.info("Generating data quality metrics.")

    # Record counts
    total_raw = len(df)

    total_valid = len(valid_records)

    total_rejected = len(rejected_with_reasons)

    # Calculate acceptance and rejection rates
    if total_raw > 0:

        acceptance_rate = (total_valid / total_raw) * 100
        rejection_rate = (total_rejected / total_raw) * 100

    else:

        acceptance_rate = 0.0
        rejection_rate = 0.0

    # Individual validation failure counts
    missing_count = int(missing_mask.sum())
    duplicate_count = int(duplicate_mask.sum())
    invalid_type_count = int(invalid_type_mask.sum())
    invalid_range_count = int(invalid_range_mask.sum())
    invalid_department_count = int(invalid_department_mask.sum())

    # Total validation rule failures
    total_rule_failures = (
        missing_count
        + duplicate_count
        + invalid_type_count
        + invalid_range_count
        + invalid_department_count
    )

    # Create metrics dictionary
    metrics = {
        "total_raw_records": total_raw,
        "total_valid_records": total_valid,
        "total_rejected_records": total_rejected,
        "acceptance_rate_pct": round(acceptance_rate, 2),
        "rejection_rate_pct": round(rejection_rate, 2),
        "missing_value_count": missing_count,
        "duplicate_record_count": duplicate_count,
        "invalid_numeric_type_count": invalid_type_count,
        "invalid_range_count": invalid_range_count,
        "invalid_department_count": invalid_department_count,
        "total_validation_rule_failures": total_rule_failures
    }

    logger.info(
        "Quality metrics generated. "
        "Acceptance rate: %.2f%% | Rejection rate: %.2f%%",
        acceptance_rate,
        rejection_rate
    )

    return metrics




# ==================================================
#  TEST MODULE
# ==================================================

if __name__ == "__main__":

    logger = setup_logger()

    df = load_raw_data()

    inspect_data(df)

     # Missing value validation

    missing_mask = validate_missing_values(df)
    missing_records = df[missing_mask].copy()
    print("\n========== MISSING VALUE RECORDS ==========")
    print(missing_records)
    print("\nTotal missing value records:", len(missing_records))

     # Duplicate record validation

    duplicate_mask = validate_duplicates(df)
    duplicate_records = df[duplicate_mask].copy()
    print("\n========== DUPLICATE EMPLOYEE RECORDS ==========")
    print(duplicate_records)
    print("\nTotal duplicate records:", len(duplicate_records))

     # Data type validation
    converted_df, invalid_type_mask = validate_data_types(df)
    invalid_type_records = df[invalid_type_mask].copy()
    print("\n========== INVALID NUMERIC RECORDS ==========")
    print(invalid_type_records)
    print("\nTotal invalid numeric records:", len(invalid_type_records))
    print("\n========== CONVERTED DATASET ==========")
    print(converted_df)
    print("\n========== CONVERTED DATA TYPES ==========")
    print(converted_df.dtypes)


    # Range validation
    invalid_range_mask = validate_ranges(converted_df)
    invalid_range_records = df[invalid_range_mask].copy()
    print("\n========== INVALID RANGE RECORDS ==========")
    print(invalid_range_records)
    print("\nTotal invalid range records:", len(invalid_range_records))


    # Business rule validation
    invalid_department_mask = validate_business_rules(df)
    invalid_department_records = df[invalid_department_mask].copy()
    print("\n========== INVALID DEPARTMENT RECORDS ==========")
    print(invalid_department_records)
    print("\nTotal invalid department records:", len(invalid_department_records))


    # Combine all validation masks
    rejected_mask = combine_validation_masks(
        missing_mask,
        duplicate_mask,
        invalid_type_mask,
        invalid_range_mask,
        invalid_department_mask
    )
    print("\n========== COMBINED VALIDATION MASK ==========")
    print(rejected_mask)

    # Separate valid and rejected records
    valid_records, rejected_records = separate_records(
        df,
        converted_df,
        rejected_mask
    )
    print("\n========== VALID RECORDS ==========")
    print(valid_records)
    print("\nTotal valid records:", len(valid_records))
    print("\n========== REJECTED RECORDS ==========")
    print(rejected_records)
    print("\nTotal rejected records:", len(rejected_records))

    # Record count reconciliation
    assert len(df) == len(valid_records) + len(rejected_records), (
        "Record count reconciliation failed."
    )
    logger.info("Record count reconciliation successful.")


    # Assign rejection reasons
    validation_df = assign_rejection_reasons(
        df,
        missing_mask,
        duplicate_mask,
        invalid_type_mask,
        invalid_range_mask,
        invalid_department_mask
    )

    # Retrieve rejected records with reasons
    rejected_with_reasons = validation_df[validation_df["rejection_reason"] != ""].copy()

    print("\n========== REJECTED RECORDS WITH REASONS ==========")
    print(rejected_with_reasons.to_string(index=False))
    print("\nTotal rejected records with reasons:", len(rejected_with_reasons))

    # Verify rejection reasons match the combined mask
    assert (
        validation_df["rejection_reason"] != ""
    ).equals(rejected_mask), (
        "Rejection reason reconciliation failed."
)

    logger.info("Rejection reason reconciliation successful.")


    # Export valid and rejected records
    valid_path, rejected_path = export_records(valid_records,rejected_with_reasons)

    print("\n========== CSV EXPORT SUMMARY ==========")

    print("Valid records file:", valid_path)
    print("Rejected records file:", rejected_path)
    print("Total exported valid records:", len(valid_records))
    print("Total exported rejected records:", len(rejected_with_reasons))

    # Verify output files exist
    assert valid_path.exists(), ("Valid records CSV file was not created.")

    assert rejected_path.exists(), ("Rejected records CSV file was not created.")

    logger.info("CSV file existence verification successful.")


    # Generate data quality metrics
    metrics = generate_quality_metrics(
        df,
        valid_records,
        rejected_with_reasons,
        missing_mask,
        duplicate_mask,
        invalid_type_mask,
        invalid_range_mask,
        invalid_department_mask
    )

    print("\n========== DATA QUALITY REPORT ==========")

    for key, value in metrics.items():

        if key.endswith("_pct"):

            print(f"{key}: {value:.2f}%")

        else:

            print(f"{key}: {value}")

    logger.info("Data quality report generated successfully.")





