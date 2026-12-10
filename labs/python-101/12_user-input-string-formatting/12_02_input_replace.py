# Write a script that takes a string of words and a symbol from the user.
# Replace all occurrences of the first letter with the symbol. For example:
#
# String input: more python programming please
# Symbol input: §
# Result: §ore python progra§§ing please
#
#
#
text = input("String input: ")
symbol = input("Symbol input: ")

first_letter = text[0]
result = text.replace(first_letter, symbol)

print("Result:", result)