# Chapter 13 example: demonstrate map, filter, and reduce on a list.
from functools import reduce

l = [1, 2, 3, 4, 5]

# Map Example: square each item
square = lambda x: x * x
sqList = map(square, l)
print(list(sqList))

# Filter Example: keep only even numbers
def even(n):
    if (n % 2 == 0):
        return True
    return False

onlyEven = filter(even, l)
print(list(onlyEven))

# Reduce Example: sum and multiply the list values
def sum(a, b):
    return a + b

mul = lambda x, y: x * y
print(reduce(sum, l))
print(reduce(mul, l))