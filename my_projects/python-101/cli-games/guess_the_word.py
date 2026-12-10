# Guess the Word Game

secret_word = "warlock"
guess = None
tries = 3

print("Welcome to Guess the Word!")
print("You have three chances to guess the secret word.")
print("Category: Fantasy character classes")
print("Hint: The word contains 7 letters.")

for attempt in range(tries):
    guess = input("Guess the word: ").lower()

    if guess == secret_word:
        print("Congratulations! You won!")
        break
    else:
        print("Incorrect guess!")
        print(f"Remaining tries: {tries - attempt - 1}")

        if attempt == 0:
            print("Hint: This class uses dark magic.")
        elif attempt == 1:
            print("Hint: This class can summon demons.")

if guess != secret_word:
    print("Game Over!")
    print(f"The secret word was {secret_word}.")

print("Thank you for playing!")