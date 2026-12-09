# Chapter 6 example: show multiple independent if statements.
# The first block checks parity, the second uses conditional branches.
a = int(input("Enter your age: "))

# Check whether the number is even.
if (a % 2 == 0):
    print("a is even")

# Check age categories separately.
if (a >= 18):
    print("You are above the age of consent")
    print("Good for you")
elif (a < 0):
    print("You are entering an invalid negative age")
else:
    print("You are below the age of consent")

print("End of Program")

