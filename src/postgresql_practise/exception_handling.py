
import psycopg2
from getpass import getpass

# 1. Initialize variables
conn = None
cursor = None

try:
    # 2. Connect to PostgreSQL
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        database="practice",
        user="postgres",
        password=getpass("Enter PostgreSQL password: ")
    )

    print("Database connected successfully!")

    # 3. Create cursor
    cursor = conn.cursor()

    # 4. Define SQL query
    query = """
        INSERT INTO python_employees
        (name, department, salary)
        VALUES (%s, %s, %s)
    """

    # 5. Define invalid employee
   # employee = (None, "IT", 60000)
    employee = ("Sneha", "Finance", 65000)
    # 6. Execute query
    cursor.execute(query, employee)

    # 7. Commit changes
    conn.commit()

    print("Employee inserted successfully!")

except psycopg2.Error as e:

    # 8. Handle database error
    print("Database error:", e)

    # 9. Rollback transaction
    if conn is not None:
        conn.rollback()
        print("Transaction rolled back.")

finally:

    # 10. Close resources
    if cursor is not None:
        cursor.close()

    if conn is not None:
        conn.close()

    print("Database resources closed.")
