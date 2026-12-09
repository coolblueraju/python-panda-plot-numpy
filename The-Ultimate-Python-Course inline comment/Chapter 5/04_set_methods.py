# Chapter 5 example: add and remove elements from a set.
s = {1, 5, 32, 54, 5, 5, 5, "Harry"}

print(s, type(s))  # show the set and its type
s.add(566)  # add a new element to the set
print(s, type(s))
s.remove(1)  # remove the element 1 from the set
print(s, type(s))