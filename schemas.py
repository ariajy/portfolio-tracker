from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional

# ── User ──────────────────────────────────────────
class UserCreate(BaseModel):
    name: str
    email: EmailStr

class UserOut(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True


# ── Stock ─────────────────────────────────────────
class StockCreate(BaseModel):
    ticker: str
    company_name: str

class StockOut(BaseModel):
    id: int
    ticker: str
    company_name: str

    class Config:
        from_attributes = True


# ── Holding ───────────────────────────────────────
class HoldingCreate(BaseModel):
    user_id: int
    stock_id: int
    quantity: float
    purchase_price: float
    purchase_date: date

class HoldingOut(BaseModel):
    id: int
    user_id: int
    stock_id: int
    quantity: float
    purchase_price: float
    purchase_date: date

    class Config:
        from_attributes = True


# ── Portfolio Summary ──────────────────────────────
class PortfolioSummary(BaseModel):
    user_id: int
    total_invested: float
    holdings_count: int