# app/crud/department.py
from sqlalchemy import Sequence, select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import Course
from app.schemas.course import CourseUpdate


async def get_course(db: AsyncSession) -> Sequence[Course]:
    result = await db.execute(select(Course))
    return result.scalars().all()

async def get_course_by_id(db: AsyncSession, cour_id: int) -> Course | None:
    result = await db.execute(select(Course).where(Course.id == cour_id))
    return result.scalars().first()

async def get_courses_by_department(db: AsyncSession, department_id: int) -> Sequence[Course]:
    result = await db.execute(select(Course).where(Course.department_id == department_id))
    return result.scalars().all()


async def create_course(db: AsyncSession, code: str, name: str, credits: int, department_id: int) -> Course:
    cour = Course(code=code, name=name, credits=credits, department_id=department_id)
    db.add(cour)
    await db.commit()
    await db.refresh(cour)
    return cour

async def update_course(db: AsyncSession, db_cour: Course, cour_update: CourseUpdate) -> Course:

    update_data = cour_update.model_dump(exclude_unset=True)

    for field, value in update_data.items(): 
        setattr(db_cour, field, value)

    db.add(db_cour)
    await db.commit()
    await db.refresh(db_cour)

    return db_cour

async def delete_course(db: AsyncSession, db_cour: Course) -> None:
    await db.delete(db_cour)
    await db.commit()