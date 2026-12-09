"""
INTERVIEW REFERENCE: ENCAPSULATION AND ATTRIBUTE VISIBILITY

KEY IDEA
Python visibility is mainly convention-based:
- dyn1: public attribute; normal external access is expected.
- _dyn3: protected attribute; single underscore is a developer convention.
- __dyn2: private convention; Python name-mangles it to _MyClass__dyn2.

Name mangling is not strong security. For controlled access, use properties,
getters, setters, or validation inside methods.

EXPECTED OUTPUT
pqr
Hello World, pqr
stu
Hello Globe, def
xyz

RUN
python Ch-1_OOP/INTERVIEW_REFERENCE/3_encapsulation.py
"""

# ================================================================
# INLINE EXPLANATION — Public, protected, and private conventions
# ================================================================

class MyClass:

    var1 = "Ansh"
    var2 = "Lamba"

    def __init__(self, dyn1, dyn2, dyn3):
        self.dyn1 = dyn1       # Public attribute
        self.__dyn2 = dyn2     # Private convention; name-mangled
        self._dyn3 = dyn3      # Protected convention

    def func1(self):
        print(f"Hello World, {self.dyn1}")

    def func2(self):
        print(f"Hello Globe, {self.__dyn2}")

    def func3(self):
        print(f"Hello Globe, {self._dyn3}")


obj = MyClass("abc", "def", "xyz")

# Change a public attribute.
obj.dyn1 = "pqr"
print(obj.dyn1)
obj.func1()

# dyn2 is a NEW public attribute; it does not replace _MyClass__dyn2.
obj.dyn2 = "stu"
print(obj.dyn2)
obj.func2()

# Protected access is possible, but it is a convention rather than enforcement.
print(obj._dyn3)
