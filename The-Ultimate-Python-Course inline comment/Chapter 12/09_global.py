# Chapter 12 example: show how assigning to a variable inside a function creates a local variable.
a = 89

def fun():
    # global a
    a = 3
    print(a)

fun()
print(a)  # prints the global variable, not the local one from fun()