# Chapter 2 example: convert a string to a float and inspect its type.
a = "31.2"  # string containing a numeric value
b = float(a)  # convert the string to a floating-point number
t = type(b)  # determine the type of b

print(t)  # should print <class 'float'>