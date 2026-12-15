# Use the `csv` module to read in and count the different file types.
#
#
#

import csv
import pathlib

# Find the csv file
filepath = pathlib.Path(__file__).parent / "filecounts.csv"

# Create a dictionary for the file count
file_counts = {
    "No extension": 0,
    ".csv": 0,
    ".md": 0,
    ".png": 0
}

# Open and read the csv file
with open(filepath, "r", newline="") as file:
    
    reader = csv.reader(file)
    
    # Loop through each row
    for row in reader:
        
        file_counts["No extension"] += int(row[0])
        file_counts[".csv"] += int(row[1])
        file_counts[".md"] += int(row[2])
        file_counts[".png"] += int(row[3])
        
# Display the results
print("File Type Counter")
print("-------------------")

for extension, count in file_counts.items():
    print(f"{extension}: {count}")