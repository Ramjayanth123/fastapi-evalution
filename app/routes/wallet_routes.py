from sqlalchemy.orm import Session
import models, schemas
from typing import List, Optional
from database import get_db
from fastapi import APIRouter, Depends, HTTPException, status
# from crud import user as user_crud
from crud import wallet as wallet_crud

router = APIRouter(
    prefix="/wallet", tags=["wallet"])
# Get balance
@router.get("/balance/{user_id}", response_model=float, status_code=status.HTTP_200_OK)
def get_balance(user_id: int, db: Session = Depends(get_db)):
    balance = wallet_crud.get_user_balance(db, user_id)
    if balance is None:
        raise HTTPException(status_code=404, detail="User not found")
    return balance
#add money
@router.post("/add/{user_id}", response_model=float, status_code=status.HTTP_200_OK)
def add_money(user_id: int, amount: float, description: Optional[str] = None, db: Session = Depends(get_db)):
    updated_user = wallet_crud.add_money(db, user_id, amount, description)
    if updated_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return updated_user.balance
#withdraw money
@router.post("/withdraw/{user_id}", response_model=float, status_code=status.HTTP_200_OK)
def withdraw_money(user_id: int, amount: float, description: Optional[str] = None, db: Session = Depends(get_db)):
    updated_user = wallet_crud.withdraw_money(db, user_id, amount, description)
    if updated_user is None:
        raise HTTPException(status_code=400, detail="Insufficient balance or user not found")
    return updated_user.balance
