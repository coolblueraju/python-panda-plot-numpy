# Chapter 1 — OOP Interview Reference

These annotated copies are for learning and interview review. The original files in `Ch-1_OOP/` remain unchanged.

| File | Main topics |
|---|---|
| `1_basics.py` | Class, object, class attributes, instance methods, `self` |
| `2_constructors.py` | `__init__`, constructor arguments, instance attributes |
| `3_encapsulation.py` | Public, protected, private conventions, name mangling |
| `4_DataExt_Class.py` | OOP with pandas, DataFrames, file loading |
| `5_methods.py` | `__init__`, `__str__`, class methods, static methods |

## Run every example

```powershell
python Ch-1_OOP/INTERVIEW_REFERENCE/1_basics.py
python Ch-1_OOP/INTERVIEW_REFERENCE/2_constructors.py
python Ch-1_OOP/INTERVIEW_REFERENCE/3_encapsulation.py
python Ch-1_OOP/INTERVIEW_REFERENCE/4_DataExt_Class.py
python Ch-1_OOP/INTERVIEW_REFERENCE/5_methods.py
```

Run these commands from the project root.

## Quick interview answers

- **Class vs object:** a class is a blueprint; an object is one runtime instance.
- **`self`:** refers to the object on which an instance method was called.
- **Class vs instance attribute:** class attributes are shared; instance attributes use `self` and belong to one object.
- **Constructor:** `__init__` initializes an object after it is allocated.
- **Private vs protected:** in Python, single and double underscores are conventions/name-mangling, not strict access control.
- **`@classmethod`:** receives the class as `cls`; useful for class state or alternate constructors.
- **`@staticmethod`:** receives neither `self` nor `cls`; useful for a helper connected to the class namespace.
- **`__str__`:** must return a string and defines the printable representation of an object.
