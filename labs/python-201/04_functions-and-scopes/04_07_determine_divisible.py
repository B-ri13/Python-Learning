# Write a script where you complete the following tasks:
# - define a function that determines whether the number is
#   divisible by 4 OR 7 and returns a boolean
# - define a function that determines whether a number is
#   divisible by both 4 AND 7 and returns a boolean
# - take in a number from the user between 1 and 1,000,000,000
# - call your functions, passing in the user input as the arguments,
#   and set their output equal to new variables 
# - print your the result variables with descriptive messages
#
#
#

# Define a function that checks the divisibility by 4 or 7
def divisible_or(number):
    return number % 4 == 0 or number % 7 == 0

# Define a function that checks the divisibility by 4 and 7 
def divisible_and(number):
    return number % 4 == 0 and number % 7 ==0

# Ask the user for a number 
while True:  
    
    try:
        number = int(input("Enter a number between 1 and 1,000,000,000: "))
        
        # Validate the number
        if 1 <= number <= 1_000_000_000:
            break
        
        else:
            print("Your number is outside the allowed range.")
            
    except ValueError:
        print("Please enter a valid whole number.")
        
# Call the funcitons and store the results
or_result = divisible_or(number)
and_result = divisible_and(number)

# Display the results
print(f"\nYour number: {number:,}")
print(f"Divisible by 4 OR 7: {or_result}")
print(f"Divisible by 4 AND 7: {and_result}")