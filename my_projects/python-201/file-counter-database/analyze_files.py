from getpass import getpass
from pprint import pprint
from datetime import datetime

import sqlalchemy

# Connect to MySQL
url = sqlalchemy.URL.create(
    drivername="mysql+pymysql",
    username="python_user",
    password=getpass("Enter MysSQL password: "),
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

# Retrieve saved records
with engine.connect() as connection:
    query = sqlalchemy.select(history)
    rows = connection.execute(query).fetchall()
    
# Analyze the records
total_files = 0 
file_types = {}
daily_counts = {}

for row in rows:
    total_files += row.file_count
    
    extension = row.extension
    day = row.run_date.date()
    
    file_types[extension] = file_types.get(extension, 0) + row.file_count
    daily_counts[day] = daily_counts.get(day, 0) + row.file_count
    
# Display the statistics
print("Total files counted:", total_files)

print("\nFile types:")
pprint(file_types)

if daily_counts:
    print("\nBusiest day:", max(daily_counts, key=daily_counts.get))
    
if file_types:
    print("Most common file type:", max(file_types, key=file_types.get))

# Load the analysis table 
analysis = sqlalchemy.Table(
    "file_counter_analysis",
    metadata,
    autoload_with=engine
)

updated_at = datetime.now()

# Prepare statistics
records = [
    {
        "statistic": "total_files",
        "detail": "all",
        "file_count": total_files,
        "updated_at": updated_at
    }
]

# Add totals for each file type
for extension, count in file_types.items():
    records.append({
        "statistic": "file_type",
        "detail": extension,
        "file_count": count,
        "updated_at": updated_at
    })
    
# Add busiest day
if daily_counts:
    busiest_day = max(daily_counts, key=daily_counts.get)
    
    records.append({
        "statistic": "busiest_day",
        "detail": str(busiest_day),
        "file_count": daily_counts[busiest_day],
        "updated_at": updated_at
    })
    
# Add most common file types, including ties
if file_types:
    highest_count = max(file_types.values())
    
    for extension, count in file_types.items():
        if count == highest_count:
            records.append({
                "statistic": "most_common_type",
                "detail": extension,
                "file_count": count,
                "updated_at": updated_at
            })
            
# Refresh saved statistics
with engine.begin() as connection:
    connection.execute(sqlalchemy.delete(analysis))
    connection.execute(sqlalchemy.insert(analysis), records) 
    
    print("\nAnalysis saved to MySQL.") 