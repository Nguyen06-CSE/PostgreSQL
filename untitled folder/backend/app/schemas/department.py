# app/schemas/department.py
from pydantic import BaseModel, ConfigDict
from typing import Optional

class DepartmentBase(BaseModel):
    code: str
    name: str

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentUpdate(DepartmentBase):
    code: Optional[str] = None
    name: Optional[str] = None

class DepartmentOut(DepartmentBase):    
    id: int

    model_config = ConfigDict(from_attributes=True)