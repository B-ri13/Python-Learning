# Write a function named `stats()` that takes in a list of numbers
# and finds the maximum, minimum, average and sum of the numbers.
# Print these values to the console you call the function.

example_list = [1, 2, 3, 4, 5, 6, 7]

def stats(numbers):
  
  # Find the maximum number
  maximum = max(numbers)
  
  # Find the minimum number
  minimum = min(numbers)
  
  # Find the average
  average = sum(numbers) / len(numbers)
  
  # Find the sum
  total = sum(numbers)
  
  #Print the results
  print(f"Maximum: {maximum}")
  print(f"Minimum: {minimum}")
  print(f"Average: {average}")
  print(f"Sum: {total}")
  
# call the function below here
stats(example_list)