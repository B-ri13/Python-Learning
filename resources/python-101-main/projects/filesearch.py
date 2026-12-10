# Write a script that searches a folder you specify (as well as its subfolders, up
# to two levels deep) and compiles a list of all `.jpg` files contained in there.
# The list should include the complete path of each `.jpg` file.
# 
# You should train:
# 
# - Using `for` loops
# - Using conditional statements
# - Working with `pathlib`
# - Thinking about nested loops
# 
# If you are feeling bold, create a list containing each type of file extension
# you find in the folder.
# Start with a small folder to make it easy to check whether your program is
# working correctly. Then search a bigger folder.
# This program should work for any specified folder on your computer.
#
#
#

# File Search

# Import pathlib
import pathlib

# Ask the user which folder to search
folder = input("Enter the folder you want to search: ")

# Find the path to the folder
path = pathlib.Path.cwd().joinpath(folder)

# Create an empty list for the JPG files
jpg_files = []

# Search the main folder 
for filepath in path.iterdir():
    
    if filepath.is_file() and filepath.suffix == ".jpg":
        jpg_files.append(filepath)
    
    # Search the first level of subfolders
    elif filepath.is_dir():
        for subfolder in filepath.iterdir():
            
            if subfolder.is_file() and subfolder.suffix == ".jpg":
                jpg_files.append(subfolder) 
                
            # Search the second level of subfolders
            elif subfolder.is_dir():
                for nested_folder in subfolder.iterdir():
                    
                    if nested_folder.is_file() and nested_folder.suffix == ".jpg":
                        jpg_files.append(nested_folder)
                        
# Print all JPG files found
print(f"{'JPG FILES FOUND':^60}")
print("-" * 60)

for file in jpg_files:
    print(file)
    
print("-" * 60)
print(f"Total JPG files found: {len(jpg_files)}")