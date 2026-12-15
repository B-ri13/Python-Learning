# Add the code for the file counter script that you wrote in the course.

# File Counter 

# Import pathlib and pprint
import pathlib
from pprint import pprint

# Find the path to my desktop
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
            
# Print the dictionary
pprint(file_counts)

# Move file types that have more then fice files
for filepath in list(desktop.iterdir()):
    
    if filepath.is_file():
        
        extension = filepath.suffix.lower()
        
        if extension != "" and file_counts[extension] > 5:
            
            # Create a folder for the file type
            folder_name = extension[1:]
            new_path = desktop.joinpath(folder_name)
            new_path.mkdir(exist_ok=True)
            
            # Create the destination file path
            new_filepath = new_path.joinpath(filepath.name)
            
            # Move the file without overwriting wexisting files
            if not new_filepath.exists():
                filepath.replace(new_filepath)
                print(f"Moved: {filepath.name}")
            else:
                print(f"skipped: {filepath.name}")
                
print("Finished organizing files!")