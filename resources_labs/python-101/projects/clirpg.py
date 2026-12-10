# Build a CLI RPG game following the instructions from the course.

# Ask the player for their name.

# Display a message that greets them and introduces them to the game world.

# Present them with a choice between two doors.

# If they choose the left door, they'll see an empty room.

# If they choose the right door, then they encounter a dragon.
 
# In both cases, they have the option to return to the previous room or interact further.

# When in the seemingly empty room, they can choose to look around. If they do so, they will find a sword. They can choose to take it or leave it.

# When encountering the dragon, they have the choice to fight it.

# If they have the sword from the other room, then they will be able to defeat it and win the game.

# If they don't have the sword, then they will be eaten by the dragon and lose the game.
#
#
#
#


# Dungeons and Dragons

# Ask the player for their name
name = input("What is your name, good person?")

# Display a message that greets them and introduces them to the game world
print("Welcome, " + name + "!")
print ("You have entered and ancient cave.")
print("You stand before two mysterious doors.")
print("Your adventure begins now!")

# Present them with a choice between two doors
has_sword = False
game_running = True

while game_running:
   
   print(" There is a door to your left and a door to your right")
   door = input("Which door do you choose? (left/right): ").lower()
   
   # Left room
   if door == "left":
       print("You enter a dark and seemingly empty room")
       
       while True:        
           choice = input("Do you want to look around or return? (look/return): ").lower()
           
           if choice == "look":
                if has_sword == False: 
                   print("You discovered a sword hidden in the shadows!")
                   
                   while True:
                       sword_choice = input("Do you take the sword or leave it? (take/leave): ").lower()
                       
                       if sword_choice == "take":
                           has_sword = True  
                           print("You picked up the sword!")
                           break
                       elif sword_choice == "leave":
                           print("You left the sword behind")
                           break
                       else:
                           print("Please choose take or leave.")
                else:
                    print("There is nothing else in this room.")
                    
           elif choice == "return":
                print("You return to the previous room.")
                break
            
           else:
                print("Please choose look or return")
                
    # Right room
   elif door == "right":
        print("You entered a massive chamber")
        print("A scary dragon awakens before you!")
        print("The dragon roars and prepares to attack")
    
        while True:  
            choice = input("Do you fight the dragon or return? (fight/return): ").lower()
        
            if choice == "fight":
                if has_sword == True:  
                    print("Yor draw your sword and charge at the dragon!")
                    print("After a intense battle you defeat the dragon!")
                    print("Congratulations, " + name + "! You won!")
                else:
                    print("You attempt to fight the dragon with your fists.")
                    print("The dragon eats you!")
                    print("Game Over!")
                
                game_running = False                      
                break
        
            elif choice == "return":
                print("You escape and go back to the previous room")
                break
        
            else:
                print("Please choose fight or return")
   else:
        print("Please choose left or right.")
print("Thank you for playing my game")