# Write a script that reads in the contents of `words.txt`
# and writes the contents in reverse to a new file `words_reverse.txt`.
#
#
#

import pathlib  

# Find the original text file
filepath = pathlib.Path(__file__).parent / "words.txt"

# Create the new text file path
reverse_filepath = pathlib.Path(__file__).parent / "words_reverse.txt"

# Open and read the original file
with open(filepath, "r") as file:
    contents = file.read()
    
# Reverse the contents
reversed_contents = contents[::-1]  

# Write the reversed contents to the new file
with open(reverse_filepath, "w") as file:
    file.write(reversed_contents) 
    
# Confirm the file was created
print("Reversed file successfully created!")