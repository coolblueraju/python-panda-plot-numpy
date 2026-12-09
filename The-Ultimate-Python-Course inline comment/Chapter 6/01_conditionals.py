# Chapter 6 example: demonstrate an if/else conditional on user input.
# It checks whether the entered age is at least 18.
a = int(input("Enter your age: "))

# If the user is 18 or older, show a positive message.
if (a >= 18):
    print("You are above the age of consent")
    print("Good for you")

# Otherwise the user is below the threshold.
else:
    print("You are below the age of consent")

print("End of Program")

