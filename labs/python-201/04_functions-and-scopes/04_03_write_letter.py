# Define a function called `write_letter()` that takes as input a `name`
# and a `text` argument. In the body of the function, create a greeting
# message with the `name` input, as well as a goodbye message that uses
# the `name` again. Combine that with the input `text` to return a
# complete `letter`.
 #
 #
 #
 
# Define the function
def write_letter(name, text):
    
    # Create the greeting message
    greeting = f"Dear {name},"
    
    # Create the goodbye message
    goodbye = f"Until next time, {name}!"
    
    # Combine everything into a complete letter 
    letter = f"{greeting}\n\n{text}\n\n{goodbye}"
    
    # Return the completed letter 
    return letter 

# Ask the user for their name and message 
name = input("Who are you writing to? ")
text = input("What would you like to say? ")

# Call the function
letter = write_letter(name, text)

# Display the completed letter 
print("\nYour completed letter:")
print("--------------------")
print(letter)
