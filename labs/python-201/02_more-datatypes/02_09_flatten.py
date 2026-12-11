# Write a script that "flattens" a shallow list. For example:
#
# starter_list = [[1, 2, 3, 4], [5, 6], [7, 8, 9]]
# flattened_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
#
# Note that your input list only contains one level of nested lists.
# This is called a "shallow list".
#
# CHALLENGE: Do some research online and find a solution that works
# to flatten a list of any depth. Can you understand the code used?

starter_list = [[1, 2, 3, 4], [5, 6], [7, 8, 9]]
#
#
#

flattended_list = []

for sublist in starter_list:
    for number in sublist:
        flattended_list.append(number)
        
print(flattended_list)


# Challenge, flatten a list of any depth
deep_list =[[1, 2], [3, [4, [5, 6]]], [7, 8, 9]]

def flatten(items):
    result = []
    
    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
            
    return result 

print(flatten(deep_list))