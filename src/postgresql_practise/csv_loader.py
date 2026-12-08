
import csv
import psycopg2
from pathlib import Path
from getpass import getpass

# 1. Define CSV file path
file_path = Path(__file__).resolve().parent / "data" / "employees.csv"

# 2. Initialize variables
employees = []
conn = None
cursor = None

try:

    # 3. Read and prepare CSV records
    with open(file_path, "r", encoding="utf-8", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            employee = (
                row["name"],
                row["department"],
                int(row["salary"])
            )

            employees.append(employee)

    print("CSV records prepared:", len(employees))

    # 4. Connect to PostgreSQL
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        database="practice",
        user="postgres",
        password=getpass("Enter PostgreSQL password: ")
    )

    print("Database connected successfully!")

    # 5. Create cursor
    cursor = conn.cursor()

    # 6. Define INSERT query
    query = """
        INSERT INTO python_employees
        (name, department, salary)
        VALUES (%s, %s, %s)
    """

    # 7. Insert all CSV records
    cursor.executemany(query, employees)

    # 8. Commit transaction
    conn.commit()

    print("Records inserted successfully:", len(employees))

except (OSError, ValueError, TypeError, KeyError, psycopg2.Error) as e:

    # 9. Handle errors
    print("Error:", e)

    if conn is not None:
        conn.rollback()
        print("Transaction rolled back.")

finally:

    # 10. Close database resources
    if cursor is not None:
        cursor.close()

    if conn is not None:
        conn.close()

    print("Database resources closed.")
