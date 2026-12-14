# This program swaps the values of two variables using a temporary third variable.
# The temporary variable stores one value while the other variable is reassigned, allowing the values of the two variables to be exchanged.
# Language: Python

a = 2
b = 3
temp = a
a = b
b = temp
print("The Value of a after swapping is:", a)
print("The Value of b after swapping is:", b)
