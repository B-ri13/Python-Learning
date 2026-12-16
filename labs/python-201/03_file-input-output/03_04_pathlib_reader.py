# Refactor your file counter script to use `pathlib` also for
# reading and writing to your CSV file. Make sure to handle the
# path in a way so that you can run the script from anywhere.
#
#
#

import csv
import pathlib

# Find the root directory of the project
project_root = pathlib.Path(__file__).resolve().parents[3]

# Find the path to my desktop
desktop = project_root / "practice_desktop"

# Find the CSV file path
csv_path = pathlib.Path(__file__).parent / "file-counter" / "practice_filecounts.csv"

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
            
# Open the CSV file using pathlib in write mode
with csv_path.open("w", newline="") as file:
    
    # Create a CSV writer
    writer = csv.writer(file)
    
    # Write the column headers
    writer.writerow(["File Type", "Count"])
    
    # Write the file counts
    for extension, count in file_counts.items():
        writer.writerow([extension, count])
        
print("File counts successfully saved!")

# Open the csv file using pathlib in read mode
with csv_path.open("r", newline="") as file:
    
    # Create a CSV reader 
    reader = csv.reader(file) 
    
    # Skip the column headers
    next(reader)
    
    # Read and display the file counts
    print("\nFile Type Counter")
    print("--------------------") 
    
    for row in reader:
        extension = row[0] 
        count = int(row[1]) 
        
        print(f"{extension}: {count}")
        
# Display the CSV file location
print(f"\nFile location: {csv_path}")
