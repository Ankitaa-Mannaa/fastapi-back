from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List
from database import get_db
from users import models
from users import schemas

router = APIRouter(prefix="/api/users", tags=["User Management"])


# list all users
@router.get("/", response_model=List[schemas.UserOut])
def list_users(
    status: str = None,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    query = db.query(models.Users).filter(
        or_(models.Users.isDeleted == False, models.Users.isDeleted.is_(None))
    )
    if status:
        query = query.filter(models.Users.subscriptionStatus == status)
    users = query.offset(skip).limit(limit).all()
    results = []
    for u in users:
        results.append(
            schemas.UserOut(
                id=u.id,
                firstName=u.firstName,
                lastName=u.lastName,
                city=u.city,
                email=u.email,
                name=f"{u.firstName or ''} {u.lastName or ''}".strip(),
                status=u.subscriptionStatus
            )
        )
    return results



# GET single user 
@router.get("/{user_id}", response_model=schemas.UserOut)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.Users).filter(models.Users.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return schemas.UserOut(
        id=user.id,
        firstName=user.firstName,
        lastName=user.lastName,
        city=user.city,
        email=user.email,
        name=f"{user.firstName or ''} {user.lastName or ''}".strip(),
        status=user.subscriptionStatus
    )


# UPDATE USER (edit form)
@router.put("/{user_id}", response_model=schemas.UserOut)
def update_user(user_id: int, updates: schemas.UserUpdate, db: Session = Depends(get_db)):
    user = db.query(models.Users).filter(models.Users.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    for key, value in updates.model_dump(exclude_unset=True).items():
        setattr(user, key, value)
    db.commit()
    db.refresh(user)

    return schemas.UserOut(
        id=user.id,
        firstName=user.firstName,
        lastName=user.lastName,
        city=user.city,
        email=user.email,
        name=f"{user.firstName or ''} {user.lastName or ''}".strip(),
        status=user.subscriptionStatus
    )


# TOGGLE STATUS 
@router.patch("/{user_id}/status", response_model=schemas.UserOut)
def toggle_user_status(user_id: int, status: str, db: Session = Depends(get_db)):
    user = db.query(models.Users).filter(models.Users.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.subscriptionStatus = status
    db.commit()
    db.refresh(user)

    return schemas.UserOut(
        id=user.id,
        firstName=user.firstName,
        lastName=user.lastName,
        city=user.city,
        email=user.email,
        name=f"{user.firstName or ''} {user.lastName or ''}".strip(),
        status=user.subscriptionStatus
    )


# DELETE USER (soft delete)
@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.Users).filter(models.Users.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Perform soft delete
    user.isDeleted = True
    db.commit()
    db.refresh(user)

    return {"message": f"User {user_id} marked as deleted"}
