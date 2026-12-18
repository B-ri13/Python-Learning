# Reproduce the functionality of Python's built-in `enumerate()` function.
# Define a function called `my_enumerate()` that takes an iterable as input
# and gives back both the element as well as its index position as an integer.

def my_enumerate(iterable, start: int = 0):
      """Generate pairs containing a count and an element.""" # add your arguments
      
      # add your code implementation
      # Initialize the counter
      index = start
      
      # Loop through the iterable
      for element in iterable:
            
            # Produce a tuple containing the index  and element
            yield (index, element)
            
            # Increment the counter
            index += 1
            
# Test the custom enumerate function
fruits = ["Apple", "Banana", "Cherry"]

for index, fruit in my_enumerate(fruits):
      print(index,fruit)