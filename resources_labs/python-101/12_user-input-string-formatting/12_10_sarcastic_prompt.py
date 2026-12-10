# Create a sarcastic program that asks a user for their honest opinion,
# then prints the same sentence back to them in aLtErNaTiNg CaPs.
#
#
#
opinion = input("What is your honest opinion? ")

result = ""
flag = False

for char in opinion:
    if char.isalpha():
        if flag == False:
            result += char.lower()
            flag = True
        else:
            result += char.upper()
            flag = False
    else:
        result += char

print(result)