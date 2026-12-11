# Read in 10 numbers from the user.
# Place all 10 numbers into an list in the order they were received.
# Print out the second number received, followed by the 4th, 
# then the 6th, then the 8th, then the 10th.
# Then print out the 9th, 7th, 5th, 3rd, and 1st number:
#
# Example input:  1,2,3,4,5,6,7,8,9,10
# Example output: 2,4,6,8,10,9,7,5,3,1
#
#
#

numbers =[]

# Collect 10 numbers from the user
for i in range(10):
    number = int(input(f"Enter number {i + 1}: "))
    numbers.append(number) 
    
# Select the even positons
even = numbers[1::2]

# Select the odd positions in reverse order
odd = numbers[-2::-2]

# Combine both lists
result = even + odd

print(result)