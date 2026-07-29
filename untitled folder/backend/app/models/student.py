from sqlalchemy import ForeignKey, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base

class Student(Base):
    __tablename__ = "students"
    __table_args__ = (
        CheckConstraint("enrollment_year >= 2000", name="ck_students_enrollment_year"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False
    )
    department_id: Mapped[int] = mapped_column(ForeignKey("departments.id"), nullable=False)
    student_code: Mapped[str] = mapped_column(unique=True, nullable=False)
    enrollment_year: Mapped[int] = mapped_column(nullable=False)

    user: Mapped["User"] = relationship(back_populates="student")