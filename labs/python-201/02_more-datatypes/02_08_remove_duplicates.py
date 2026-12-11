# Write code that removes all duplicates from a list.
# Solve this challenge in two ways:
# 1. Convert to a different data type
# 2. Use a loop and a second list to solve it more manually

list_ = [1, 2, 3, 4, 3, 4, 5]
#
#
#

# Method 1, Convert to a set and back to list
new_list = list(set(list_))
print(new_list)

# Method 2, Use a loop and a second list
unique_list = []

for number in list_:
    if number not in unique_list:
        unique_list.append(number)
        
print(unique_list)


