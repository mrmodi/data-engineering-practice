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

# 2. Create a cursor
cursor = conn.cursor()

# 3. Define SQL query
query = """
    INSERT INTO python_employees
    (name, department, salary)
    VALUES (%s, %s, %s)
"""

# 4. Define employee data
employee = ("Rahul", "IT", 60000)

# 5. Execute the query
cursor.execute(query, employee)

# 6. Save changes
conn.commit()

print("Employee inserted successfully!")

# 7. Close resources
cursor.close()
conn.close()