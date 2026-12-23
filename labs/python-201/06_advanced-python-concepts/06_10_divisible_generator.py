# Create a Generator that loops over the given range and prints out only
# the items that are divisible by 1111.

nums = range(1, 1000000)
#
#
#


# Create a generator containing numbers divisible by 1111
divisible = (number for number in nums if number % 1111 == 0)

# Iterate through the generator and display each number
for number in divisible:
    print(number)
    