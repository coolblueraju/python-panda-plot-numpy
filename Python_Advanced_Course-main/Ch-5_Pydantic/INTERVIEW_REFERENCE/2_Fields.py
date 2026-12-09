# Field configures validation constraints and model metadata.
from pydantic import BaseModel, Field, EmailStr
from typing import Optional, Literal


class employee_schema(BaseModel):
    # Ellipsis means the field is required.
    name: str = Field(..., min_length=3, max_length=50)
    # gt is greater than and lt is less than; they do not include the boundary.
    age: int = Field(..., gt=18, lt=65)
    # EmailStr validates email syntax and requires email-validator support.
    email: EmailStr = Field(..., description="Employee's email address")
    # Optional allows None or omission because the default is None.
    department: Optional[str] = None
    # Literal restricts gender to one of the listed values.
    gender: Literal["Male", "Female", "Other"] = Field(..., description="Employee's gender")


obj = employee_schema(
    name="John Doe",
    age=30,
    email="john.doe@example.com",
    department="IT",
    gender="Male",
)
print(obj)
