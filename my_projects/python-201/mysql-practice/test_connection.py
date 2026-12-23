# MySQL Connection Test
# Database connectivity and SQL queries

from getpass import getpass

import pymysql


# Connect to the MySQL database
with pymysql.connect(
    host="mysql-learning",
    port=3306,
    user="python_user",
    password=getpass("Enter MySQL password: "),
    database="python_learning",
    connect_timeout=5,
) as connection:
    
    print("Successfully connected to MySQL.")
    
    # Execute an SQL query
    with connection.cursor() as cursor:
        cursor.execute("SELECT VERSION();") 
        
        # Display the result
        print(f"MySQL version: {cursor.fetchone()}")
    
print("Connection closed.")

