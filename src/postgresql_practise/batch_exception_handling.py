
import psycopg2
from getpass import getpass

conn = None
cursor = None

try:
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        database="practice",
        user="postgres",
        password=getpass("Enter PostgreSQL password: ")
    )

    print("Database connected successfully!")

    cursor = conn.cursor()

    query = """
        INSERT INTO python_employees
        (name, department, salary)
        VALUES (%s, %s, %s)
    """

    employees = [
        ("Arjun", "IT", 72000),
        (None, "HR", 48000),
        ("Meera", "Finance", 58000)
    ]

    cursor.executemany(query, employees)

    conn.commit()

    print("All employees inserted successfully!")

except psycopg2.Error as e:

    print("Database error:", e)

    if conn is not None:
        conn.rollback()
        print("Entire batch rolled back.")

finally:

    if cursor is not None:
        cursor.close()

    if conn is not None:
        conn.close()

    print("Database resources closed.")
