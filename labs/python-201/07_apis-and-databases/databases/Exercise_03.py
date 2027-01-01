'''
Update all films in the film table to a rental_duration value of 10,
if the length of the movie is more than 150.

'''
#
#
#

from getpass import getpass

import sqlalchemy

# Connect to MySQL
url = sqlalchemy.engine.URL.create(
    drivername="mysql+pymysql",
    username="python_user",
    password=getpass("Enter MySQL password: "),
    host="mysql-learning",
    port=3306,
    database="sakila"
)

engine = sqlalchemy.create_engine(url)
metadata = sqlalchemy.MetaData()

film = sqlalchemy.Table(
    "film", metadata, autoload_with=engine
)  

# Update films with length greater than 150
with engine.begin() as connection:
    query = sqlalchemy.update(film).where(
        film.columns.length > 150
    ).values(rental_duration=10)

    result = connection.execute(query)
    print("Rows matched:", result.rowcount)