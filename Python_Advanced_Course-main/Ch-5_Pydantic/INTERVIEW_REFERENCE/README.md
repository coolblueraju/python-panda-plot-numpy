# Chapter 5 — Pydantic Interview Reference

## Annotated Python copies
- `1_basics.py` — BaseModel, dictionary construction, coercion, and strict types
- `2_Fields.py` — required fields, constraints, email, optional, and Literal
- `3_Serialization.py` — `model_dump()` and `model_dump_json()`

Each Python copy contains inline comments for interview review.

## Basics
- `BaseModel` validates and stores typed fields.
- Pydantic commonly coerces compatible values, such as `"101"` to `101`.
- `StrictInt` rejects a string instead of coercing it.
- Models may be created from keyword arguments or a dictionary using `**data`.

## Fields
- `Field(...)` makes a field required.
- `min_length`/`max_length` constrain strings.
- `gt`/`lt` constrain numbers.
- `EmailStr` validates an email and may require `email-validator`.
- `Optional[str] = None` allows missing or null values.
- `Literal[...]` restricts allowed values.

## Serialization
- `model_dump()` returns a Python dictionary.
- `model_dump_json()` returns a JSON string.

## Interview examples
```python
class employee_schema(BaseModel):
    name: str = Field(..., min_length=3, max_length=50)
    id: int
```
