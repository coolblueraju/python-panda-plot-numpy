"""
INTERVIEW REFERENCE: CLASSES AND OBJECTS

KEY IDEA
- A class is a blueprint; an object is an instance created from that blueprint.
- var1 and var2 are class attributes shared by the class and its objects.
- func1 and func2 are instance methods. Python passes the calling object as self.
- obj.func1() is internally equivalent to MyClass.func1(obj).

EXPECTED OUTPUT
Hello World
Hello Globe

RUN
python Ch-1_OOP/INTERVIEW_REFERENCE/1_basics.py
"""

# ================================================================
# INLINE EXPLANATION — Class, object, class attributes, and self
# ================================================================
# MyClass is the blueprint; obj and obj2 are separate object instances.
# Calling obj.func1() passes obj automatically as the self parameter.

class MyClass:

    # Class variables: shared by all instances unless overridden per instance.
    var1 = "Ansh"
    var2 = "Lamba"

    def func1(self):
        print("Hello World")

    def func2(self):
        print("Hello Globe")


# Create two independent objects from MyClass.
obj = MyClass()
obj2 = MyClass()

# Call one instance method on each object.
obj.func1()
obj2.func2()
