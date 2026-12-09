"""
INTERVIEW REFERENCE: CONSTRUCTORS AND INSTANCE ATTRIBUTES

KEY IDEA
- __init__ is the constructor; Python calls it when an object is created.
- dyn1, dyn2, and dyn3 are constructor parameters.
- self.dyn1, self.dyn2, and self.dyn3 are instance attributes.
- Instance attributes belong to one object and can differ between objects.

EXPECTED OUTPUT
Hello Globe, def
Hello Globe, def

RUN
python Ch-1_OOP/INTERVIEW_REFERENCE/2_constructors.py
"""

# ================================================================
# INLINE EXPLANATION — Constructor and instance attributes
# ================================================================

class MyClass:

    # Class variables
    var1 = "Ansh"
    var2 = "Lamba"

    def __init__(self, dyn1, dyn2, dyn3):
        # Store constructor values on this specific object.
        self.dyn1 = dyn1
        self.dyn2 = dyn2
        self.dyn3 = dyn3

    def func1(self):
        print(f"Hello World, {self.dyn1}")

    def func2(self):
        print(f"Hello Globe, {self.dyn2}")

    def func3(self):
        print(f"Hello Globe, {self.dyn3}")


# Python creates obj, then calls MyClass.__init__(obj, "abc", "def", "xyz").
obj = MyClass("abc", "def", "xyz")
obj.func2()

# Explicitly calling the method also passes obj as self.
MyClass.func2(obj)
