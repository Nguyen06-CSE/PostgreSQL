# app/models/class_.py
from sqlalchemy import ForeignKey, CheckConstraint, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from app.models.base import Base

class Class(Base):
    __tablename__ = "classes"
    __table_args__ = (
        CheckConstraint("max_students > 0", name="ck_classes_max_students_positive"),
        UniqueConstraint("course_id", "semester", "lecturer_id", name="uq_classes_course_sem_lect"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    course_id: Mapped[int] = mapped_column(ForeignKey("courses.id"), nullable=False)
    lecturer_id: Mapped[int] = mapped_column(ForeignKey("lecturers.id"), nullable=False)
    semester: Mapped[str] = mapped_column(nullable=False)
    max_students: Mapped[int] = mapped_column(nullable=False)
    current_students: Mapped[int] = mapped_column(default=0)