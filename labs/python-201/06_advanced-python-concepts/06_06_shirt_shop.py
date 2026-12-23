# Using a list comprehension, create a *cartesian product* (google this!)
# of the given lists. Then open up your online shop ;)

colors = ["neon orange", "spring green"]
sizes = ["S", "M", "L"]


# Generate every combination of color and size
shirts = [(color, size) for color in colors for size in sizes]

# Display the available shirt combo
print(shirts)