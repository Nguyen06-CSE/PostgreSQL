# app/api/v1/roles.py
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.schemas.role import RoleCreate, RoleUpdate, RoleOut
from app.crud import role as crud_roles


router = APIRouter(prefix="/roles", tags=["roles"])

@router.get("/", response_model=list[RoleOut])
async def list_roles(db: AsyncSession = Depends(get_db)):
    return await crud_roles.get_role(db)

@router.post("/", response_model=RoleOut)
async def create_role(data: RoleCreate, db: AsyncSession = Depends(get_db)):
    return await crud_roles.create_role(db, data.name, data.description)