# Technology: Python 3.13 + MySQL + mysql-connector-python + Pandas.

# The solutions use:
# - INSERT – Create records
# - SELECT – Retrieve records
# - UPDATE – Modify records
# - DELETE – Remove records
# - Python functions and loops
# - Exception handling
# - Database transactions
# - Parameterized SQL queries

# 1. Install required libraries
# pip install mysql-connector-python
# pip install pandas
# pip install sqlalchemy
# pip install pymysql

import mysql.connector

def get_connection():

    conn = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "MySQL@130305_",
        database = "myntra_db"
    )

    return conn