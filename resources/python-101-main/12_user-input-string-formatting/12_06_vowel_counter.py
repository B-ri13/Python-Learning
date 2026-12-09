# Write a script that takes a string input from a user
# and prints a total count of how often each individual vowel appeared.
#
#
#
text = input("Enter a string: ").lower()
vowels = "aeiou" 

for vowel in vowels:
    count = text.count(vowel)
    print(f"{vowel}: {count}")
