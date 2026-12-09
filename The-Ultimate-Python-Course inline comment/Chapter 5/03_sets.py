# Chapter 5 example: create a set and show that duplicates are removed.
e = set()  # empty set, not to be confused with {} which makes a dict
s = {1, 5, 32, 54, 5, 5, 5}  # duplicate values are ignored in a set

print(s)  # prints unique values only