# Use the built-in `sys` module to explicitly quit your script.
# Include this functionality into a loop where you're asking the user
# for input in an infinite `while` loop.
# If the user enters the word "quit", you can exit the program
# using a functionality provided by this module.
#
#
#
import sys 

while True: 
    user_input = input("Enter something or type 'quit' to exit: ")
    
    if user_input == "quit":
        print("Goodbye!")
        sys.exit()
    else:
        print(f"You entered: {user_input}")
        