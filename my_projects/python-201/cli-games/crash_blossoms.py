# Crash Blossoms CLI

# Expand the example title case function to a CLI program 
# that creates the crash blossoms.

import random

# Create the title case function
def title_case(text: str) -> str:
    """Convert text into headline-style title case.

    Args:
        text (str): The text to format.

    Returns:
        str: The formatted headline.
    """
    #Words that should remain lowercase unless first or last
    exceptions = { 
        "a", "an", "the", "and", "but", "or",
        "in", "on", "at", "to", "of", "for",
        "with", "by", "from"
    }

    # Separate the text into words
    words = text.lower().split()

    # Create a list for the formatted words
    formatted_words = [] 

    # Loop through the words
    for index, word in enumerate(words):
        
        # Keep exception words lowercase unless first or last
        if word in exceptions and index != 0 and index != len(words) - 1:
            formatted_words.append(word)
        else:
            formatted_words.append(word.capitalize()) 
            
    # Combine the formatted words
    return " ".join(formatted_words)

# Create a function to generate random headlines
def generate_headline()-> str:
    subjects= ["Reporter", "Detective", "Police Officer", "Teacher"]
    actions = ["Spots", "Follows", "Questions", "Watches"]
    objects = ["Tourists", "Students", "Hikers", "Workers"]
    items = ["Binoculars", "Cameras", "Flashlights", "Glasses"]
    
    # Randomly select words from each list 
    subject = random.choice(subjects)
    action = random.choice(actions)
    object_ = random.choice(objects)
    item = random.choice(items)
    
    # Combine the words into a headline
    headline = f"{subject} {action} {object_} with {item}"
    
    # Return the formatted headline
    return title_case(headline)

# Introduce the program
print("Welcome to the Crash Blossoms Generator!")
print("Generate funny and confusing newspaper headlines.")

# Keep the program running 
while True:
    choice = input("Press Enter to generate a headline or type quit: ").strip().lower()
    
    if choice == "quit":
        print("Thanks for using the Crash Blossoms Generator!")
        break
    
    elif choice == "":
        print(generate_headline())
        
    else:
        print("Please press Enter or type quit.")