import mysql.connector

def get_connection():


    conn = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "MySQL@130305_",
        database = "myntra_dbase"
    )


    return conn