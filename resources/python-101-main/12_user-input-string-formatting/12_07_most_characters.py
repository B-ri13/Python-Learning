# Write a script that takes three strings from the user
# and prints the longest string together with its length.
#
# Example Input:
#     hello
#     world
#     greetings
#
# Example Output:
#     9, greetings
#
#
#
string_1 = input("Enter first string")
string_2 = input("Enter second string")
string_3 = input("Enter third string")

if len(string_1) >= len(string_2) and len(string_1) >= len(string_3):
    longest = string_1
elif len(string_2) >= len(string_3):
    longest = string_2
else:
    longest = string_3
    
print(f"{len(longest)}, {longest}")