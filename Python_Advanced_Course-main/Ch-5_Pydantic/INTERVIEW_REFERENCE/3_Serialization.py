# Serialization converts a validated Pydantic model into portable Python/JSON values.
from pydantic import BaseModel, Field, EmailStr
from typing import Optional, Literal


class employee_schema(BaseModel):
    name: str = Field(..., min_length=3, max_length=50)
    age: int = Field(..., gt=18, lt=65)
    email: EmailStr = Field(..., description="Employee's email address")
    department: Optional[str] = None
    gender: Literal["Male", "Female", "Other"] = Field(..., description="Employee's gender")


obj = employee_schema(
    name="John Doe",
    age=30,
    email="john.doe@example.com",
    department="IT",
    gender="Male",
)

# model_dump returns a Python dictionary.
print(obj.model_dump())

# model_dump_json returns a JSON-formatted string.
print(obj.model_dump_json())
