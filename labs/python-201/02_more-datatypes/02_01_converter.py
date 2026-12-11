# Convert a string to a tuple and print out the result.
# What do you see?
# What happens if you try to iterate over your tuple of characters?
# Do you notice any difference to iterating over the string?
#
#
#
string = "codingnomads"

# Convert the string to a tuple
characters = tuple(string)

print(characters)

# Iterate over the original string
for character in characters:
    print(character)
    
# Iterate over the original string
for character in string:
    print(character)