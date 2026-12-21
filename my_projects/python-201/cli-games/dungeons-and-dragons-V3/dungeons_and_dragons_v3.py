# Dungeons and Dragons V3
# File input/output, functions, and game state 

import json
import random
from pathlib import Path
from typing import TypedDict, cast


# Configure the save file and enemy strengths
SAVE_FILE = Path(__file__).with_name("dungeons_save_v3.json")

ENEMY_STRENGTH = {
    "goblin": 8,
    "dragon": 17
}


# Define the structure of a room 
class Room(TypedDict):
    """Describe a dungeon room."""

    description: str
    item: str | None
    opponent: str | None
    
    
# Define the structure of the game state 
class GameState(TypedDict):
    """Store the players progress and dungeon state."""
    
    name: str 
    health: int
    gold: int
    inventory: list[str]
    location: str
    result: str
    rooms: dict[str, Room]
    
    
# Create a new game
def new_game(name: str) -> GameState:
    """Create a new adventure with its initial state."""
    
    return {
        "name": name,
        "health": 100,
        "gold": 0,
        "inventory": [],
        "location": "main",
        "result": "playing",
        "rooms": {
            "left": {
                "description": "You enter a dark and seemingly empty room.",
                "item": "sword",
                "opponent": None,
            },
            "right": {
                "description": "You enter a massive chamber.",
                "item": None,
                "opponent": "dragon",
            },
            "armory": {
                "description": "You discover and abandoned armory.",
                "item": "diamond sword",
                "opponent": None
            },
            "storage": {
                "description": "You enter an old storage room.",
                "item": "shield",
                "opponent": None,
            },
            "guard": {
                "description": "You enter the dungeons guard room.",
                "item": None,
                "opponent": "goblin",
            },
            "hallway":{
                "description": "You enter a long and empty hallway.",
                "item": None,
                "opponent": None,
            },                
        },
    }
    
# Save the game 
def save_game(game: GameState) -> bool:
    """Save the players progress to a JSON file."""
    
    try:
        with SAVE_FILE.open("w", encoding="utf-8") as file:
            json.dump(game, file, indent=4)
            
        print("Game Saved")
        return True
    
    except OSError as error:
        print(f"Could not save the game: {error}")
        return False
    
    
# Load a previously saved game
def load_game() -> GameState | None:
    """Load a previously saved adventure:"""
    
    try:
        with SAVE_FILE.open("r", encoding="utf-8") as file:
            data: object = json.load(file)
            
        if not isinstance(data, dict):
            raise ValueError("Invalid Save")
            
        game = cast(GameState, data)
        
        if not GameState.__required_keys__ <= game.keys():
            raise ValueError("Missing save information")
        
        print(f"Welcome back, {game['name']}!")
        return game
    except FileNotFoundError:
        print("No saved game was found.")
        
    except (OSError, ValueError):
        print("Could not read the save")
        
    return None

# Display the players stats
def show_status(game: GameState) -> None:
    """Display the players current stats."""
    
    print(f"Player: {game['name']}")
    print(f"Health: {game['health']}/100")
    print(f"Gold: {game['gold']}")
    print(f"Inventory: {game['inventory']}")
    
    
# Remove a item from inventory
def drop_item(game: GameState) -> None:
    """Remove a item from the players inventory."""
    
    print(f"Inventory: {game['inventory']}")
    
    item = input("Which item would you like to drop? ").strip().lower()
    
    if item in game["inventory"]:
        game["inventory"].remove(item)
        print(f"You dropped your {item}.")
    else:
        print("You do not have that item.")
        
        
# Look around the current room
def look_around(game: GameState, room: Room) -> None:
    """Allow the player to discover and collect items."""
    
    item = room["item"]
    
    if item is None:
        print("There are no items in this room.")
        return
    
    print(f"Your discoverd a {item}!")
    
    choice = input("Take or leave? ").strip().lower()
    
    # Validate the players choice
    while choice not in {"take", "leave"}:
        choice = input("Please choose take or leave: ").strip().lower()
        
    # Add the items to the inventory
    if choice == "take":
        game["inventory"].append(item)
        room["item"] = None
        
        print(f"You picked up the {item}!")
        
    else:
        print(f"You left the {item} behind.")
        
        
