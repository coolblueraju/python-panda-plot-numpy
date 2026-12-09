# Chapter 8 example: define and call a function multiple times.
# This function computes the average of three integer inputs.

# Function Definition
def avg():
    a = int(input("Enter your number: "))
    b = int(input("Enter your number: "))
    c = int(input("Enter your number: "))
    average = (a + b + c) / 3
    print(average)

# Call the function several times to demonstrate reuse.
avg()
print("Thank you!")
avg()
print("Thank you!")
avg()
print("Thank you!")
avg()
avg()