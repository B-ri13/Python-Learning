# Solution 06 - Tuple sorting
# Sort a list of tuples based on their numerical values
# using python's operator module.   

from operator import itemgetter


# Define the unsorted list
unsorted_list: list[tuple[str, int]] = [
    ("first_element", 4),
    ("second_element", 2),
    ("third_element", 6),
]

# Sort the tuples based on their second element
sorted_list: list[tuple[str, int]] = sorted(
    unsorted_list, key=itemgetter(1)
)

# Display the priginal list 
print(f"Original list: {unsorted_list}")

# Display the sorted list
print(f"Sorted list: {sorted_list}")
