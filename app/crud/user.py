from sqlalchemy.orm import Session
import models,schemas
# from sqlalchemy import and__,or_
from typing import List,Optional

'''
Crud operations for User and Transaction models
User Management
User Profile: Retrieve and update user information
Initial Balance: Users start with a balance of 0
'''
#get a user by id
def get_user(db:Session,user_id:int)->Optional[models.User]:
    return db.query(models.User).filter(models.User.id == user_id).first()
#get a user by username
def get_user_by_username(db:Session,username:str)->Optional[models.User]:
    return db.query(models.User).filter(models.User.username == username).first()
#get a user by email
def get_user_by_email(db:Session,email:str)->Optional[models.User]:
    return db.query(models.User).filter(models.User.email == email).first()

#create a new user
def create_user(db:Session,user:schemas.UserCreate)->models.User:
    db_user = models.User(
        username = user.username,
        email = user.email,
        password = user.password,
        phone_number = user.phone_number,
        balence = user.balance
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
#update user information
def update_user(db:Session,user_id:int,user:schemas.UserBase)->Optional[models.User]:
    db_user = get_user(db,user_id)
    if not db_user:
        return None
    db_user.username = user.username
    db_user.email = user.email
    db_user.phone_number = user.phone_number
    db.commit()
    db.refresh(db_user)
    return db_user
#get all users with pagination
def get_users(db:Session,skip:int=0,limit:int=10)->List[models.User]:
    return db.query(models.User).offset(skip).limit(limit).all()
