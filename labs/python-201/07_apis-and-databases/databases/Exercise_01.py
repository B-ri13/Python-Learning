'''

All of the following exercises should be done using sqlalchemy.

Using the provided database schema, write the necessary code to print information about the film and category table.

'''
#
#
#

from getpass import getpass

import sqlalchemy 

# Connect to MySQL
url = sqlalchemy.URL.create(
    drivername="mysql+pymysql",
    username="python_user",
    password=getpass("Enter MySQL password:"),
    host="mysql-learning",
    port=3306,
    database="sakila"
)

engine = sqlalchemy.create_engine(url)
metadata = sqlalchemy.MetaData()

# Reflect existing tables 
film = sqlalchemy.Table("film", metadata, autoload_with=engine)
category = sqlalchemy.Table("category", metadata, autoload_with=engine)

# Display table information
print("\nFilm table columns:")
for column in film.columns:
    print(column.name, column.type)
    
print("\nCategory table columns:")
for column in category.columns:
    print(column.name, column.type)