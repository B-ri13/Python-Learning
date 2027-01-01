'''
Using the API from the API section, write a program that makes a request to
get all of the users and all of their tasks.

Create tables in a new local database to model this data.

Think about what tables are required to model this data. Do you need two tables? Three?

Persist the data returned from the API to your database.

NOTE: If you run this several times you will be saving the same information in the table.
To prevent this, you should add a check to see if the record already exists before inserting it.

'''
#
#
#

from getpass import getpass

import requests
import sqlalchemy

# API connection
base_url = "http://demo.codingnomads.co:8080/tasks_api"

# Database connection
url = sqlalchemy.URL.create(
    drivername="mysql+pymysql",
    username="python_user",
    password=getpass("Enter MySQL password: "),
    host="mysql-learning",
    port=3306,
    database="api_tasks"
)

engine = sqlalchemy.create_engine(url)
metadata = sqlalchemy.MetaData()

# Users table
users = sqlalchemy.Table(
    "users", metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer,
                      primary_key=True, autoincrement=False),
    sqlalchemy.Column("first_name", sqlalchemy.String(255)),
    sqlalchemy.Column("last_name", sqlalchemy.String(255)),
    sqlalchemy.Column("email", sqlalchemy.String(255)),
    sqlalchemy.Column("created_at", sqlalchemy.BigInteger),
    sqlalchemy.Column("updated_at", sqlalchemy.BigInteger)
)

# Tasks table
tasks = sqlalchemy.Table(
    "tasks", metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer,
                      primary_key=True, autoincrement=False),
    sqlalchemy.Column("user_id", sqlalchemy.Integer,
                      sqlalchemy.ForeignKey("users.id")),
    sqlalchemy.Column("name", sqlalchemy.String(255)),
    sqlalchemy.Column("description", sqlalchemy.Text),
    sqlalchemy.Column("completed", sqlalchemy.Boolean),
    sqlalchemy.Column("created_at", sqlalchemy.BigInteger),
    sqlalchemy.Column("updated_at", sqlalchemy.BigInteger)
)

metadata.create_all(engine)

print("API database tables created successfully!")

# Retrieve all users
response = requests.get(f"{base_url}/users", timeout=60)
response.raise_for_status()

api_users = response.json()["data"] or []

# Retrieve all tasks
response = requests.get(f"{base_url}/tasks", timeout=60)
response.raise_for_status()

api_tasks = response.json()["data"] or []

# Display total records retrieved
print("Users retrieved:", len(api_users))
print("Tasks retrieved:", len(api_tasks))

# Save users to MySQL
with engine.begin() as connection:

    # Retrieve IDs already stored in MySQL
    existing_user_ids = set(
        connection.execute(
            sqlalchemy.select(users.c.id)
        ).scalars()
    )

    new_users = []

    for user in api_users:
        if user["id"] not in existing_user_ids:
            new_users.append({
                "id": user["id"],
                "first_name": user.get("first_name"),
                "last_name": user.get("last_name"),
                "email": user.get("email"),
                "created_at": user.get("created_at"),
                "updated_at": user.get("updated_at")
            })

            existing_user_ids.add(user["id"])

    if new_users:
        connection.execute(sqlalchemy.insert(users), new_users)

    print("New users inserted:", len(new_users))
    
    # Save tasks to MySQL
with engine.begin() as connection:

    existing_task_ids = set(
        connection.execute(
            sqlalchemy.select(tasks.c.id)
        ).scalars()
    )

    new_tasks = []
    skipped_tasks = 0

    for task in api_tasks:
        if task["id"] in existing_task_ids:
            continue

        # Make sure the associated user exists
        if task["userId"] not in existing_user_ids:
            skipped_tasks += 1
            continue

        new_tasks.append({
            "id": task["id"],
            "user_id": task["userId"],
            "name": task.get("name"),
            "description": task.get("description"),
            "completed": task.get("completed"),
            "created_at": task.get("createdAt"),
            "updated_at": task.get("updatedAt")
        })

        existing_task_ids.add(task["id"])

    if new_tasks:
        connection.execute(sqlalchemy.insert(tasks), new_tasks)

    print("New tasks inserted:", len(new_tasks))
    print("Tasks skipped due to missing users:", skipped_tasks)