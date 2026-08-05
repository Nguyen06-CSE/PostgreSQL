# app/schemas/course.py
from pydantic import BaseModel, ConfigDict
from typing import Optional
from app.schemas.department import DepartmentOut

class CourseBase(BaseModel):
    code: str 
    name: str
    credits: int 
    department_id: int

class CourseCreate(CourseBase):
    pass

class CourseUpdate(BaseModel):
    code: Optional[str] = None
    name: Optional[str] = None
    credits: Optional[int] = None
    department_id: Optional[int] = None   


class CourseOut(CourseBase):    
    id: int

    model_config = {"from_attributes": True}

class CourseWithDepartmentOut(CourseOut):
    department: DepartmentOut
