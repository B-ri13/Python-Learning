# Crash Blossoms CLI

# Expand the example title case fucniton to a CLI program 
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
    #Words that should remain loweecase unless first or last
    exceptions = { 
        "a,", "an", "the", "and", "but", "or",
        "in", "on", "at", "to", "of", "for",
        "with", "by", "from"
    }

    # Seperate the text into words
    words = text.lower().split()

    # Create a list for the formatted words
    formatted_words = [] 

    # Loop through the words
    for index, word in enumerate(words):
        