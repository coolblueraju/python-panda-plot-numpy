# Chapter 11 example: use super() to call the parent class constructor.
class Employee:
    def __init__(self):
        print("Constructor of Employee")
    a = 1

class Programmer(Employee):
    def __init__(self):
        print("Constructor of Programmer")
    b = 2

class Manager(Programmer):
    def __init__(self):
        super().__init__()  # call the parent constructor first
        print("Constructor of Manager")
    c = 3

# Create a Manager, which triggers constructors in the inheritance chain.
o = Manager()
print(o.a, o.b, o.c)

