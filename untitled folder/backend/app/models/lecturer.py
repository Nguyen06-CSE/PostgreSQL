# app/models/lecturer.py
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base

class Lecturer(Base):
    __tablename__ = "lecturers"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False
    )
    department_id: Mapped[int] = mapped_column(ForeignKey("departments.id"), nullable=False)
    employee_code: Mapped[str] = mapped_column(unique=True, nullable=False)
    title: Mapped[str | None]

    user: Mapped["User"] = relationship(back_populates="lecturer")