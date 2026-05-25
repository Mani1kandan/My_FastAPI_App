from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate,UserResponse
from app.core.security import verify_password,get_password_hash

router=APIRouter()
async def get_user(
        user_id:int,
        db:AsyncSession=Depends(get_db)
):
    query=select(User).where(User.id==user_id)
    result=await db.execute(query)
    user=result.scalar_one_or_none()
    return user
    
async def create_user(user_in:UserCreate,db:AsyncSession=Depends(get_db)):
    hashed_pw=get_password_hash(user_in.password)
    new_user=User(
        email=user_in.email,
        hashed_password=hashed_pw
    )
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    return new_user