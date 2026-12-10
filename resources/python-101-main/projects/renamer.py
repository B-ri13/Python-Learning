# Move and rename all .png files on your Desktop

# Identify all screenshots on your Desktop

# Create a new directory

# Move and rename all screenshots
#
#
#

import pathlib

# Ask the user which folder to use
folder = input("Enter the folder you want to organize: ")

# Find the path to the folder
path = pathlib.Path.cwd().joinpath(folder)

# Set the default name and counter
default_name = "file"
counter = 1

# Loop through all the files in the folder
for filepath in sorted(path.iterdir()):
    
    # Check if the path is a file
    if filepath.is_file():
        
        # Create a new file name
        new_name = f"{default_name}_{counter}{filepath.suffix}"
        
        # Create a new file path
        new_path = path.joinpath(new_name)
        
        # Prevent overwriting existing files
        while new_path.exists():
            counter += 1
            new_name = f"{default_name}_{counter}{filepath.suffix}"
            new_path = path.joinpath(new_name)
            
        # Rename the file
        filepath.rename(new_path)
        
        print(f"{filepath.name} -> {new_name}")
        
        # Increase the counter
        counter += 1
        
print("Finished renaming files!")