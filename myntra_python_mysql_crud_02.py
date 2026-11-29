# 2. Create a Python program to register a new Myntra customer. Accept customer name, email, phone and city.

import mysql.connector

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "MySQL@130305_",
    database = "myntra_db"
)

cursor = conn.cursor()

query = """
INSERT INTO customers
(customer_name, email, phone, city)
VALUES (%s, %s, %s, %s)
"""

values = (
    "Atharva",
    "atharva@gmail.com",
    9998887776,
    "Kolhapur"
)

cursor.execute(query, values)

conn.commit()

print("Customer registered successfully!")

cursor.close()
conn.close()