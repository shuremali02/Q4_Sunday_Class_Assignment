from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

app = FastAPI()

# 1. Create a User class with name, pin_number, and bank_balance attributes
class User(BaseModel):
    name: str
    pin_number: int
    bank_balance: float

# 2. Create an in-memory database with 3 users
db: Dict[str, User] = {
    "ali": User(name="ali", pin_number=1234, bank_balance=1000.0),
    "ahmed": User(name="ahmed", pin_number=5678, bank_balance=500.0),
    "saad": User(name="saad", pin_number=9876, bank_balance=2000.0),
}

# Pydantic models for request validation
class AuthenticationRequest(BaseModel):
    name: str
    pin_number: int

class DepositRequest(BaseModel):
    name: str
    amount: float

class TransferRequest(BaseModel):
    sender_name: str
    recipient_name: str
    amount: float

class UserResponse(BaseModel):
    name: str
    bank_balance: float


@app.get("/")
def read_root():
    return {"message": "Welcome to the Bank API"}

# 3. Create POST endpoint /authenticate
@app.post("/authenticate", response_model=UserResponse)
def authenticate_user(request: AuthenticationRequest):
    user = db.get(request.name)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if user.pin_number != request.pin_number:
        raise HTTPException(status_code=401, detail="Invalid PIN")
    return user

# 5. Create POST endpoint /deposit
@app.post("/deposit")
def deposit(request: DepositRequest):
    user = db.get(request.name)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if request.amount <= 0:
        raise HTTPException(status_code=400, detail="Deposit amount must be positive")
    
    user.bank_balance += request.amount
    return {"message": f"Deposit successful. New balance for {user.name} is {user.bank_balance}"}

# 4. Create POST endpoint /bank-transfer
@app.post("/bank-transfer")
def bank_transfer(request: TransferRequest):
    sender = db.get(request.sender_name)
    recipient = db.get(request.recipient_name)

    if not sender:
        raise HTTPException(status_code=404, detail="Sender not found")
    if not recipient:
        raise HTTPException(status_code=404, detail="Recipient not found")
    
    if request.sender_name == request.recipient_name:
        raise HTTPException(status_code=400, detail="Sender and recipient cannot be the same person")

    if request.amount <= 0:
        raise HTTPException(status_code=400, detail="Transfer amount must be a positive number")

    if sender.bank_balance < request.amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")

    sender.bank_balance -= request.amount
    recipient.bank_balance += request.amount

    return {
        "message": "Transfer successful",
        "sender_new_balance": sender.bank_balance,
        "recipient_new_balance": recipient.bank_balance
    }

# To run this application:
# 1. Install FastAPI and Uvicorn: pip install fastapi "uvicorn[standard]"
# 2. Save the code as main.py
# 3. Run the server: uvicorn main:app --reload
