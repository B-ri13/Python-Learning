# Practice with Kwargs

# Refactor greet_many() to use **kwargs instead.

# Create a function that accepts multiple keyword arguments
def greet_many(**kwargs):
    
    greetings = ""
    
    # Loop through the names and greetings
    for name, greeting in kwargs.items():
        
        # Create a gretting for each person
        sentence = f"{greeting},{name}! How are you?"
        
        # Add the sentence to the greeting
        greetings += sentence + "\n"

    # Return all the greetings
    return greetings

# Call the funciton
print(greet_many(
    Brian="Yo Yo", 
    Mike="Ahoy",
    Jessica="Hello",
    Dora="Hello There"
)) 
     