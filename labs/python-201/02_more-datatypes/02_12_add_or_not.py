# MEMORY GAME WITH SETS
# Continuously collect number input from a user with a `while` loop.
# Confirm that the input can be converted to an integer,
# then add it to a Python `set()`.
# If the element was already in the set, notify the user that their
# their input is a duplicate and deduct a point.
# If the user loses 5 points, quit the program.
# They win if they manage to create a set that has more than 10 items.
#
#
#

numbers = set()
points = 5 

print("Welcome to the Memory Game!")
print("Enter 11 different number to win.")
print("Every duplicate number will cost you a point.")
print("You have 5 points.")

while points > 0:
    
    # Collect number input
    user_input = input("Enter a number: ")
    
    # Confirm that the input is an interger
    try: 
        number = int(user_input)
    except ValueError:
        print("Please enter a valid integer.")
        continue
    
    # Check for duplicate numbers
    if number in numbers:
        points -= 1 
        print("Duplicate number!")
    else:
        numbers.add(number)
        print("Correct! That is a new number.")
        
    print(f"Remaining points: {points}")
    print(f"Unique numbers entered: {len(numbers)}")
    
    # Check if the player has won
    if len(numbers) > 10:
        print("Congratualtions! You won!")
        break
    
# Check if the player has lost
if points == 0:
    print("Game Over! You lost all your points.")  
    
print("thank you for playing!")  