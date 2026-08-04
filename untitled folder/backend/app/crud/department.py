# app/crud/department.py
from sqlalchemy import Sequence, select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import Department
from app.schemas.department import DepartmentUpdate

# use Sequence(abstract) instead of class Department
async def get_departments(db: AsyncSession) -> Sequence[Department]:
    result = await db.execute(select(Department))
    return result.scalars().all()

async def get_departments_by_id(db: AsyncSession, dept_id: int) -> Department | None:
    result = await db.execute(select(Department).where(Department.id == dept_id))
    return result.scalars().first()

async def create_department(db: AsyncSession, code: str, name: str) -> Department:
    dept = Department(code=code, name=name)
    db.add(dept)
    await db.commit()
    await db.refresh(dept)
    return dept

async def update_department(db: AsyncSession, db_dept: Department, dept_update: DepartmentUpdate) -> Department:

    update_data = dept_update.model_dump(exclude_unset=True)

    for field, value in update_data.items(): 
        setattr(db_dept, field, value)

    db.add(db_dept)
    await db.commit()
    await db.refresh(db_dept)

    return db_dept

async def delete_department(db: AsyncSession, db_dept: Department) -> None:
    await db.delete(db_dept)
    await db.commit()
    