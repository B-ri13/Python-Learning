
from getpass import getpass

import sqlalchemy

url = sqlalchemy.URL.create(
    drivername="mysql+pymysql",
    username="python_user",
    password=getpass("Enter MySQL password: "),
    host="mysql-learning",
    port=3306,
    database="sakila",
)

engine = sqlalchemy.create_engine(url)

metadata = sqlalchemy.MetaData()

actor = sqlalchemy.Table(
    "actor", metadata, autoload_with=engine
)

film = sqlalchemy.Table(
    "film", metadata, autoload_with=engine
)

payment = sqlalchemy.Table(
    "payment", metadata, autoload_with=engine
)

customer = sqlalchemy.Table(
    "customer", metadata, autoload_with=engine
)

students = sqlalchemy.Table(
    "students",
    metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column("first_name", sqlalchemy.String(50)),
    sqlalchemy.Column("last_name", sqlalchemy.String(50)),
    sqlalchemy.Column("age", sqlalchemy.Integer)
)

students.create(engine, checkfirst=True)

print("Students table created successfully!")

class Student:
    def __init__(self, first_name, last_name, age):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age


with engine.connect() as connection:
    query = sqlalchemy.select(students)
    result = connection.execute(query)

    student_list = []

    for row in result:
        student = Student(
            row.first_name,
            row.last_name,
            row.age
        )

        student_list.append(student)

    for student in student_list:
        print(f"{student.first_name} {student.last_name}: {student.age}")