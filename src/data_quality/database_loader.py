import pandas as pd
import logging
import psycopg2

from getpass import getpass
from logger_config import setup_logger
from decimal import Decimal
from pathlib import Path


# ==================================================
# 1. CONFIGURE LOGGER
# ==================================================

logger = logging.getLogger("data_quality")


# ==================================================
# SQL INSERT QUERY
# ==================================================


INSERT_QUERY = """
    INSERT INTO validated_employees (
        employee_id,
        name,
        age,
        salary,
        department
    )
    VALUES (%s, %s, %s, %s, %s)
    ON CONFLICT (employee_id)
    DO NOTHING;
"""



# ==================================================
# 2. DATABASE CONNECTION
# ==================================================

def get_db_connection():

    logger.info("Connecting to PostgreSQL database.")

    try:

        conn = psycopg2.connect(
            host="localhost",
            port=5432,
            dbname="practice",
            user="postgres",
            password=getpass("Enter PostgreSQL password: ")
        )

        logger.info("PostgreSQL connection successful.")

        return conn

    except psycopg2.Error:

        logger.exception("PostgreSQL connection failed.")

        raise


# ==================================================
# 3. PREPARE RECORDS FOR DATABASE INSERTION
# ==================================================

def prepare_records(valid_records):

    logger.info("Preparing validated records for insertion.")

    records_to_insert = []

    for row in valid_records.itertuples(index=False):

        record = (
            int(row.employee_id),
            str(row.name),
            int(row.age),
            Decimal(str(row.salary)),
            str(row.department)
        )

        records_to_insert.append(record)

    logger.info(
        "Records prepared for insertion: %d",
        len(records_to_insert)
    )

    return records_to_insert



# ==================================================
# 4. INSERT VALIDATED EMPLOYEE RECORDS
# ==================================================

def insert_records(cursor, records_to_insert):

    logger.info("Starting batch insertion.")

    if not records_to_insert:

        logger.warning("No valid records available for insertion.")

        return 0, 0

    cursor.executemany(INSERT_QUERY,records_to_insert )

    supplied_count = len(records_to_insert)

    inserted_count = cursor.rowcount

    if not 0 <= inserted_count <= supplied_count:

        raise ValueError("Invalid database insertion count.")

    skipped_count = supplied_count - inserted_count

    logger.info(
        "Records supplied: %d", supplied_count)

    logger.info(
        "Uncommitted inserted records: %d", inserted_count)

    logger.info("Existing employee IDs skipped: %d", skipped_count)

    return inserted_count, skipped_count




# ==================================================
# 5. LOAD VALIDATED RECORDS INTO POSTGRESQL
# ==================================================

def load_valid_records(valid_records):

    logger.info("Starting PostgreSQL data loading.")

    conn = None
    cursor = None

    try:

        # Prepare employee records
        records_to_insert = prepare_records(valid_records)

        if not records_to_insert:

            logger.warning("No valid records to load.")

            return 0, 0

        # Establish database connection
        conn = get_db_connection()

        cursor = conn.cursor()

        # Insert validated records
        inserted_count, skipped_count = insert_records(
            cursor,
            records_to_insert
        )

        # Verify record reconciliation
        if inserted_count + skipped_count != len(records_to_insert):

            raise ValueError(
                "Database record reconciliation failed."
            )

        # Commit transaction
        conn.commit()

        logger.info(
            "Transaction committed successfully."
        )

        logger.info(
            "New records inserted: %d",
            inserted_count
        )

        logger.info(
            "Existing employee IDs skipped: %d",
            skipped_count
        )

        logger.info(
            "Database record reconciliation successful."
        )

        return inserted_count, skipped_count

    except Exception:

        logger.exception("PostgreSQL data loading failed.")

        if conn is not None:

            try:

                conn.rollback()

                logger.info(
                    "Transaction rolled back successfully."
                )

            except psycopg2.Error:

                logger.exception(
                    "Transaction rollback failed."
                )

        raise

    finally:

        try:

            if cursor is not None:

                cursor.close()

        finally:

            if conn is not None:

                conn.close()

                logger.info("Database connection closed.")



# ==================================================
# 6. TEST COMPLETE DATABASE LOADER
# ==================================================

if __name__ == "__main__":

    logger = setup_logger()

    BASE_DIR = Path(__file__).resolve().parent

    VALID_FILE = (
        BASE_DIR / "output" / "valid_employees.csv"
    )

    valid_records = pd.read_csv(VALID_FILE)

    print("\n========== VALID EMPLOYEE DATA ==========")

    print(valid_records)

    inserted_count, skipped_count = load_valid_records(
        valid_records
    )

    print("\n========== DATABASE LOAD SUMMARY ==========")

    print("Valid records supplied:", len(valid_records))

    print("Newly inserted records:", inserted_count)

    print("Existing IDs skipped:", skipped_count)

    print(
        "Total processed records:",
        inserted_count + skipped_count
    )

    logger.info("Database loader execution completed.")



