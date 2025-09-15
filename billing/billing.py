from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from sqlalchemy import text
from database import get_db
from users.models import Users
from billing import schemas

router = APIRouter(prefix="/api/billing", tags=["Billing & Subscription"])


# GET ALL SUBSCRIPTIONS 
@router.get("/", response_model=List[schemas.BillingOut])
def get_subscriptions(db: Session = Depends(get_db)):
    print(">>> Using BillingOut schema:", schemas.BillingOut.model_json_schema())
    users = (
        db.query(
            Users.id.label("id"),
            Users.firstName.label("firstName"),
            Users.lastName.label("lastName"),
            Users.subscriptionType.label("subscriptionType"),
            Users.subscriptionStatus.label("subscriptionStatus"),
            Users.subscriptionStartDate.label("subscriptionStartDate"),
            Users.subscriptionEndDate.label("subscriptionEndDate"),
            Users.subscriptionDurationType.label("subscriptionDurationType"),
        ).all()
    )
    return [dict(u._mapping) for u in users]



# UPDATE SUBSCRIPTION STATUS 
@router.patch("/{user_id}/status/{new_status}", response_model=schemas.BillingOut)
def set_subscription_status(user_id: int, new_status: str, db: Session = Depends(get_db)):
    allowed_statuses = ["active", "inactive", "expired"]

    if new_status not in allowed_statuses:
        raise HTTPException(status_code=400, detail=f"Invalid status. Allowed: {allowed_statuses}")
    user = db.query(Users).filter(Users.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.subscriptionStatus = new_status
    db.commit()
    db.refresh(user)

    return {
        "id": user.id,
        "firstName": user.firstName,
        "lastName": user.lastName,
        "subscriptionType": user.subscriptionType,
        "subscriptionStatus": user.subscriptionStatus,
        "subscriptionStartDate": user.subscriptionStartDate,
        "subscriptionEndDate": user.subscriptionEndDate,
        "subscriptionDurationType": user.subscriptionDurationType,
    }


# DELETE USER 
@router.delete("/{user_id}/delete")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(Users).filter(Users.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Check if user is linked to any team
    team_ref = db.execute(
        text('SELECT 1 FROM team WHERE "userId" = :uid'),
        {"uid": user_id}
    ).fetchone()
    if team_ref:
        raise HTTPException(
            status_code=400,
            detail="Cannot delete user: still referenced in team table"
        )

    db.delete(user)
    db.commit()
    return {"message": f"User {user_id} deleted successfully"}

