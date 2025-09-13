from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas
from fastapi.responses import FileResponse
from ..database import get_db  

router = APIRouter(prefix="/api/knowledge-base", tags=["Knowledge Base"])


# LIST ALL ENTRIES
@router.get("/", response_model=List[schemas.KnowledgeBaseOut])
def list_all_entries(db: Session = Depends(get_db)):
    return db.query(models.KnowledgeBase).all()


# GET SINGLE ENTRY
@router.get("/{entry_id}", response_model=schemas.KnowledgeBaseOut)
def get_entry(entry_id: int, db: Session = Depends(get_db)):
    entry = db.query(models.KnowledgeBase).filter(models.KnowledgeBase.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Knowledge base entry not found")
    return entry


# LIST ENTRIES FOR A USER
@router.get("/users/{user_id}", response_model=List[schemas.KnowledgeBaseOut])
def get_user_entries(user_id: int, db: Session = Depends(get_db)):
    return db.query(models.KnowledgeBase).filter(models.KnowledgeBase.user_id == user_id).all()


# FILTER BY TYPE
@router.get("/users/{user_id}/{data_type}", response_model=List[schemas.KnowledgeBaseOut])
def get_user_entries_by_type(user_id: int, data_type: str, db: Session = Depends(get_db)):
    return (
        db.query(models.KnowledgeBase)
        .filter(models.KnowledgeBase.user_id == user_id, models.KnowledgeBase.data_type == data_type)
        .all()
    )


# DELETE AN ENTRY
@router.delete("/{entry_id}")
def delete_entry(entry_id: int, db: Session = Depends(get_db)):
    entry = db.query(models.KnowledgeBase).filter(models.KnowledgeBase.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Knowledge base entry not found")
    db.delete(entry)
    db.commit()
    return {"message": "Knowledge base entry deleted successfully"}


# DOWNLOAD AN ENTRY (as file or CSV)
@router.get("/{entry_id}/download")
def download_entry(entry_id: int, db: Session = Depends(get_db)):
    entry = db.query(models.KnowledgeBase).filter(models.KnowledgeBase.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Knowledge base entry not found")
    if entry.data_type == "file" and entry.path:
        return FileResponse(
            path=entry.path,
            filename=entry.path.split("/")[-1],
            media_type="application/pdf" 
        )
    # Otherwise, export as CSV
    import io, csv
    from fastapi.responses import StreamingResponse
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "User ID", "Data Type", "Path", "Data"])
    writer.writerow([entry.id, entry.user_id, entry.data_type, entry.path, entry.data])
    output.seek(0)
    return StreamingResponse(
        output,
        media_type="text/csv",
        headers={"Content-Disposition": f"attachment; filename=knowledge_entry_{entry_id}.csv"}
    )
