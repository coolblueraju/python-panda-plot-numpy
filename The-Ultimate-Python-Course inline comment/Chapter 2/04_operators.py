# Chapter 2 example: show arithmetic, assignment, comparison, and logical operators.
# Each section demonstrates a basic operator type in Python.

# Arithmetic Operators: add two numbers.
a = 7
b = 4
c = a + b
print(c)

# Assignment Operators: update a variable with an expression.
a = 4 - 2  # subtract and assign result to a
print(a)
b = 6
# b += 3  # add 3 to b and assign back to b (commented example)
b -= 3  # subtract 3 from b and assign back to b
print(b)

# Comparison Operators: compare values to produce a boolean.
d = 5 == 5
print(d)

# Logical Operators: combine boolean values.
print("True or False is", True or False)
print("True or True is", True or True)
print("False or True is", False or True)
print("False or False is", False or False)
print("True and False is", True and False)
print("True and True is", True and True)
print("False and True is", False and True)
print("False and False is", False and False)
print(not True)  # logical negation