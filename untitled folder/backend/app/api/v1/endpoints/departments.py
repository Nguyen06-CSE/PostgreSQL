# app/api/v1/departments.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.schemas.department import DepartmentCreate, DepartmentUpdate, DepartmentOut
from app.crud import department as crud_department

router = APIRouter(prefix="/departments", tags=["Departments"])

@router.get("/", response_model=list[DepartmentOut])
async def list_departments(db: AsyncSession = Depends(get_db)):
    return await crud_department.get_departments(db)

@router.get("/{dept_id}", response_model=list[DepartmentOut])
async def list_departments_by_id(dept_id: int, db: AsyncSession = Depends(get_db)):
    dept = await crud_department.get_departments_by_id(db, dept_id)

    if not dept:
        raise HTTPException(status_code=404, detail=f"department {dept_id} not found")
    return [dept]

@router.patch("/{dept_id}", response_model=list[DepartmentOut])
async def update_department(dept_id: int, dept_in: DepartmentUpdate, db: AsyncSession = Depends(get_db)):
    db_dept = await crud_department.get_departments_by_id(db, dept_id)

    if not db_dept:
            raise HTTPException(status_code=404, detail=f"department {dept_id} not found")

    update_dept = await crud_department.update_department(db = db, db_dept= db_dept, dept_update=dept_in)
    return [update_dept]


@router.post("/", response_model=DepartmentOut)
async def create_department(data: DepartmentCreate, db: AsyncSession = Depends(get_db)):
    return await crud_department.create_department(db, data.code, data.name)

@router.delete("/{dept_id}", status_code=204)
async def delete_department(dept_id: int, db: AsyncSession = Depends(get_db)):
    db_dept = await crud_department.get_departments_by_id(db, dept_id)
    
    if not db_dept:
            raise HTTPException(status_code=404, detail=f"department {dept_id} not found")
    
    await crud_department.delete_department(db=db, db_dept=db_dept)

    return None
    