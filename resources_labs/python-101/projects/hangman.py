# Write a Hangman game in Python.
# Users should have a limited amount of attempts to guess a pre-defined word.
# Print feedback to the user when they made a guess,
# and keep track of and communicate their remaining attempts.

# Hard-code a word that needs to be guessed in the script

# Print an explanation to the user

# Display the word as a sequence of blanks, e.g. "_ _ _ _ _" for "hello"

# Ask for user input

# Allow only single-character alphabetic input

# Create a counter for how many tries a user has

# Keep asking them for their guess until they won or lost

# When they find a correct character, display the blank with the word
#   filled in, e.g.: "_ e _ _ _" if they guessed "e" from "hello"

# Display a winning message and the full word if they win

# Display a losing message and quit the game if they don't make it
#
#
#

# Hangman

# Magic word
secret_word = "warlock"

# starting variables
guessed_letters = ""
tries = 5
game_running = True

# Game explaining
print("Welcome to Hangman!")
print("Guess the secret word one letter at a time.")
print("You have 5 chances to guess it right")

# Keep the game running until the player wins or loses
while game_running:
    
    # Display the word as sequence of blanks
    display = ""
    
    for letter in secret_word:
        if letter in guessed_letters:
            display += letter +"_ "
            
    print()
    print(display)
    print(f"Remaining tries: {tries}")
    
    # Ask the user for a letter 
    guess = input("Guess a letter: ").lower()
    
    # Allow only single-character alphabet input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.") 
        
    elif guess in guessed_letters:
        print("you already guessed that letter!")
        
    else:
        guessed_letters += guess 
        
        # Check if the guess is correct
        if guess in secret_word:
            print("Correct quess!")
        else:
            print("Incorrect quess!")
            tries -= 1
            
    # Check if the player has won
    won = True
    
    for letter in secret_word:
        if letter not in guessed_letters:
            won = False
    
    if won == True:
        print(f"Congratualations! The word was {secret_word}!")
        print("You won!")
        game_running = False
        
    # Check if the player has lost
    elif tries == 0:
        print("You ran our of tries!")
        print(f"The secret word was {secret_word}.")
        print("Game Over!")
        game_running = False 
        
print("Thank you for playing Hangman!")
