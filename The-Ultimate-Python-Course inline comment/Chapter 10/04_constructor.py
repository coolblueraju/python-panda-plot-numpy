# Chapter 10 example: use __init__ to initialize instance state during object creation.
class Employee:
    language = "Python"  # class attribute
    salary = 1200000

    def __init__(self, name, salary, language):  # constructor automatically called on creation
        self.name = name
        self.salary = salary
        self.language = language
        print("I am creating an object")

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good morning")

harry = Employee("Harry", 1300000, "JavaScript")
print(harry.name, harry.salary, harry.language)

# The following line would fail because Employee.__init__ requires three arguments:
# rohan = Employee()
