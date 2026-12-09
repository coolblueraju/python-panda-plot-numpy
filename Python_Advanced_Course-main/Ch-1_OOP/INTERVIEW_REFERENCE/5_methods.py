"""
INTERVIEW REFERENCE: DUNDER, CLASS, AND STATIC METHODS

KEY IDEA
- __init__ initializes an object and is called automatically.
- __str__ returns the human-readable representation used by str(obj) and print(obj).
- @classmethod receives cls and normally operates on class state.
- @staticmethod receives no self or cls and acts like a namespaced helper.
- my_var is a class attribute shared by objects unless overridden at instance level.

EXPECTED OUTPUT
This is the constructor method
This is the string representation of the object

RUN
python Ch-1_OOP/INTERVIEW_REFERENCE/5_methods.py
"""

# ================================================================
# INLINE EXPLANATION — Dunder, class, and static methods
# ================================================================

class MyClass:

    # Shared class attribute.
    my_var = 100

    def __init__(self):
        print("This is the constructor method")

    def __str__(self):
        # Must return a string.
        return "This is the string representation of the object"

    @classmethod
    def _change_value(cls, new_value):
        cls.my_var = new_value

    @staticmethod
    def dummy():
        print("This is a dummy method")


# Calling MyClass() invokes __init__.
obj4 = MyClass()

# Printing invokes __str__ automatically.
print(obj4)
