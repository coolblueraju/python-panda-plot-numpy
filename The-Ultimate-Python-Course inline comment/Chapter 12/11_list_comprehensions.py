# Chapter 12 example: create a new list using a list comprehension.
myList = [1, 2, 9, 5, 3, 5]

# The loop below builds the same list using a comprehension.
squaredList = [i * i for i in myList]
print(squaredList)  # prints squared values from the original list