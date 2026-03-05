from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas

router = APIRouter(prefix="/holdings", tags=["Holdings"])


@router.post("/", response_model=schemas.HoldingOut)
def add_holding(holding: schemas.HoldingCreate, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == holding.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    stock = db.query(models.Stock).filter(models.Stock.id == holding.stock_id).first()
    if not stock:
        raise HTTPException(status_code=404, detail="Stock not found")

    new_holding = models.Holding(
        user_id=holding.user_id,
        stock_id=holding.stock_id,
        quantity=holding.quantity,
        purchase_price=holding.purchase_price,
        purchase_date=holding.purchase_date
    )
    db.add(new_holding)
    db.commit()
    db.refresh(new_holding)
    return new_holding


@router.get("/{user_id}", response_model=list[schemas.HoldingOut])
def get_holdings(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    holdings = db.query(models.Holding).filter(models.Holding.user_id == user_id).all()
    return holdings


@router.delete("/{holding_id}")
def delete_holding(holding_id: int, db: Session = Depends(get_db)):
    holding = db.query(models.Holding).filter(models.Holding.id == holding_id).first()
    if not holding:
        raise HTTPException(status_code=404, detail="Holding not found")

    db.delete(holding)
    db.commit()
    return {"message": f"Holding {holding_id} deleted successfully"}