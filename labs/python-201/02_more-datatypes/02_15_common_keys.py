# Write a script that takes the following two dictionaries
# and creates a new dictionary by combining the common keys
# and adding the values of duplicate keys together.
# Use `for` loops to iterate over these dictionaries
# to accomplish this task.
#
# Example output:
# result = {"a": 3, "b": 2, "c": 7 , "d": 2}

dict_1 = {"a": 1, "b": 2, "c": 3}
dict_2 = {"a": 2, "c": 4 , "d": 2}
#
#
#

# Create a empty dictionary
result = {}

# Add keys and values from the first dictionary
for key, value in dict_1.items():
    result[key] = value
    
# Combine the second dictionary with the first
for key, value in dict_2.items():
    if key in result:
        result[key] += value
    else:
        result[key] = value
        
# Print the combined dictonary
print(result)        