from sqlalchemy.orm import Session
import models, schemas
# from sqlalchemy import and_, or_
from typing import List, Optional
from database import get_db
from fastapi import APIRouter, Depends, HTTPException, status
from crud import transactions as transactions_crud
router = APIRouter(
    prefix="/transactions", tags=["transactions"]
)
#create transaction
@router.post("/", response_model=schemas.TransactionResponse, status_code=status.HTTP_201_CREATED)
def create_transaction(transaction: schemas.TransactionCreate, db: Session = Depends(get_db)):
    db_transaction = transactions_crud.create_transaction(db, transaction)
    if not db_transaction:
        raise HTTPException(status_code=400, detail="Transaction could not be created")
    # Update user balance
    updated_user = transactions_crud.update_user_balence(db, db_transaction.user_id, db_transaction.amount, db_transaction.transaction_type)
    if not updated_user:
        raise HTTPException(status_code=400, detail="Insufficient balance or invalid user")
    return db_transaction
#get transactions by user
@router.get("/user/{user_id}", response_model=List[schemas.TransactionResponse], status_code=status.HTTP_200_OK)
def get_transactions_by_user(user_id: int, skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    transactions = transactions_crud.get_transactions_by_user(db, user_id, skip=skip, limit=limit)
    return transactions
#transfer money between users
@router.post("/transfer", status_code=status.HTTP_200_OK)
def transfer_money(sender_id: int, recipient_id: int, amount: float, description: Optional[str] = None, db: Session = Depends(get_db)):
    success = transactions_crud.transfer_money(db, sender_id, recipient_id, amount, description)
    if not success:
        raise HTTPException(status_code=400, detail="Transfer failed. Check user IDs and balances.")
    return {"message": "Transfer successful"}
#get transaction by id
@router.get("/{transaction_id}", response_model=schemas.TransactionResponse, status_code=status.HTTP_200_OK)
def get_transaction(transaction_id: int, db: Session = Depends(get_db)):
    db_transaction = transactions_crud.get_transaction(db, transaction_id)
    if db_transaction is None:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return db_transaction   


