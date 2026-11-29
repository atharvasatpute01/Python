# Level 1 – CREATE (INSERT)

# Easy

# 1. Write a Python program to add a new product to the Myntra products table. Accept product name, brand, category ID, price, discount, stock, size and color from the user.

import mysql.connector

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "MySQL@130305_",
    database = "myntra_db"
)

cursor = conn.cursor()

cursor.execute("SELECT * FROM products")

records = cursor.fetchall()

for row in records:
    print(row)

query = """
INSERT INTO products
(product_name, brand, category_id, price, discount, stock, size, color)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
"""

values = (
    "Baggy Jeans",
    "Snitch",
    1,
    1499,
    10,
    40,
    36,
    "black"
)

cursor.execute(query, values)

conn.commit()

print("Product inserted successfully!")

cursor.close()
conn.close()