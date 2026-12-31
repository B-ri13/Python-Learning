import pathlib
from datetime import datetime
from getpass import getpass
from pprint import pprint

import sqlalchemy

# Connect to MySQL
url = sqlalchemy.URL.create(
    drivername="mysql+pymysql",
    username="python_user",
    password=getpass("Enter MySQL password: "),
    host="mysql-learning",
    port=3306,
    database="python_learning"
)

engine = sqlalchemy.create_engine(url)
metadata = sqlalchemy.MetaData()

history = sqlalchemy.Table(
    "file_counter_history",
    metadata,
    autoload_with=engine
)

# Fing the practice desktop
desktop = pathlib.Path(__file__).resolve().parents[3] / "practice_desktop"

# Count files
file_counts = {}

for filepath in desktop.iterdir():
    if filepath.is_file():
        extension = filepath.suffix.lower()
        file_counts[extension] = file_counts.get(extension, 0) + 1
        
pprint(file_counts)

# Record the current date and time 
run_date = datetime.now()

# Save the results ro MySQL
with engine.begin() as connection:
    for extension, count in file_counts.items():
        query = sqlalchemy.insert(history).values(
            run_date=run_date,
            extension=extension,
            file_count=count
        )
        
        connection.execute(query)
        
print("File counts saved to MySQL.")