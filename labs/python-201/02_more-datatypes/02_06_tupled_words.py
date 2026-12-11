# Write a script that takes a string from the user
# and creates a list that contains a tuple for each word.
# For example:

# input = "hello world"
# result_list = [('h', 'e', 'l', 'l', 'o'), ('w', 'o', 'r', 'l', 'd')]
#
#

text = input("Enter some text: ")

# Split the text into a list of words 
words = text.split()

# Create a empty list
result_list = []

# Convert each word into a tuple
for word in words:
    result_list.append(tuple(word))
    
# Print the result
print(result_list)

