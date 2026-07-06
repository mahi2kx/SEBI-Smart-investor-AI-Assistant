from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime


# ---------- Auth ----------
class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    risk_profile: Optional[str] = "moderate"


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    risk_profile: str

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ---------- Holdings ----------
class HoldingCreate(BaseModel):
    symbol: str
    quantity: float
    avg_buy_price: float
    asset_class: Optional[str] = "equity"


class HoldingOut(HoldingCreate):
    id: int

    class Config:
        from_attributes = True


# ---------- Chat ----------
class ChatRequest(BaseModel):
    message: str
    agent: Optional[str] = "orchestrator"  # portfolio | compliance | market | orchestrator


class ChatResponse(BaseModel):
    agent: str
    reply: str


class ChatHistoryOut(BaseModel):
    agent: str
    role: str
    content: str
    created_at: datetime

    class Config:
        from_attributes = True
