# Use a lambda expression to sort a list of tuples based on
# the number value in the tuple. For example:
#
# unsorted_list = [('first_element', 4), ('second_element', 2), ('third_element', 6)]
# sorted_list = [('second_element', 2), ('first_element', 4), ('third_element', 6)]

unsorted_list = [('first_element', 4), ('second_element', 2), ('third_element', 6)]

# Sort the tuples based on their numerical values
sorted_list: list[tuple[str, int]] = sorted(unsorted_list, key=lambda item: item[1])

# Display the sorted list
print(sorted_list)
