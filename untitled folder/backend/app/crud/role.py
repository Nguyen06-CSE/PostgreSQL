# app/crud/role.py
from sqlalchemy import Sequence, select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import Role

async def get_role(db: AsyncSession) -> Sequence[Role]:
    result = await db.execute(select(Role))
    return result.scalars().all()

async def create_role(db: AsyncSession, name: str, description: str | None = None) -> Role:
    rol = Role(name=name, description = description)
    db.add(rol)
    await db.commit()
    await db.refresh(rol)
    return rol