# Convert some sequences you got to know into other sequences:
# - Convert the string shown below into a tuple.
# - Convert the tuple into a list.
# - Change the `c` character in your list into a `k`
# - Convert the list back into a tuple.

string = "codingnomads"
#
#
#

# Convert the string into a tuple
tuple_ = tuple(string)
print(tuple_)

# Convert the tuple into a list
list_ = list(tuple_)
print(list_)

# Change the c character into a k
list_[0] = "k"
print(list_)

# Convert the list back into a tuple
tuple_ = tuple(list_)
print(tuple_)