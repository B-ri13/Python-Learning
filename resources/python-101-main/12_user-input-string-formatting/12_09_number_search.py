# Ask your user for a number between 0 and 1,000,000,000.
# Use a `while` loop to find the number. When the number is found,
# exit the loop and print the number to the console.
#
#
#
number = int(input("Enter a number between 0 and 1,000,000,000: "))
counter = 0

if number >= 0 and number <= 1000000000:
    while counter != number:
        counter += 1

    print(f"Number found: {counter}")
else:
    print("Invalid number.")