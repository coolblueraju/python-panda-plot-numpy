# Chapter 8 example: pass arguments to a function and return a value.
def goodDay(name, ending):
    print("Good Day, " + name)
    print(ending)
    return "ok"

a = goodDay("Harry", "Thank you")
print(a)  # prints the return value from goodDay