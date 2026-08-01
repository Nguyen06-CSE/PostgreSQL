# app/crud/department.py
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import Department

async def get_departments(db: AsyncSession):
    result = await db.execute(select(Department))
    return result.scalars().all()

async def create_department(db: AsyncSession, code: str, name: str):
    dept = Department(code=code, name=name)
    db.add(dept)
    await db.commit()
    await db.refresh(dept)
    return dept