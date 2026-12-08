
import psycopg2
from pathlib import Path
from getpass import getpass

# 1. Define CSV file path
file_path = Path(__file__).resolve().parent / "data" / "employees.csv"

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

    # 4. Create cursor
    cursor = conn.cursor()

    # 5. Define COPY query
    query = """
        COPY employees_bulk (name, department, salary)
        FROM STDIN
        WITH (FORMAT CSV, HEADER TRUE);
    """

    # 6. Open CSV and load records
    with open(file_path, "r", encoding="utf-8", newline="") as file:

     cursor.copy_expert(query, file)

    # 7. Get number of loaded records
    records_loaded = cursor.rowcount

    # 8. Commit transaction
    conn.commit()

    print("Bulk loading successful!")
    print("Records loaded:", records_loaded)

except (OSError, psycopg2.Error) as e:

    print("Error:", e)

    if conn is not None:
        conn.rollback()
        print("Transaction rolled back.")

finally:

    if cursor is not None:
        cursor.close()

    if conn is not None:
        conn.close()

    print("Database resources closed.")
