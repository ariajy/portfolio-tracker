from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas

router = APIRouter(prefix="/portfolio", tags=["Portfolio"])


@router.get("/summary/{user_id}", response_model=schemas.PortfolioSummary)
def get_portfolio_summary(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    holdings = db.query(models.Holding).filter(models.Holding.user_id == user_id).all()

    total_invested = sum(h.quantity * h.purchase_price for h in holdings)
    holdings_count = len(holdings)

    return schemas.PortfolioSummary(
        user_id=user_id,
        total_invested=round(total_invested, 2),
        holdings_count=holdings_count
    )