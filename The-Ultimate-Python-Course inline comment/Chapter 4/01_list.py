# Chapter 4 example: create and update a list, then slice part of it.
friends = ["Apple", "Orange", 5, 345.06, False, "Aakash", "Rohan"]

print(friends[0])  # access the first item in the list
friends[0] = "Grapes"  # lists are mutable, so elements can change

print(friends[0])
print(friends[1:4])  # slice elements from index 1 through 3