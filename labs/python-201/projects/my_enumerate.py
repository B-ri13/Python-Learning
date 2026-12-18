# Reproduce the functionality of Python's built-in `enumerate()` function.
# Define a function called `my_enumerate()` that takes an iterable as input
# and gives back both the element as well as its index position as an integer.
#
#
#

from collections.abc import Iterable, Iterator


def my_enumerate[T](iterable: Iterable[T], start: int = 0) -> Iterator[tuple[int, T]]:
      """Generate pairs containing a count and an element.
      
      Args:
          iterable: The collection or iterator to loop through.
          start: The starting counter value.
            
      Yields:
            tuple[int, T]: The current count and corresponding element.
      """ 
      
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
      
# Test a custom starting position
for index, fruit in my_enumerate(fruits, start=5):
      print(index, fruit)
      
# Compare custom enumerate with built in enumerate
print(list(my_enumerate(fruits)) == list(enumerate(fruits)))
