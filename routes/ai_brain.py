from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas
from ..database import get_db  

router = APIRouter(prefix="/api/ai-brain", tags=["AI Brain"])


# LIST & DETAIL
@router.get("/", response_model=List[schemas.AIBrainOut])
def get_all_ai_brains(db: Session = Depends(get_db)):
    """Get all AI Brain records"""
    return db.query(models.AIBrain).all()

@router.get("/{ai_brain_id}", response_model=schemas.AIBrainOut)
def get_ai_brain(ai_brain_id: int, db: Session = Depends(get_db)):
    """Get single AI Brain record"""
    ai_brain = db.query(models.AIBrain).filter(models.AIBrain.id == ai_brain_id).first()
    if not ai_brain:
        raise HTTPException(status_code=404, detail="AI Brain record not found")
    return ai_brain


# TOGGLE STATUS
@router.patch("/{ai_brain_id}/status", response_model=schemas.AIBrainOut)
def toggle_ai_brain_status(ai_brain_id: int, db: Session = Depends(get_db)):
    """Toggle AI Brain Active/Inactive"""
    ai_brain = db.query(models.AIBrain).filter(models.AIBrain.id == ai_brain_id).first()
    if not ai_brain:
        raise HTTPException(status_code=404, detail="AI Brain record not found")
    ai_brain.status = "inactive" if ai_brain.status == "active" else "active"
    db.commit()
    db.refresh(ai_brain)
    return ai_brain


# DELETE
@router.delete("/{ai_brain_id}")
def delete_ai_brain(ai_brain_id: int, db: Session = Depends(get_db)):
    """Delete AI Brain record"""
    ai_brain = db.query(models.AIBrain).filter(models.AIBrain.id == ai_brain_id).first()
    if not ai_brain:
        raise HTTPException(status_code=404, detail="AI Brain record not found")
    db.delete(ai_brain)
    db.commit()
    return {"message": "AI Brain record deleted successfully"}


# DOWNLOAD
@router.get("/{ai_brain_id}/download")
def download_ai_brain(ai_brain_id: int, db: Session = Depends(get_db)):
    """Simulate AI Brain data export/download"""
    ai_brain = db.query(models.AIBrain).filter(models.AIBrain.id == ai_brain_id).first()
    if not ai_brain:
        raise HTTPException(status_code=404, detail="AI Brain record not found")
    return {
        "id": ai_brain.id,
        "user_id": ai_brain.user_id,
        "website_sources": ai_brain.website_sources,
        "files": ai_brain.files,
        "snippets": ai_brain.snippets,
        "status": ai_brain.status,
    }



#summary of ai brain for a user
@router.get("/users/{user_id}/ai-brain", response_model=List[schemas.AIBrainOut])
def get_user_ai_brain(user_id: int, db: Session = Depends(get_db)):
    return db.query(models.AIBrain).filter(models.AIBrain.user_id == user_id).all()



#List all files for a user’s AI Brain
@router.get("/users/{user_id}/files", response_model=List[schemas.FileOut])
def get_user_files(user_id: int, db: Session = Depends(get_db)):
    return db.query(models.File).filter(models.File.user_id == user_id).all()



#Download a file
@router.get("/files/{file_id}/download")
def download_file(file_id: int, db: Session = Depends(get_db)):
    file = db.query(models.File).filter(models.File.id == file_id).first()
    if not file:
        raise HTTPException(status_code=404, detail="File not found")
    return {
        "id": file.id,
        "name": file.name,
        "type": file.type,
        "uploaded": file.uploaded,
        "path": file.path  # if you store file path
    }



#Delete a file
@router.delete("/files/{file_id}")
def delete_file(file_id: int, db: Session = Depends(get_db)):
    file = db.query(models.File).filter(models.File.id == file_id).first()
    if not file:
        raise HTTPException(status_code=404, detail="File not found")
    db.delete(file)
    db.commit()
    return {"message": "File deleted successfully"}



#List snippets for a user
@router.get("/users/{user_id}/snippets", response_model=List[schemas.SnippetOut])
def get_user_snippets(user_id: int, db: Session = Depends(get_db)):
    return db.query(models.Snippet).filter(models.Snippet.user_id == user_id).all()



#List website sources for a user
@router.get("/users/{user_id}/sources", response_model=List[schemas.SourceOut])
def get_user_sources(user_id: int, db: Session = Depends(get_db)):
    return db.query(models.Source).filter(models.Source.user_id == user_id).all()