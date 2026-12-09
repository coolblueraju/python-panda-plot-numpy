# Chapter 2 — Inheritance Interview Reference

Interview copy; original inheritance files remain unchanged.

## Files
- `1_single_level.py`: single inheritance
- `2.1_multiple.py`: multiple parent inheritance
- `2.2_multiple.py`: practical multiple-inheritance example
- `3_multi_level.py`: employee → manager → company chain

## Quick concepts
- Inheritance enables an object to reuse behavior and attributes from a parent class.
- `employee(company)` means `employee` is a child of `company`.
- Python finds a method in the child first, then follows parent/MRO paths.
- Multiple inheritance uses an MRO; inspect it with `ClassName.mro()`.
- Prefer `super()` in real designs when constructors or parent behavior need composition.

## Run
```powershell
python Ch-2_Inheritance/INTERVIEW_REFERENCE/1_single_level.py
python Ch-2_Inheritance/INTERVIEW_REFERENCE/2.1_multiple.py
python Ch-2_Inheritance/INTERVIEW_REFERENCE/2.2_multiple.py
python Ch-2_Inheritance/INTERVIEW_REFERENCE/3_multi_level.py
```
