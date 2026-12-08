# Proof that the following file is a .pdf file using a `for` loop.
# - Don't use the string method you've used to solve this before!
# - Don't use the `in` keyword to look for a sub-string!
# - Don't use any string slicing technique either!
#
# You'll see that it'll be tricky to solve this challenge with a loop :)
# Remember to use also other techniques you've learned,
# for example flags and conditional statements.

filename = "operators.pdf"
#
#
#
extension = ""
flag = False

for char in filename:
    if char == ".":
        flag = True
        extension = "."
    elif flag == True:
        extension += char
    
if extension == ".pdf":
    print("This is a PDF file")
else:
    Print("This is not a PDF file")