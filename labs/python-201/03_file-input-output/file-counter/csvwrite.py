# Write the file counts to a `.csv` file.
#
#
#

import csv 
import pathlib

# Find the path is my desktop
desktop = pathlib.Path.cwd().joinpath("practice_desktop")

# Create a dictionary to store the file counts
file_counts = {}

# Loop through all the files on the desktop
for filepath in desktop.iterdir():
    
    # Make sure the path is a file
    if filepath.is_file():
        
        # Get the file extension
        extension = filepath.suffix.lower()
        
        # Count each file type
        if extension in file_counts:
            file_counts[extension] += 1 
        else:
            file_counts[extension] = 1
            
# Create the csv file in write mode
csv_path = pathlib.Path(__file__).parent / "practice_filecounts.csv"

# Open the CSV file in write mode
with open(csv_path, "w", newline="") as file:
    
    # Create a CSV writer
    writer = csv.writer(file)
    
    # Write the column headers
    writer.writerow(["file Type", "Count"])
    
    # Write the file counts
    for extension, count in file_counts.items():
        writer.writerow([extension, count])
        
# Confirm the CSV file was created
print("File counts successfully saved!")
print(f"File location: {csv_path}")
