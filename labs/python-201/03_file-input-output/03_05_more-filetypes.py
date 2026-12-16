# Adapt your file counter script so that it records more different file types
# in your CSV file. Remember that the format of your output needs to be
# consistent across multiple runs of your script. This means you'll need to
# make a compromise and choose which file types you want to record beforehand.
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
csv_path = pathlib.Path(__file__).resolve().parent / "file-counter" / "filecounts_histort.csv"

# Choose the file types to record
file_counts = {
    ".txt": 0,
    ".pdf": 0,
    ".png": 0,
    ".jpg": 0,
    ".jpeg": 0,
    ".gif": 0,
    ".csv": 0,
    ".json": 0,
    ".md": 0,
    ".py": 0,
    ".html": 0,
    ".docx": 0,
    ".xlsx": 0,
    ".mp3": 0,
    ".mp4": 0,
    ".zip": 0,
    ".stl": 0,
    ".gcode": 0,
    "No extension": 0,
    "Other": 0
}

# Loop through all the files on the desktop
for filepath in desktop.iterdir():
    
    # Make sure tha path is a file
    if filepath.is_file():
        
        # Get the file extension
        extension = filepath.suffix.lower()
        
        # Count each file type
        if extension in file_counts:
            file_counts[extension] += 1 
        
        elif extension == "":
            file_counts["No extension"] += 1 
        
        else:
            file_counts["Other"] += 1
            
# Check if the CSV file needs column headers
write_header = not csv_path.exists() or csv_path.stat().st_size == 0

# Open the CSV file in append mode
with csv_path.open("a", newline="") as file:
    
    # Create a CSV writer
    writer = csv.writer(file)
    
    # Write the headers if needed
    if write_header:
        writer.writerow(file_counts.keys())
        
    # Write the file counts
    writer.writerow(file_counts.values())
    
# Display the current file counts
print("File Type Counter") 
print("------------------")

for extension, count in file_counts.items():
    print(f"{extension}: {count}") 
    
# Confirm the file was updated
print("\nFile counts successfully saves!") 
print(f"File location: {csv_path}")    