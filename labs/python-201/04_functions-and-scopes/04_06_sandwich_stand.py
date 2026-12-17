# Write a function called `make_sandwich()` that sticks to the following:
# - takes a type of bread as its first, required argument
# - takes an arbitrary amount of toppings
# - returns a string representing a sandwich with the bread on top
#   and bottom, and the toppings in between.
#
#
#

# Define the sandwich function
def make_sandwich(bread, *toppings):
    
    # Create the top of the sandwich
    sandwich = bread + "\n"
    
    # Add each topping
    for topping in toppings:
        sandwich += topping + "\n"
        
    # Add the bottom of the sandwich
    sandwich += bread
    
    # Return the completed sandwich
    return sandwich

# Call the function
sandwich = make_sandwich(
    "Italian herbs & cheese Bread",
    "Ham",
    "American Cheese",
    "Bacon",
    "Lettuce",
    "Tomarto"
)

# Display the sandwich
print(sandwich)