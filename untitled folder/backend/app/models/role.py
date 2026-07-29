# app/models/role.py
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base

class Role(Base):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True, nullable=False)
    description: Mapped[str | None]

    users: Mapped[list["User"]] = relationship(back_populates="role")