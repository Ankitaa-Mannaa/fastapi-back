from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
import io, csv
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from users.models import Users
from . import models, schemas

router = APIRouter(prefix="/api/ai-brain", tags=["AI Brain"])

# LIST USERS WITH COUNTS 
@router.get("/", response_model=List[schemas.AIBrainUserOut])
def list_ai_brain_users(db: Session = Depends(get_db)):
    users = db.query(Users).all()
    result = []
    for u in users:
        sources_count = db.query(models.KnowledgeBase).filter(
            models.KnowledgeBase.user_id == u.id,
            models.KnowledgeBase.data_type == "website"
        ).count()
        files_count = db.query(models.KnowledgeBase).filter(
            models.KnowledgeBase.user_id == u.id,
            models.KnowledgeBase.data_type == "files"
        ).count()
        snippets_count = db.query(models.KnowledgeBase).filter(
            models.KnowledgeBase.user_id == u.id,
            models.KnowledgeBase.data_type == "snippet"
        ).count()

        result.append({
            "id": u.id,
            "name": f"{u.firstName} {u.lastName}",
            "website_sources": sources_count,
            "files": files_count,
            "snippets": snippets_count,
            "status": "Active" if u.activeProfile else "Inactive"
        })
    return result

# GET DETAILS FOR ONE USER 
@router.get("/{user_id}", response_model=schemas.AIBrainUserDetail)
def get_user_brain(user_id: int, db: Session = Depends(get_db)):
    user = db.query(Users).filter(Users.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    files = db.query(models.KnowledgeBase).filter(
        models.KnowledgeBase.user_id == user_id,
        models.KnowledgeBase.data_type == "files"
    ).all()
    snippets = db.query(models.KnowledgeBase).filter(
        models.KnowledgeBase.user_id == user_id,
        models.KnowledgeBase.data_type == "snippet"
    ).all()
    sources = db.query(models.KnowledgeBase).filter(
        models.KnowledgeBase.user_id == user_id,
        models.KnowledgeBase.data_type == "website"
    ).all()

    return {
        "id": user.id,
        "name": f"{user.firstName} {user.lastName}",
        "status": "Active" if user.activeProfile else "Inactive",
        "files": files,
        "snippets": snippets,
        "sources": sources
    }

# DELETE ENTRY 
@router.delete("/{entry_id}")
def delete_entry(entry_id: int, db: Session = Depends(get_db)):
    entry = db.query(models.KnowledgeBase).filter(models.KnowledgeBase.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Entry not found")
    db.delete(entry)
    db.commit()
    return {"message": f"Entry {entry_id} deleted successfully"}


# DOWNLOAD SINGLE ENTRY 
@router.get("/entries/{entry_id}/download")
def download_entry(entry_id: int, db: Session = Depends(get_db)):
    entry = db.query(models.KnowledgeBase).filter(models.KnowledgeBase.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Entry not found")

    # If entry is a file
    if entry.data_type == "files" and entry.path:
        return FileResponse(
            path=entry.path,
            filename=entry.path.split("/")[-1],
            media_type="application/octet-stream"
        )

    # Otherwise export snippet/website as CSV
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "User ID", "Data Type", "Data", "Path"])
    writer.writerow([entry.id, entry.user_id, entry.data_type, entry.data, entry.path or ""])
    output.seek(0)

    return StreamingResponse(
        output,
        media_type="text/csv",
        headers={"Content-Disposition": f"attachment; filename=entry_{entry_id}.csv"}
    )


# DOWNLOAD ALL USER DATA 
@router.get("/users/{user_id}/download")
def download_user_data(user_id: int, db: Session = Depends(get_db)):
    user = db.query(Users).filter(Users.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    entries = db.query(models.KnowledgeBase).filter(models.KnowledgeBase.user_id == user_id).all()
    if not entries:
        raise HTTPException(status_code=404, detail="No AI Brain data for this user")

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "Data Type", "Data", "Path"])
    for e in entries:
        writer.writerow([e.id, e.data_type, e.data, e.path or ""])
    output.seek(0)

    return StreamingResponse(
        output,
        media_type="text/csv",
        headers={"Content-Disposition": f"attachment; filename=ai_brain_user_{user_id}.csv"}
    )