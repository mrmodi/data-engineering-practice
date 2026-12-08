
import psycopg2
from pathlib import Path
from getpass import getpass

# 1. Define invalid CSV file path
file_path = Path(__file__).resolve().parent / "data" / "invalid_employees.csv"

# 2. Initialize variables
conn = None
cursor = None

try:

    # 3. Connect to PostgreSQL
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        database="practice",
        user="postgres",
        password=getpass("Enter PostgreSQL password: ")
    )

    print("Database connected successfully!")

    cursor = conn.cursor()

    # 4. Count existing records
    cursor.execute("SELECT COUNT(*) FROM employees_bulk")
    before_count = cursor.fetchone()[0]

    print("Records before loading:", before_count)

    # 5. Define COPY query
    query = """
        COPY employees_bulk (name, department, salary)
        FROM STDIN
        WITH (FORMAT CSV, HEADER TRUE);
    """

    # 6. Attempt to load invalid CSV
    with open(file_path, "r", encoding="utf-8", newline="") as file:

        cursor.copy_expert(query, file)

    # 7. Commit if successful
    conn.commit()

    print("Bulk loading successful!")

except (OSError, psycopg2.Error) as e:

    # 8. Display error
    print("Error:", e)

    if conn is not None:

        print("Attempting rollback...", flush=True)

        # 9. Roll back transaction
        conn.rollback()

        print("Transaction rolled back.", flush=True)

        # 10. Verify records after rollback
        if cursor is not None:

            cursor.execute("SELECT COUNT(*) FROM employees_bulk")
            after_count = cursor.fetchone()[0]

            print("Records after rollback:", after_count)

finally:

    # 11. Close database resources
    if cursor is not None:
        cursor.close()

    if conn is not None:
        conn.close()

    print("Database resources closed.")
