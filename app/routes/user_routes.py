from sqlalchemy.orm import Session
import models, schemas
from sqlalchemy import and_, or_
from typing import List, Optional
from database import get_db
from fastapi import APIRouter, Depends, HTTPException, status
from crud import user as user_crud

router = APIRouter(
    prefix="/users",tags=["users"]
)
#add user
@router.post("/", response_model=schemas.UserResponse,status_code=status.HTTP_201_CREATED)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    add_user = user_crud.create_user(db, user)
    return add_user

#get user by id
@router.get("/{user_id}", response_model=schemas.UserResponse,status_code=status.HTTP_200_OK)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = user_crud.get_user(db, user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

#get all users
@router.get("/", response_model=List[schemas.UserResponse],status_code=status.HTTP_200_OK)
def read_users(skip: int = 0, limit: int = 10, db:Session = Depends(get_db)):
    users = user_crud.get_users(db, skip=skip, limit=limit)
    return users

#update user
@router.put("/{user_id}", response_model=schemas.UserResponse,status_code=status.HTTP_200_OK)
def update_user(user_id: int, user: schemas.UserBase, db: Session = Depends(get_db)):
    db_user = user_crud.update_user(db, user_id, user)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


