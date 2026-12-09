# Chapter 10 example: use self and static methods in a class.
class Employee:
    language = "Python"  # class attribute
    salary = 1200000

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good morning")

harry = Employee()
harry.greet()  # call a static method without using instance data
harry.getInfo()  # call an instance method that uses self
# Employee.getInfo(harry)  # alternative explicit call using the instance

 