from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from users.models import Users
from . import models, schemas

router = APIRouter(prefix="/api/billing", tags=["Billing & Subscription"])


#view
@router.get("/", response_model=List[schemas.BillingOut])
def get_subscriptions(db: Session = Depends(get_db)):
    users = db.query(models.Users).all()
    return [
        {
            "id": u.id,
            "user_id": u.id,
            "user_name": f"{u.firstName} {u.lastName}",
            "subscription_type": u.subscriptionType,
            "subscription_status": u.subscriptionStatus,
            "subscription_start": u.subscriptionStartDate,
            "subscription_end": u.subscriptionEndDate,
            "subscription_duration": u.subscriptionDurationType,
        }
        for u in users
    ]


#toggle
@router.patch("/{user_id}/status", response_model=schemas.BillingOut)
def toggle_subscription_status(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.Users).filter(models.Users.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.subscriptionStatus = (
        "inactive" if user.subscriptionStatus == "active" else "active"
    )
    db.commit()
    db.refresh(user)

    return {
        "id": user.id,
        "user_id": user.id,
        "user_name": f"{user.firstName} {user.lastName}",
        "subscription_type": user.subscriptionType,
        "subscription_status": user.subscriptionStatus,
        "subscription_start": user.subscriptionStartDate,
        "subscription_end": user.subscriptionEndDate,
        "subscription_duration": user.subscriptionDurationType,
    }


#delete
@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.Users).filter(models.Users.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(user)
    db.commit()
    return {"message": "User and subscription deleted successfully"}
