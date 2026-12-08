
import logging

from logger_config import setup_logger

from data_quality import (
    load_raw_data,
    inspect_data,
    validate_missing_values,
    validate_duplicates,
    validate_data_types,
    validate_ranges,
    validate_business_rules,
    combine_validation_masks,
    separate_records,
    assign_rejection_reasons,
    export_records,
    generate_quality_metrics
)

from database_loader import load_valid_records


# ==================================================
# 1. CONFIGURE LOGGER
# ==================================================

logger = logging.getLogger("data_quality")


# ==================================================
# 2. VERIFY RECORD RECONCILIATION
# ==================================================

def reconcile_records(
    df,
    valid_records,
    rejected_records,
    validation_df,
    rejected_mask
):

    logger.info("Starting record reconciliation.")

    if len(df) != len(valid_records) + len(rejected_records):

        raise ValueError("Record count reconciliation failed.")

    reason_mask = (validation_df["rejection_reason"] != "")

    if not reason_mask.equals(rejected_mask):

        raise ValueError("Rejection reason reconciliation failed.")

    logger.info("Record count reconciliation successful.")

    logger.info("Rejection reason reconciliation successful.")


# ==================================================
# 3. DISPLAY FINAL PIPELINE REPORT
# ==================================================

def display_pipeline_report(
    metrics,
    inserted_count,
    skipped_count,
    dry_run
):

    print("\n" + "=" * 55)

    print("       DATA QUALITY PIPELINE REPORT")

    print("=" * 55)

    for key, value in metrics.items():

        label = key.replace("_", " ").title()

        if key.endswith("_pct"):

            print(f"{label:<35}: {value:.2f}%")

        else:

            print(f"{label:<35}: {value}")

    print("-" * 55)

    if dry_run:

        print("Database Load Status: SKIPPED (DRY RUN)")

    elif metrics["total_valid_records"] == 0:

        print("Database Load Status: NO VALID RECORDS")

    else:

        print("Database Load Status: SUCCESS")

    print(f"Database Records Inserted: {inserted_count}")

    print(f"Existing Employee IDs Skipped: {skipped_count}")

    print(
        f"Total Database Records Processed: "
        f"{inserted_count + skipped_count}"
    )

    print("Pipeline Status: SUCCESS")

    print("=" * 55)

# ==================================================
# 4. EXECUTE DATA QUALITY PIPELINE
# ==================================================

def run_pipeline(dry_run=True):

    logger.info("Data quality pipeline started.")

    try:

        # ------------------------------------------
        # 1. LOAD AND INSPECT RAW DATA
        # ------------------------------------------

        df = load_raw_data()

        inspect_data(df)

        # ------------------------------------------
        # 2. PERFORM DATA QUALITY VALIDATIONS
        # ------------------------------------------

        missing_mask = validate_missing_values(df)

        duplicate_mask = validate_duplicates(df)

        converted_df, invalid_type_mask = (validate_data_types(df))

        invalid_range_mask = (validate_ranges(converted_df))

        invalid_department_mask = (validate_business_rules(df))

        # ------------------------------------------
        # 3. COMBINE VALIDATION MASKS
        # ------------------------------------------

        rejected_mask = combine_validation_masks(
            missing_mask,
            duplicate_mask,
            invalid_type_mask,
            invalid_range_mask,
            invalid_department_mask
        )

        # ------------------------------------------
        # 4. SEPARATE VALID AND REJECTED RECORDS
        # ------------------------------------------

        valid_records, rejected_records = (
            separate_records(
                df,
                converted_df,
                rejected_mask
            )
        )

        # ------------------------------------------
        # 5. ASSIGN REJECTION REASONS
        # ------------------------------------------

        validation_df = assign_rejection_reasons(
            df,
            missing_mask,
            duplicate_mask,
            invalid_type_mask,
            invalid_range_mask,
            invalid_department_mask
        )

        rejected_with_reasons = validation_df[validation_df["rejection_reason"] != ""].copy()

        # ------------------------------------------
        # 6. VERIFY RECORD RECONCILIATION
        # ------------------------------------------

        reconcile_records(
            df,
            valid_records,
            rejected_records,
            validation_df,
            rejected_mask
        )

        # ------------------------------------------
        # 7. EXPORT VALID AND REJECTED RECORDS
        # ------------------------------------------

        valid_path, rejected_path = export_records(valid_records,rejected_with_reasons)

        # ------------------------------------------
        # 8. GENERATE DATA QUALITY METRICS
        # ------------------------------------------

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

       
        # ------------------------------------------
        # 9. LOAD VALID RECORDS INTO POSTGRESQL
        # ------------------------------------------

        inserted_count = 0

        skipped_count = 0

        if dry_run:

            logger.info(
                "Dry run enabled. "
                "PostgreSQL loading skipped."
            )

        else:

            inserted_count, skipped_count = (
                load_valid_records(valid_records)
            )


        # ------------------------------------------
        # 10. DISPLAY FINAL REPORT
        # ------------------------------------------

        
        # ------------------------------------------
        # 10. DISPLAY FINAL REPORT
        # ------------------------------------------

        display_pipeline_report(
            metrics,
            inserted_count,
            skipped_count,
            dry_run
        )


        logger.info("Data quality pipeline completed successfully.")

        return metrics

    except Exception:

        logger.error("Data quality pipeline failed.")

        raise


# ==================================================
# 5. MAIN ENTRY POINT
# ==================================================

if __name__ == "__main__":

    logger = setup_logger()

    try:

        run_pipeline(dry_run=False)

    except Exception as err:

        print(f"\nPipeline execution failed: {err}")

        raise SystemExit(1)

