# Rock-Paper-Scissors Game

# Instructions
# generate a random number 0-2 to use for the computer's hand
# call the function get_hand to get the string representation of the user's hand
# call the function get_hand to get the string representation of the computer's hand
# call the function determine_winner to figure out who won
# print out the player hand and computer hand
# print out the winner


import random

# Convert a number into irs corresponding hand
def get_hand(hand: int) -> str:
    """Convert an integer into a rock-paper-scissors hand.

    Args:
        hand (int): The number representing the hand.

    Returns:
        str: The name of the selected hand.
    """
    
    if hand == 0:
        return "Scissors"
    elif hand == 1:
        return "Rock"
    elif hand == 2:
        return "Paper"
    else: 
        return"Invalid hand"
    
# Determine the winner of the game
def determine_winner(player: str, computer: str) -> str:
    """Determine the winner based on both selected hands.

    Args:
        player (str): The player's hand.
        computer (str): The computer's hand.

    Returns:
        str: The result of the game.
    """ 
    # Check for a tie
    if player == computer:
        return "Its a tie!"
    
    # Check if the player wins
    elif (
        (player == "Rock" and computer == "Scissors")
        or (player == "Paper" and computer == "Rock")
        or (player == "Scissors" and computer == "Paper")     
    ):
        return "You Win!"
    
    # Otherwise the computer wins
    else:
        return "Computer wins!"
    
# Introduce the game
print("Welcome to Rock-Paper-Scissors!")
print("0 = Scissors")
print("1 = Rock")
print("2 = Paper")

# Keep the game running
while True:

    # Get the players choice
    choice = input("\nChoose your hand (0-2) or type quit: ").strip().lower()
    
    # Allow the player to quit
    if choice == "quit":
        print("Thanks for playing!")
        break
    
    # Validate the players input
    if choice not in ("0", "1", "2"):
        print("Invalid choice> Please enter 0, 1, or 2.")
        continue
    
    # Convert the players choice into an integer
    player_choice = int(choice)
    

    # Generate the computers choice
    computer_choice = random.randint(0, 2)

    # Convert both choices into strings
    player_hand = get_hand(player_choice)
    computer_hand = get_hand(computer_choice)

    # Determine the winner
    winner = determine_winner(player_hand, computer_hand)

    # Display the results
    print(f"\nPlayer chose: {player_hand}")
    print(F"Computer chose: {computer_hand}")
    print(winner)