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
