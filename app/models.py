from database import Base
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from datetime import datetime

'''
-- Users Table
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    phone_number VARCHAR(15),
    balance DECIMAL(10,2) DEFAULT 0.00,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Transactions Table
CREATE TABLE transactions (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    transaction_type VARCHAR(20) NOT NULL, -- 'CREDIT', 'DEBIT', 'TRANSFER_IN', 'TRANSFER_OUT'
    amount DECIMAL(10,2) NOT NULL,
    description TEXT,
    reference_transaction_id INTEGER REFERENCES transactions(id), -- For linking transfer transactions
    recipient_user_id INTEGER REFERENCES users(id), -- For transfers
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


'''

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    phone_number = Column(String(15))
    # Renamed from 'balence' to 'balance' to match schema
    # Map Python attribute 'balance' to existing DB column 'balence' (legacy spelling)
    balance = Column("balence", Float, default=0.00)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now(), nullable=False)

    # Outgoing / primary user transactions (user_id)
    transactions = relationship(
        "Transaction",
        back_populates="user",
        foreign_keys="Transaction.user_id",
        cascade="all, delete-orphan"
    )
    # Transactions where this user is the recipient (recipient_user_id)
    received_transfers = relationship(
        "Transaction",
        back_populates="recipient",
        foreign_keys="Transaction.recipient_user_id"
    )

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))  # Owner / initiator
    transaction_type = Column(String(20), nullable=False)  # 'CREDIT', 'DEBIT', 'TRANSFER_IN', 'TRANSFER_OUT'
    amount = Column(Float, nullable=False)
    description = Column(String)
    reference_transaction_id = Column(Integer, ForeignKey("transactions.id"))  # For linking transfer transactions
    recipient_user_id = Column(Integer, ForeignKey("users.id"))  # For transfers
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationship to initiating user
    user = relationship(
        "User",
        foreign_keys=[user_id],
        back_populates="transactions"
    )
    # Relationship to recipient user (for transfers)
    recipient = relationship(
        "User",
        foreign_keys=[recipient_user_id],
        back_populates="received_transfers"
    )
    # Self-referential link to original transaction (e.g., pair transfer records)
    reference_transaction = relationship(
        "Transaction",
        remote_side=[id],
        foreign_keys=[reference_transaction_id],
        backref="related_transactions"
    )