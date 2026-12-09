# Chapter 4 example: use tuple methods count, index, and len.
a = (1, 45, 342, 3424, False, 45, "Rohan", "Shivam")
print(a)

no = a.count(45)  # count how many times 45 appears in the tuple
print(no)

i = a.index(3424)  # find the index of the value 3424
print(i)

print(len(a))  # tuple length