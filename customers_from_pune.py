# Q11. Customers from Pune

from database_connection import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute(
    "SELECT * FROM customers WHERE city = %s",
    ("Pune",)
)

for row in cursor.fetchall():
    print(row)

conn.close()
cursor.close()