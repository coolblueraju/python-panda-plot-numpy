# Pydantic BaseModel provides automatic validation and typed model attributes.
from pydantic import BaseModel


class employee_schema(BaseModel):
    # A normal Pydantic field performs validation and may coerce compatible types.
    name: str
    id: int
    department: str


# Create a model directly from keyword arguments.
obj = employee_schema(name="John Doe", id=123, department="HR")
print(obj)

# ** unpacks a dictionary into the same keyword arguments.
obj2 = employee_schema(**{"name": "John Doe", "id": 123, "department": "HR"})
print(obj2)

# Pydantic can coerce the string "101" into an integer for a normal int field.
obj3 = employee_schema(**{"name": "John Doe", "id": "101", "department": "HR"})
print(obj3)


from pydantic import StrictInt


class strict_employee_schema(BaseModel):
    name: str
    # StrictInt rejects strings instead of converting them to integers.
    id: StrictInt
    department: str


obj4 = strict_employee_schema(**{"name": "John Doe", "id": 101, "department": "HR"})
print(obj4)
