# app/schemas/department.py
from pydantic import BaseModel

class DepartmentCreate(BaseModel):
    code: str
    name: str

class DepartmentOut(BaseModel):
    id: int
    code: str
    name: str

    class Config:
        from_attributes = True  