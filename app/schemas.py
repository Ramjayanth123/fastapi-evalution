from pydantic import BaseModel
from typing import List,Optional
from datetime import datetime

class UserBase(BaseModel):
    username:str
    email:str
    phone_number:Optional[str] = None
    balance:Optional[float] = 0.00
    created_at:Optional[datetime] = None
    updated_at:Optional[datetime] = None

class UserCreate(UserBase):
    password:str
    class Config:
        from_attribute = True
class UserResponse(UserBase):
    id:int
    class Config:
        from_attribute = True

class Transaction(BaseModel):
    user_id:int
    transaction_type:str # 'CREDIT', 'DEBIT', 'TRANSFER_IN', 'TRANSFER_OUT'
    amount:float
    description:Optional[str] = None
    reference_transaction_id:Optional[int] = None # For linking transfer transactions
    recipient_user_id:Optional[int] = None # For transfers
    created_at:Optional[datetime] = None

    class Config:
        from_attribute = True

class TransactionCreate(Transaction):
    pass
class TransactionResponse(Transaction):
    id:int
    class Config:
        from_attribute = True

class UserWithTransactions(UserResponse):
    transactions:List[TransactionResponse] = []
    class Config:
        from_attribute = True

