'''

Please create a new Python application that interfaces with a brand new database.
This application must demonstrate the ability to:

    - create at least 3 tables
    - insert data to each table
    - update data in each table
    - select data from each table
    - delete data from each table
    - use at least one join in a select query

BONUS: Make this application something that a user can interact with from the CLI. Have options
to let the user decide what tables are going to be created, or what data is going to be inserted.
The more dynamic the application, the better!


'''
#
#
#

from getpass import getpass

import sqlalchemy
from decimal import Decimal

# Connect to the print shop database 
url = sqlalchemy.engine.URL.create(
    drivername="mysql+pymysql",
    username="python_user",
    password=getpass("Enter MySQL password: "),
    host="mysql-learning",
    port=3306,
    database="print_shop"
)

engine = sqlalchemy.create_engine(url)
metadata = sqlalchemy.MetaData()

# Materials table
materials = sqlalchemy.Table(
    "materials", metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column("name", sqlalchemy.String(100), nullable=False),
    sqlalchemy.Column("color", sqlalchemy.String(50), nullable=False),
    sqlalchemy.Column("cost_per_kg", sqlalchemy.Numeric(10, 2), nullable=False)
)

# Products table
products = sqlalchemy.Table(
    "products", metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column("name", sqlalchemy.String(100), nullable=False),
    sqlalchemy.Column("material_id", sqlalchemy.Integer,
                      sqlalchemy.ForeignKey("materials.id"), nullable=False),
    sqlalchemy.Column("price", sqlalchemy.Numeric(10, 2), nullable=False)
)

# Orders table
orders = sqlalchemy.Table(
    "orders",
    metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column("product_id", sqlalchemy.Integer,
                      sqlalchemy.ForeignKey("products.id"), nullable=False),
    sqlalchemy.Column("quantity", sqlalchemy.Integer, nullable=False),
    sqlalchemy.Column("status", sqlalchemy.String(50), default="Pending")
)

# Create all three tables
metadata.create_all(engine)

print("Print shop tables created successfully!")

# Select a table 
def select_table():
    print("1. Materials")
    print("2. Products")
    print("3. Orders")
    
    tables = {
        "1": materials,
        "2": products,
        "3": orders
    }
    
    return tables.get(input("Select a table: "))


# Collect record info
def get_record_data(table):
    if table is materials:
        return {
            "name": input("Enter material name: "),
            "color": input("Color: "),
            "cost_per_kg": Decimal(input("Cost per kg: "))
        }
        
    elif table is products:
        return {
            "name": input("Product name: "),
            "material_id": int(input("Material ID: ")),
            "price": Decimal(input("Price: "))
        }
        
    elif table is orders:
        return {
            "product_id": int(input("Product ID: ")),
            "quantity": int(input("Quantity: ")),
            "status": input("Status: ")
        }
        
# Main Menu
while True:
    print("\n--- 3D Print Shop Manager ---")
    print("1. Add Record")
    print("2.View Records")
    print("3. Update Record")
    print("4. Delete Record")
    print("5. View order details")
    print("6. Exit")
    
    choice = input("Select an option: ")
    
    if choice == "6":
        print("Goodbye.")
        break
    
    elif choice == "1":
        table = select_table()
        
        if table is None:
            print("Invalid table.")
            continue
        
        data = get_record_data(table)
        
        with engine.begin() as connection:
            result = connection.execute(sqlalchemy.insert(table).values(**data))

            print("Record added.")
            print("Record ID:", result.inserted_primary_key[0])

    elif choice == "2":
        table = select_table()

        if table is None:
            print("Invalid table.")
            continue

        with engine.connect() as connection:
            query = sqlalchemy.select(table)
            result = connection.execute(query)
            rows = result.mappings().all()

            if not rows:
                print("No records found.")

            for row in rows:
                print(dict(row))

    elif choice == "3":
        table = select_table()

        if table is None:
            print("Invalid table.")
            continue

        record_id = int(input("Enter the ID of the record to update: "))
        data = get_record_data(table)

        with engine.begin() as connection:
            query = sqlalchemy.update(table).where(
                table.c.id == record_id
            ).values(**data)

            result = connection.execute(query)

            if result.rowcount:
                print("Record updated.")
            else:
                print("Record not found.")

    elif choice == "4":
        table = select_table()

        if table is None:
            print("Invalid table.")
            continue

        record_id = int(input("Enter the ID of the record to delete: "))
        confirm = input("Are you sure? (y/n): ")

        if confirm.lower() != "y":
            print("Deletion cancelled.")
            continue

        try:
            with engine.begin() as connection:
                query = sqlalchemy.delete(table).where(
                    table.c.id == record_id
                )

                result = connection.execute(query)

                if result.rowcount:
                    print("Record deleted.")
                else:
                    print("Record not found.")

        except sqlalchemy.exc.IntegrityError:
            print("Cannot delete a record that is still referenced.")

    elif choice == "5":
        with engine.connect() as connection:
            query = sqlalchemy.select(
                orders.columns.id.label("order_id"),
                products.columns.name.label("product"),
                materials.columns.name.label("material"),
                materials.columns.color,
                orders.columns.quantity,
                products.columns.price,
                (products.columns.price * orders.columns.quantity)
                .label("total_price"),
                orders.columns.status
            ).select_from(
                orders.join(
                    products,
                    orders.columns.product_id == products.columns.id
                ).join(
                    materials,
                    products.columns.material_id == materials.columns.id
                )
            )

            result = connection.execute(query)

            for row in result.mappings():
                print(dict(row))

    else:
        print("Invalid option.")