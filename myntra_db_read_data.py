# SELECT:

# import mysql.connector

# conn = mysql.connector.connect(
#     host = "localhost",
#     user = "root",
#     password = "MySQL@130305_",
#     database = "myntra_db"
# )

# cursor = conn.cursor()

# print("\nCategories:")
# cursor.execute("SELECT * FROM categories")

# records = cursor.fetchall()

# for row in records:
#     print(row)


# print("\nProducts:")
# cursor.execute("SELECT * FROM products")

# records = cursor.fetchall()

# for row in records:
#     print(row)


# print("\nCustomers:")
# cursor.execute("SELECT * FROM customers")

# records = cursor.fetchall()

# for row in records:
#     print(row)


# print("\nOrders:")
# cursor.execute("SELECT * FROM orders")

# records = cursor.fetchall()

# for row in records:
#     print(row)


# print("\nOrder_items:")
# cursor.execute("SELECT * FROM order_items")

# records = cursor.fetchall()

# for row in records:
#     print(row)

# cursor.close()
# conn.close()





# Update

import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="MySQL@130305_",
    database="myntra_db"
)

cursor = conn.cursor()

query = """
UPDATE products
SET price = %s
WHERE product_name = %s
"""

values = (1300, "Baggy Jeans")

cursor.execute(query, values)

conn.commit()

print("Price updated!")

cursor.close()
conn.close()