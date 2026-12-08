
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

# 4. Define employee data
employee = ("Vikram", "IT", 75000)

# 5. Execute INSERT query
cursor.execute(query, employee)

print("Employee inserted into transaction.")

# 6. Check records before rollback
cursor.execute("SELECT COUNT(*) FROM python_employees")

print("Records before commit:", cursor.fetchone()[0])

# 7. Cancel the transaction
#conn.rollback()

# Save the transaction
conn.commit()

# 8. Check records after rollback
cursor.execute("SELECT COUNT(*) FROM python_employees")

#print("Records after rollback:", cursor.fetchone()[0])


print("Records after commit:", cursor.fetchone()[0])

# 9. Close resources
cursor.close()
conn.close()