# Fight and opponent
def fight (game: GameState, room: Room) -> None:
    """Resolve a battle using equipment and dice roll."""
    
    opponent = room["opponent"]
    
    if opponent is None:
        print("There is nothing to fight.")
        return
    
    inventory = game["inventory"]
    
    
    # Calculate the attack strength
    attack = 1
    
    if "diamond sword" in inventory:
        attack = 5 
    elif "sword" in inventory:
        attack = 3
        
    # Calculate the defense strength
    defense = 2 if "shield" in inventory else 0 
    
    # Roll a six-sided die
    dice_roll = random.randint(1, 6)
    
    # Calculate total battle strength
    battle_power = attack * dice_roll + defense
    
    print(f"You rolled a {dice_roll}!")
    print(f"Your battle power: {battle_power}")
    print(f"Enemy strength: {ENEMY_STRENGTH[opponent]}")
    
    # Check if player wins
    if battle_power >= ENEMY_STRENGTH[opponent]:
        
        print(f"You defeated the {opponent}!")
        
        room["opponent"] = None
        
        # Reward with gold
        reward = 100 if opponent == "dragon" else 25
        game["gold"] += reward
        
        print(f"You earned {reward} gold!")
        
        # Check if the dragon was defeated
        if opponent == "dragon":
            game["result"] = "won"
            print(f"Congratulations, {game['name']}! You won!")
            
    # Check if the dragon defeats the player 
    elif opponent == "dragon":
        
        game["health"] = 0
        inventory.clear()
        game["result"] = "lost"
        
        print("The dragon defeated you!")
        print("You lost all your inventory items!")
        
    # Losing to a goblin costs life
    else:
        
        game["health"] = max(0, game["health"] - 25)
        
        print(f"The goblin hurt you! Health: {game['health']}")
        
        if game["health"] == 0: 
            game["result"] = "lost"
        else:
            game["location"] = "main"
            print("You escape to the main chamber.")
            
# Create the main game loop
def play_game(game: GameState) -> None:
    """Run the main game loop and handle player commands."""
    
    while game["result"] == "playing":
        
        location = game["location"]
        
        print()
        
        # Display the main chamber
        if location == "main":
            
            print("You are standing in the main chamber.")
            print("Rooms: " + ", ".join(game["rooms"]))
            
        # Display the current room
        else:
            
            room = game["rooms"][location]
            
            print(room["description"])
            
            if room["opponent"] is not None:
                print(f"A {room['opponent']} stands before you!")
                
            print("Room options: look, fight, return")
            
        print("Other options: inventory, status, drop, save, quit")
        
        choice = input("What would you like to do? ").strip().lower()
        
        # Display the inventory
        if choice == "inventory":
            print(f"Inventory: {game['inventory']}")
            
        # Display the players stats
        elif choice == "status":
            show_status(game)
            
        # Drop an inventory item
        elif choice == "drop":
            drop_item(game)
        
        # Save the players progress
        elif choice == "save":
            save_game(game)
            
        # Save auto and quit
        elif choice == "quit":
            if save_game(game):
                return
    
        # Enter a selected room
        elif location == "main" and choice in game["rooms"]:
            game["location"] = choice
        
        # Look around the room
        elif location != "main" and choice == "look":    
            look_around(game, game["rooms"][location])
            
        # Fight and opponent
        elif location != "main" and choice == "fight":
            fight(game, game["rooms"][location])
            
        # Return to the main chamber
        elif location != "main" and choice == "return":
            game["location"] = "main"
            
        # Handle invalid input
        else:
            print("Please enter a valid option.")
            
    # Check if the player lost
    if game["result"] == "lost":
        print("Game Over!")
            
    # Save the final result
    save_game(game)
        
# Create the main menu
def main() -> None:
    """Display the start menu and launch the adventure."""
    
    print("Welcome to Dungeons and Dragons!")
        
    while True:
            
        choice = input(
            "New game, load game, or quit? (new/load/quit): "
        ).strip().lower()
            
        # Start a new adventure
        if choice == "new":
                
            if SAVE_FILE.exists():
                print("Saving this new adventure will replace your old save.")
                    
            name = input("What is your name, my guy?").strip()
            game = new_game(name or "Adventurer")
            break
        
        # Load and existing adventure
        elif choice == "load":
                
            saved_game = load_game()
                
            if saved_game is not None:
                    
                if saved_game["result"] == "playing":
                    game = saved_game
                    break
                    
                print("That adventure has ended. Start a new game.")
                    
         # Exit the program
        elif choice == "quit":
            return

        else:
            print("Please enter new, load, or quit.")

    # Start the game
    print(f"Welcome, {game['name']}!")

    play_game(game)

    print("Thank you for playing!")


# Run the program
if __name__ == "__main__":
    main()