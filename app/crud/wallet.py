from sqlalchemy.orm import Session
import models,schemas
# from sqlalchemy import and__,or_
from typing import List,Optional
# from user import get_user
'''
Wallet Operations
Balance Inquiry: Get current wallet balance for a user
Add Money: Credit money to user's wallet (CREDIT transaction)
Withdraw Money: Debit money from user's wallet (DEBIT transaction)
Money Transfer: Transfer money between two users


Transfer System
Peer-to-Peer Transfer: Transfer money from one user to another
Transfer Validation: Ensure sender has sufficient balance
Atomic Transactions: Ensure transfer operations are atomic (both debit and credit succeed or fail together)
'''

    
#Wallet Operations
#get user balance
def get_user_balance(db:Session,user_id:int)->Optional[float]:
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        return None
    return db_user.balance
#add money to user balance
def add_money(db:Session,user_id:int,amount:float,description:Optional[str]=None)->Optional[models.User]:
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        return None
    transaction = models.Transaction(
        user_id=user_id,
        transaction_type='CREDIT',
        amount=amount,
        description=description
    )
    db.add(transaction)
    db_user.balance += amount
    db.commit()
    db.refresh(db_user)
    return db_user
#withdraw money from user balance
def withdraw_money(db:Session,user_id:int,amount:float,description:Optional[str]=None)->Optional[models.User]:
    # db_user = get_user(db,user_id)
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user or db_user.balance < amount:
        return None
    transaction = models.Transaction(
        user_id=user_id,
        transaction_type='DEBIT',
        amount=amount,
        description=description
    )
    db.add(transaction)
    db_user.balance -= amount
    db.commit()
    db.refresh(db_user)
    return db_user

