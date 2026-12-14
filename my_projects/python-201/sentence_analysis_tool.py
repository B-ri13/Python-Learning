# Sentence Analysis Tool 

import string

sentence = input("Enter a sentence: ")

# Create a dictionary to store the counts
result = {
    "Upper case": 0,
    "Lower case": 0,
    "Punctuation": 0,
    "Total chars": 0
}

# Loop through each character in the sentence
for char in sentence:
    
    # Ignore all spaces
    if char.isspace():
        continue 
    
    # Count uppercase letters
    if char.isupper():
        result["Upper case"] += 1 
        
    # Count lowercase letters
    elif char.islower():
        result["Lower case"] += 1 
        
    # Count punctuation characters
    elif char in string.punctuation:
        result["Punctuation"] += 1 
        
    # Count all characters except spaces
    result["Total chars"] += 1 
    
# Print the results
for key, value in result.items():
    print(f"{key}: {value}")
          