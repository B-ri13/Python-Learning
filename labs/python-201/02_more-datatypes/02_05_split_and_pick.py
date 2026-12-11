# Write a script that takes in a string from the user.
# Using the `split()` method, create a list of all the words in the string
# and print back the most common word in the text.
#
#
#

text = input("Enter some text")

# Convert the string into a list of words
words = text.lower().split()

# Create starting variables
most_common = ""
highest_count = 0

# Find the most common word
for word in words:
    count = words.count(word)
    
    if count > highest_count:
        highest_count = count
        most_common = word
    
# Print the results
print(f"Most common word: {most_common}")
print(f"Number of occurrences: {highest_count}")
