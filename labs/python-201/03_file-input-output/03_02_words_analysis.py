# Read in all the words from the `words.txt` file.
# Then find and print:

# 1. The shortest word (if there is a tie, print all)
# 2. The longest word (if there is a tie, print all)
# 3. The total number of words in the file.
#
#
#

import pathlib

# Find the text file
filepath = pathlib.Path(__file__).parent / "words.txt"

# Create a list to store the words
words = []

# Open the file in read mode
with open(filepath, "r") as file:
    
    # Read each word from the file
    for word in file:
        
        # Remove whitespace
        word = word.strip()
        
        # Add the word to the list if it is not empty
        if word: 
            words.append(word)
            
# Find the shortest word length
shortest_length = min(len(word) for word in words)

# Find the longest word length
longest_length = max(len(word) for word in words)

# Find and print all the shortest words
print("Shortest words:")

for word in words:
    if len(word) == shortest_length:
        print(word)
        
print(f"Character length: {shortest_length}")

# Find and print all the longest words
print("\nLongest words:")

for word in words: 
    if len(word) == longest_length:
        print(word)
        
print(f"Character Length: {longest_length}")

# Print the total number of words
print(f"\nTotal number of words: {len(words)}")