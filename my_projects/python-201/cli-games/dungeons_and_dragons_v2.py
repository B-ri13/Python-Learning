# Dungeons and Dragons V2

# Save the user input options you allow, e.g., in a set
# that you can check against when your user makes a choice.

# Create an inventory for your player, where they can add
# and remove items.

# Players should be able to collect items they find in rooms
# and add them to their inventory.

# If they lose a fight against the dragon, then they should
# lose their inventory items.

# Add more rooms to your game and allow your player to explore.

# Some rooms can be empty, others can contain items,
# and yet others can contain an opponent.

# Implement some logic that decides whether or not your
# player can beat the opponent depending on what items
# they have in their inventory.

# Use the random module to add a multiplier to your battles,
# similar to a dice roll in a real game.

import random

# Ask the player for their name
name = input("What is your name, adventurer? ")

# Introduce the game
print(f"Welcome, {name}!")
print("You have entered an ancient dungeon.")
print("Six mysterious rooms stand before you")
print("Your adventure begins now!")

# Create the players's inventory
inventory = []

# Create the rooms
rooms = {
    "left": {
        "description": "You enter a dark and seemingly empty room.",
        "item": "sword",
        "opponent": None
},
    "right":{
        "description": "You enter a massive chamber.",
        "item": None,
        "opponent": "dragon"
},
    "armory": {
        "description": "You discover an abandoned armory.",
        "item": "diamond sword",
        "opponent": None
    },
    "storage": {
        "description": "You enter an old storage room.",
        "item": "shield",
        "opponent": None
    },
    "guard": {
        "description": "You enter the dungeons's guard room.",
        "item": None,
        "opponent": "goblin"
    },
    "hallway": {
        "description": "You enter a long and empty hallway.",
        "item": None,
        "opponent" : None 
    }
}

# Save the allowed input options
door_options = set(rooms) | {"inventory", "drop", "quit"}
room_options = {"look", "fight", "return"}
item_options = {"take", "leave"}

# Set the opponents strength
enemy_strength = {
    "goblin": 8,
    "dragon": 17
}

# Keep the game running
game_running = True

while game_running:

    print()
    print("You are standing in the main chamber.")
    print("Rooms: left, right, armory, storage, guard, hallway")
    print("Other options: inventory, drop, quit")
    
    door = input("What would you like to do? ").lower()
    
    # Validate the players choice
    if door not in door_options:
        print("Please enter a valid option")
        continue
    
    # Display the inventory
    if door == "inventory":
        print(f"Inventory: {inventory}")
        continue
        
    # Remove a item form the inventory
    if door == "drop":
        print(f"Inventory: {inventory}")
    
        item = input("Which item do you want to drop? ").lower()
    
        if item in inventory:
            inventory.remove(item)
            print(f"You dropped your {item}.")
        else:
            print("You do not have that item.")
            
        continue
        
    # Quit the game
    if door == "quit":
        break
        
    # Enter the selected room
    room = rooms[door]
    
    print(room["description"])
    
    if room["opponent"] is not None:
        print(f"A {room['opponent']} stands before you!")
        
    # interact with the room
    while game_running:
    
        choice = input("What do you do? (look/fight/return): ").lower()
        
        if choice not in room_options:
            print("Please choose a valid option.")
            continue
            
        #look around the room
        if choice == "look":
            
            if room["item"] is not None:
                
                item = room["item"]
                print(f"You discovered a {item}!")
            
                item_choice = input ("Do you take it or leave it?").lower()
            
                while item_choice not in item_options:
                    item_choice = input("Please choose take or leave: ").lower()
                
                if item_choice == "take":
                    inventory.append(item)
                    room["item"]  = None
                
                    print(f"You picked up the {item}!")
                    print(f"Inventory: {inventory}")
                
                else:
                    print(f"You left the {item} behind.") 
        
            else:
                print("There are no items in this room.")  
            
        # Fight an opponent
        elif choice == "fight":
    
            opponent = room["opponent"] 
        
            if opponent is None:
                print("There is nothing to fight!")
                continue
        
         # Calculate attack strength
            attack = 1 
        
            if "diamond sword" in inventory:
                attack = 5
            elif "sword" in inventory:
                attack = 3 
            
            # Calculate defense strength
            defense = 0
        
            if "shield" in inventory:
                defense = 2
            
            # Roll the dice
            dice_roll = random.randint(1,6) 
        
            # Calculate total battle strength
            battle_power = attack * dice_roll + defense
        
            print(f"You rolled a {dice_roll}!") 
            print(f"Your battle power: {battle_power}") 
            print(f"Enemy strength: {enemy_strength[opponent]}") 
        
            # Check if the player wins the battle  
            if battle_power >= enemy_strength[opponent]:
        
                print(f"You defeated the {opponent}!") 
            
                room["opponent"] = None
            
                if opponent == "dragon":
                    print(f"Congratulations, {name}! You Won!") 
                    game_running = False
                
            # Check if the player loses the battle 
            else:
                print(f"The {opponent} defeated you!")
             
                if opponent == "dragon":
                    inventory.clear()
                
                    print("You lost all your inventory items!")
                    print(f"Inventory: {inventory}")
                    print("Game Over!")
                
                    game_running = False
                
                else:
                    print("You escape to the main chamber.") 
                    break
                
        # Return to the main chamber
        elif choice == "return":
            print("You return to the main chamber.")  
            break
            
print("Thank you for playing my game!")                                     