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
    """Store the players progress and dundeon state."""
    
    name: str 
    health: int
    gold: int
    inventory: list[str]
    result: str
    rooms: dict[str, Room]
    
    
# Create a new game
def new_game(name: str) -> GameState:
    """Create a new adventure with its initial state>"""
    
    return {
        "name": name,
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
                "item": None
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
                "item": None
                "opponent": "goblin",
            },
            "hallway":{
                "description": "You enter a long and empth hallway.",
                "item": None,
                "opponen": None,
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
    
    except OSError as errot:
        print(f"Could not save the game: {error}")
        return False
    
    
# Load a previously saved game
def load_game() -> GameState | None:
    """Load a previously saved adventure:"""
    
    try:
        with SAVE_FILE.open("r", encoding="utf-8") as file:
            data: object = json.load(file)
            
        if not isinstance(data, dict):
            rasie ValueError("Invalid Save")
            
        game = cast(GameState, data)
        
        if not Gamestate.__required_keys__ <= game.keys():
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
def drop_item(game: GameState) -> None
    """Remove a item from the players inventory."""
    
    print(f"Inventory: {game['inventory']}")
    
    item = input("Which item would you like to drop? ").strip().lower()
    
    if item in game["inventory"]:
        game["inventory"].remove(item)
        print(f"You dropped your {item}.")
    else:
        print("You do not have that item.")
        
        
# Look around the current room
def look_aroun(game: GameState, room: Room) -> None:
    """Allow the player to discover and collect itens."""
    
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
        
        print(f"You picked ip the {item}!")
        
    else:
        print(f"You left the {item} behind.")
        
        
# Fight and opponent
def fight (game: GameState, room: Room) -> None:
    """Resolve a battle using eqipment and dice roll."""
    
    opponent = room["opponent"]
    
    if opponent is None:
        print("There is nothing to fight.")
        return
    
    inventory = game["inventory"]
    
     