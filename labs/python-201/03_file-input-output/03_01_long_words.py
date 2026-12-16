# Write a program that reads in `words.txt` and prints only the words
# that have more than 20 characters (not counting whitespace).
#
#
#

import pathlib 

# Find the text file
filepath = pathlib.Path(__file__).parent / "words.txt"

# Open the file in read mode
with open(filepath, "r") as file:
    
    # Loop through each word in the file
    for word in file:
        
        # Remove whitespace
        word = word.strip()
        
        # Check if the word has more then 20 characters
        if len(word) > 20:
            
            # Print the word
            print(word)