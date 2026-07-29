# app/models/grade.py
from sqlalchemy import ForeignKey, CheckConstraint, Numeric
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from app.models.base import Base

class Grade(Base):
    __tablename__ = "grades"
    __table_args__ = (
        CheckConstraint("score >= 0 AND score <= 10", name="ck_grades_score_range"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    enrollment_id: Mapped[int] = mapped_column(
        ForeignKey("enrollments.id", ondelete="CASCADE"), unique=True, nullable=False
    )
    score: Mapped[float | None] = mapped_column(Numeric(4, 2))
    graded_at: Mapped[datetime | None]