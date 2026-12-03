# Demonstrate how to:
# -------------------
# 1) Convert an int to a float
number = 13
print(float(number))

# 2) Convert a float to an int
number = 13.4
print(int(number))

# 3) Perform division using a float and an int.
x = 13
y = 3.14
print(x / y)

# 4) Use two variables to perform a multiplication.
a = 4
b = 5
print(a * b)

#
# What information is lost during which conversions?

# Converting a float to an int loses thee fractional part of the number.
# Converting a int to a float does not lose information, but very large integers may lose precision.
