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

print("Database connected successfully!")

# 2. Create a cursor
cursor = conn.cursor()

# 3. Execute SQL query
cursor.execute("SELECT current_database();")

# 4. Retrieve the result
result = cursor.fetchone()

# 5. Display the result
print(result)

# 6. Close cursor and connection
cursor.close()
conn.close()
