# Demonstrate how to create a generator object.
# Print the object to the console to see what you get.
# Then iterate over the generator object and print out each item.
#
#
#

# Create a generator object
numbers = (number for number in range(5))

# Display the generator object
print("Generator object:")
print(numbers)

# Iterate through the generator and display each item
print("\nGenerator values:")

for number in numbers:
    print(number)
    