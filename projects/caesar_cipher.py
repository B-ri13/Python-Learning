lowercase_letters = "abcdefghijklmnopqrstuvwxyz"
secret = "I hear the gooseberries are doing well this year, and so are the mangoes."
cipher = 7

encrypted = ""

for char in secret.lower():
    if char in lowercase_letters:
        index = lowercase_letters.index(char)
        new_index = (index +cipher) % 26
        encrypted += lowercase_letters[new_index] 
    else:
        encrypted += char
        
print(encrypted)
