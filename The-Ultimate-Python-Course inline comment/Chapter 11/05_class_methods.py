# Chapter 11 example: define and call a class method using @classmethod.
class Employee:
    a = 1

    @classmethod
    def show(cls):
        print(f"The class attribute of a is {cls.a}")

e = Employee()
e.a = 45  # instance attribute shadows the class attribute for this object

e.show()  # class method prints the class-level attribute
