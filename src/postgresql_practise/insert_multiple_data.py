
import psycopg2
from getpass import getpass

# 1. Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="practice",
    user="postgres",
    password=getpass("Enter PostgreSQL password: ")
)

# 2. Create cursor
cursor = conn.cursor()

# 3. Define SQL query
query = """
    INSERT INTO python_employees
    (name, department, salary)
    VALUES (%s, %s, %s)
"""

# 4. Define multiple employee records
employees = [
    ("Priya", "HR", 45000),
    ("Amit", "IT", 80000),
    ("Neha", "Finance", 55000),
    ("Karan", "IT", 70000),
    ("Riya", "Marketing", 50000)
]

# 5. Insert multiple records
cursor.executemany(query, employees)

# 6. Save changes
conn.commit()

print(f"{cursor.rowcount} employees inserted successfully!")

# 7. Close resources
cursor.close()
conn.close()
