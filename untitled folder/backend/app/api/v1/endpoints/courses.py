# app/api/v1/course.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.schemas.course import CourseCreate, CourseUpdate, CourseOut
from app.crud import course as crud_course

router = APIRouter(prefix="/courses", tags=["Course"])

@router.get("/", response_model=list[CourseOut])
async def list_courses(db: AsyncSession = Depends(get_db)):
    return await crud_course.get_course(db)

@router.get("/{cours_id}", response_model=list[CourseOut])
async def list_courses_by_id(cours_id: int, db: AsyncSession = Depends(get_db)):
    cours = await crud_course.get_courses_by_id(db, cours_id)

    if not cours:
        raise HTTPException(status_code=404, detail=f"Course {cours_id} not found")
    return [cours]

@router.patch("/{cours_id}", response_model=list[CourseOut])
async def update_course(cours_id: int, cours_in: CourseUpdate, db: AsyncSession = Depends(get_db)):
    db_cours = await crud_course.get_courses_by_id(db, cours_id)

    if not db_cours:
            raise HTTPException(status_code=404, detail=f"Course {cours_id} not found")

    update_cours = await crud_course.update_course(db = db, db_cours= db_cours, cours_update=cours_in)
    return [update_cours]


@router.post("/", response_model=CourseOut)
async def create_course(data: CourseCreate, db: AsyncSession = Depends(get_db)):
    return await crud_course.create_course(db, data.code, data.name, data.credits, data.department_id)

@router.delete("/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_course(cours_id: int, db: AsyncSession = Depends(get_db)):
    cour = await crud_course.get_course_by_id(db, cours_id)
    if not cour:
     raise HTTPException(status_code=404, detail=f"Course {cours_id} not found")

    await crud_course.delete_course(db, cour)
    return None