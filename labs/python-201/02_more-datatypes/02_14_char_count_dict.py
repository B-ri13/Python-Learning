# Write a script that takes a text input from the user
# and creates a dictionary that maps the letters in the string
# to the number of times they occur. For example:
#
# user_input = "hello"
# result = {"h": 1, "e": 1, "l": 2, "o": 1}
#
#
#

user_input = input("Enter some text: ")

# Create a empty dictionary
result = {}

# Loop through each letter
for letter in user_input:
    if letter in result:
        result[letter] += 1 
    else:
        result[letter] = 1 
        
# Print the dictionary
print(result)

