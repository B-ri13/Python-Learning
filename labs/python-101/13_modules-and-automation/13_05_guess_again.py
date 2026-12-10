# Re-create the guess-my-number game from scratch. Don't peek!
# This time, give your players only a certain amount of tries 
# before they lose.
#
#
#
import random

num = random.randint(1,10)
guess = None
tries = 3

for attempt in range(tries):
    guess = input("guess a number between 1 and 10: ")
    guess = int(guess)
    
    if guess == num:
        print("Congratulations! You won!")
        break
    else:
        print("Nope, sorry. try again!")
        print(f"Remaining tries: {tries - attempt - 1}")
        
if guess != num:
    print("Game over!")
    print(F"The correct number was {num}.")
