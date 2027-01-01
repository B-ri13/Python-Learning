'''
Consider each of the tasks below as a separate database query. Using SQLAlchemy, which is the necessary code to:

- Select all the actors with the first name of your choice

- Select all the actors and the films they have been in

- Select all the actors that have appeared in a category of a comedy of your choice

- Select all the comedic films and sort them by rental rate

- Using one of the statements above, add a GROUP BY statement of your choice

- Using one of the statements above, add a ORDER BY statement of your choice

'''
#
#
#

from getpass import getpass

import sqlalchemy

url = sqlalchemy.URL.create(
    drivername="mysql+pymysql",
    username="python_user",
    password=getpass("Enter MySQL password: "),
    host="mysql-learning",
    port=3306,
    database="sakila"
)

engine = sqlalchemy.create_engine(url)
metadata = sqlalchemy.MetaData()

actor = sqlalchemy.Table(
    "actor", metadata, autoload_with=engine
)

film = sqlalchemy.Table(
    "film", metadata, autoload_with=engine
)

film_actor = sqlalchemy.Table(
    "film_actor", metadata, autoload_with=engine
)

category = sqlalchemy.Table(
    "category", metadata, autoload_with=engine
)

film_category = sqlalchemy.Table(
    "film_category", metadata, autoload_with=engine
)

# Query 1: Select actors by first name
with engine.connect() as connection:
    query = sqlalchemy.select(actor).where(
        actor.columns.first_name == "PENELOPE"
    )

    result = connection.execute(query)

    for row in result:
        print(row)
 
# Query 2: Select actors and their films
with engine.connect() as connection:
    query = sqlalchemy.select(
        actor.columns.first_name,
        actor.columns.last_name,
        film.columns.title
    ).select_from(
        actor.join(
            film_actor,
            actor.columns.actor_id == film_actor.columns.actor_id
        ).join(
            film,
            film_actor.columns.film_id == film.columns.film_id
        )
    )

    result = connection.execute(query)

    for row in result:
        print(row)
        
# Query 3: Select actors who appear in comedies
with engine.connect() as connection:
    query = sqlalchemy.select(
        actor.columns.first_name,
        actor.columns.last_name
    ).select_from(
        actor.join(
            film_actor,
            actor.columns.actor_id == film_actor.columns.actor_id
        ).join(
            film_category,
            film_actor.columns.film_id == film_category.columns.film_id
        ).join(
            category,
            film_category.columns.category_id == category.columns.category_id
        )
    ).where(
        category.columns.name == "Comedy"
    ).distinct()

    result = connection.execute(query)

    for row in result:
        print(row) 
        
# Query 4: Select comedic films sorted by rental rate
with engine.connect() as connection: 
    query = sqlalchemy.select(
        film.columns.title,
        film.columns.rental_rate
    ).select_from(
        film.join(
            film_category,
            film.columns.film_id == film_category.columns.film_id
        ).join(
            category,
            film_category.columns.category_id == category.columns.category_id
        )
    ).where(
        category.columns.name == "Comedy"
    ).order_by(
        film.columns.rental_rate.asc()
    )

    result = connection.execute(query)

    for row in result:
        print(row)   
        
# Query 5: Count films for each actor
with engine.connect() as connection:
    query = sqlalchemy.select(
        actor.columns.first_name,
        actor.columns.last_name,
        sqlalchemy.func.count(
            film_actor.columns.film_id
        ).label("total_films")
    ).select_from(
        actor.join(
            film_actor,
            actor.columns.actor_id == film_actor.columns.actor_id
        )
    ).group_by(
        actor.columns.actor_id,
        actor.columns.first_name,
        actor.columns.last_name
    )

    result = connection.execute(query)

    for row in result:
        print(row)  
        
# Query 6: Sort actors by total films
with engine.connect() as connection:
    query = sqlalchemy.select(
        actor.columns.first_name,
        actor.columns.last_name,
        sqlalchemy.func.count(
            film_actor.columns.film_id
        ).label("total_films")
    ).select_from(
        actor.join(
            film_actor,
            actor.columns.actor_id == film_actor.columns.actor_id
        )
    ).group_by(
        actor.columns.actor_id,
        actor.columns.first_name,
        actor.columns.last_name
    ).order_by(
        sqlalchemy.func.count(film_actor.columns.film_id).desc()
    )

    result = connection.execute(query)

    for row in result:
        print(row)                        