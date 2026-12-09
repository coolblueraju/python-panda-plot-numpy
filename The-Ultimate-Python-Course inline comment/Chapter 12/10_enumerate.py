# Chapter 12 example: simplify indexed loop access using enumerate().
l = [3, 513, 53, 535]

# Traditional loop with manual index tracking is commented out.
# This can be simplified using enumerate.
for index, item in enumerate(l):
    print(f"The item number at index {index} is {item}")
