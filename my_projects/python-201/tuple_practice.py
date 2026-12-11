# Tuple practice

# Create a tuple
classes = ("Warlock", "Shaman", "Paladin", "Druid")

# Create a loop and iterate over the tuple
# Print out each element
for char in classes:
    print(char)
    
# Access the second letter of the second element
print(classes[1][1])

# Iterate over the tuple and print the last letter of each string
for char in classes:
    print(char[-1])