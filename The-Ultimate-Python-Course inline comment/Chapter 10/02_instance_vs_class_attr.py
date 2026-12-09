# Chapter 10 example: show instance attribute overriding a class attribute.
class Employee:
    language = "Python"  # class attribute
    salary = 1200000

harry = Employee()
harry.language = "JavaScript"  # instance attribute shadows the class attribute
print(harry.language, harry.salary)

 