# Chapter 10 example: define a simple class with class and instance attributes.
# The class attribute is shared and instance attributes are specific to each object.
class Employee:
    language = "Py"  # class attribute shared by all instances
    salary = 1200000

harry = Employee()
harry.name = "Harry"  # instance attribute unique to the object
print(harry.name, harry.language, harry.salary)

rohan = Employee()
rohan.name = "Rohan Roro Robinson"
print(rohan.name, rohan.salary, rohan.language)

# name is an instance attribute; salary and language are class attributes.
