# Adapt your Generator expression from the previous exercise:
# Add a floor division by 1111 on it.
# What numbers do you get?
#
#
#

nums = range(1,1000000)

# Create a generator that filters and divides the numbers
divisible = (number // 1111 for number in nums if number % 1111 == 0)

# Display each result
for number in divisible:
    print(number)
    