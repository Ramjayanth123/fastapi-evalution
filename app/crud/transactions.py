from sqlalchemy.orm import Session
import models,schemas
# from sqlalchemy import and__,or_
from typing import List,Optional
# from user import get_user
'''
Transaction Management
Create Transaction: Record debit/credit transactions for users
Transaction History: Retrieve user's transaction history with pagination
Transaction Details: Get specific transaction information
Transaction Types: Support DEBIT, CREDIT, TRANSFER_IN, TRANSFER_OUT
'''

#get user with transactions
def get_user_with_transactions(db:Session,user_id:int)->Optional[models.User]:
    return db.query(models.User).filter(models.User.id == user_id).join(models.User.transactions).first()
#get transaction by id
def get_transaction(db:Session,transaction_id:int)->Optional[models.Transaction]:
    return db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()
#get transactions by user id with pagination
def get_transactions_by_user(db:Session,user_id:int,skip:int=0,limit:int=10)->List[models.Transaction]:
    return db.query(models.Transaction).filter(models.Transaction.user_id == user_id).offset(skip).limit(limit).all()

#create a new transaction
def create_transaction(db:Session,transaction:schemas.TransactionCreate)->models.Transaction:
    transaction_data = transaction.model_dump(exclude_unset=True)
    db_transaction = models.Transaction(**transaction_data)
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    return db_transaction
#update user balance
def update_user_balence(db:Session,user_id:int,amount:float,transaction_type:str)->Optional[models.User]:
    # NOTE: Function name kept for backward compatibility, but internal field renamed to 'balance'
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        return None
    if transaction_type in ('CREDIT','TRANSFER_IN'):
        db_user.balance += amount
    elif transaction_type in ('DEBIT','TRANSFER_OUT'):
        if db_user.balance < amount:
            return None
        db_user.balance -= amount
    else:
        return None

    db.commit()
    db.refresh(db_user)
    return db_user
#transfer money between users
def transfer_money(db:Session,sender_id:int,recipient_id:int,amount:float,description:Optional[str]=None)->bool:
    sender = db.query(models.User).filter(models.User.id == sender_id).first()
    recipient = db.query(models.User).filter(models.User.id == recipient_id).first()
    if not sender or not recipient:
        return False
    if sender.balance < amount:
        return False
    try:
        # Debit sender
        sender_transaction = models.Transaction(
            user_id=sender_id,
            transaction_type='TRANSFER_OUT',
            amount=amount,
            description=description,
            recipient_user_id=recipient_id
        )
        db.add(sender_transaction)
        sender.balance -= amount

        # Credit recipient
        recipient_transaction = models.Transaction(
            user_id=recipient_id,
            transaction_type='TRANSFER_IN',
            amount=amount,
            description=description,
            reference_transaction_id=sender_transaction.id
        )
        db.add(recipient_transaction)
        recipient.balance += amount

        db.commit()
        return True
    except Exception:
        db.rollback()
        return False