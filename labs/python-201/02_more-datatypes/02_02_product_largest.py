# Take in a few numbers from the user and place them in a list.
# If you want, you can instead use the provided randomly generated
# list called `randlist` to simulate the user input.
#
# Find the largest number in the list and print the result.
# Calculate the product of all of the numbers in the list.

from resources import randlist

print(randlist)
#
#
#

# Find the largest number
print(f"Largest number: {max(randlist)}")

# Calculate the product of all the numbers
product = 1 

for number in randlist:
    product *= number 
    
print(f"Product: {product}")
