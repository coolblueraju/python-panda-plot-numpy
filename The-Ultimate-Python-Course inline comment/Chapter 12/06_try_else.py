# Chapter 12 example: show the else block on a try statement.
try:
    a = int(input("Hey, Enter a number: "))
    print(a)
except Exception as e:
    print(e)
else:
    print("I am inside else")

