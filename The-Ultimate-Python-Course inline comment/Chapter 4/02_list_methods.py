# Chapter 4 example: demonstrate list methods such as append and pop.
friends = ["Apple", "Orange", 5, 345.06, False, "Aakash", "Rohan"]
print(friends)
friends.append("Harry")  # add an item to the end of the list
print(friends)

l1 = [1, 34, 62, 2, 6, 11]
# l1.sort()  # sort the list in ascending order
# l1.reverse()  # reverse the order of items in the list
# l1.insert(2, 333333)  # insert 333333 at index 2
value = l1.pop(3)  # remove and return the item at index 3
print(value)
print(l1)