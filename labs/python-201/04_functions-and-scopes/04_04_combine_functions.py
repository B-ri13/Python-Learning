# Combine the `greet()` function that you developed in the course materials
# with the `write_letter()` function from the previous exercise.
# Write both functions in this script and call `greet()` within `write_letter()`
# to let `greet()` take care of creating the greeting string.
#
#
#

# Define the greetin function
def greet(greeting, name):
    return f"{greeting}, {name}! How are you?"


# Define the letter function
def write_letter(name, text):
    
    # Call the greeting function
    greeting = greet("Hello", name)
    
    # Create the goodbye message
    goodbye = f"Until next time, {name}!"
    
    # Combine everything into a complete letter
    letter = f"{greeting}\n\n{text}\n\n{goodbye}"
    
    # Return the completed letter
    return letter

# Ask the user for a name and message
name = input("Who are you writing to? ")
text = input("What would u like to say? ")

# Call the letter function
letter = write_letter(name, text)

# Display the completed letter 
print("\nYour completer letter:")
print("------------------")
print(letter)