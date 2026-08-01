# app/api/v1/departments.py
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.schemas.department import DepartmentCreate, DepartmentOut
from app.crud import department as crud_department

router = APIRouter(prefix="/departments", tags=["Departments"])

@router.get("/", response_model=list[DepartmentOut])
async def list_departments(db: AsyncSession = Depends(get_db)):
    return await crud_department.get_departments(db)

@router.post("/", response_model=DepartmentOut)
async def create_department(data: DepartmentCreate, db: AsyncSession = Depends(get_db)):
    return await crud_department.create_department(db, data.code, data.name)