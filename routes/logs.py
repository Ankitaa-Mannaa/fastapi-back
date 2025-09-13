from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from datetime import datetime
from fastapi.responses import StreamingResponse
import io
import csv
from .. import models
from ..database import get_db

router = APIRouter(prefix="/api/logs", tags=["Logs & Troubleshooting"])


@router.get("/")
def get_logs(
    db: Session = Depends(get_db),
    agent: Optional[str] = Query(None),
    user: Optional[str] = Query(None),
    start_date: Optional[datetime] = Query(None),
    end_date: Optional[datetime] = Query(None),
    keyword: Optional[str] = Query(None),
):
    logs = []
    # EMAIL LOGS
    emails = (
        db.query(
            models.Users.firstName,
            models.Users.lastName,
            models.EmailContent.status,
            models.EmailContent.is_sent,
            models.EmailContent.id.label("email_id"),
            models.EmailCampaign.user_id,
        )
        .join(models.EmailCampaign, models.Users.id == models.EmailCampaign.user_id)
        .join(models.EmailContent, models.EmailCampaign.id == models.EmailContent.campaign_id)
        .all()
    )
    for e in emails:
        logs.append({
            "user_name": f"{e.firstName} {e.lastName}".strip(),
            "agent_name": None,   # emails don’t have agent_name
            "date": None,         # email_content table in dump has no created_at
            "type": "Email",
            "description": e.status or ("Sent to recipient" if e.is_sent else "Not sent")
        })
    # CALL LOGS
    calls = (
        db.query(
            models.CallRecord.id,
            models.CallRecord.result,
            models.CallRecord.created_at,
            models.PhoneAgent.agent_name,
            models.Users.firstName,
            models.Users.lastName,
        )
        .join(models.PhoneAgent, models.CallRecord.agent_id == models.PhoneAgent.id)
        .join(models.Users, models.PhoneAgent.user_id == models.Users.id)
        .all()
    )
    for c in calls:
        logs.append({
            "user_name": f"{c.firstName} {c.lastName}".strip(),
            "agent_name": c.agent_name,
            "date": c.created_at,
            "type": "Call",
            "description": c.result
        })
    # FILTERS
    if agent:
        logs = [l for l in logs if l["agent_name"] and agent.lower() in l["agent_name"].lower()]
    if user:
        logs = [l for l in logs if user.lower() in l["user_name"].lower()]
    if keyword:
        logs = [l for l in logs if l["description"] and keyword.lower() in l["description"].lower()]
    if start_date or end_date:
        logs = [
            l for l in logs
            if l["date"] and (
                (not start_date or l["date"] >= start_date) and
                (not end_date or l["date"] <= end_date)
            )
        ]
    logs.sort(key=lambda x: x["date"] or datetime.min, reverse=True)
    return logs



# DOWNLOAD LOGS (CSV)
@router.get("/download")
def download_logs(db: Session = Depends(get_db)):
    logs = get_logs(db)

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "User Name", "Agent Name", "Date", "Type", "Description"])
    for l in logs:
        writer.writerow([l["id"], l["user_name"], l["agent_name"], l["date"], l["type"], l["description"]])
    output.seek(0)

    return StreamingResponse(
        output,
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=logs.csv"}
    )



# DELETE LOG (by ID)
@router.delete("/{log_id}")
def delete_log(log_id: str, db: Session = Depends(get_db)):
    """
    log_id format:
      - "email-<id>" for email logs
      - "call-<id>" for call logs
    """
    if log_id.startswith("email-"):
        email_id = int(log_id.replace("email-", ""))
        email = db.query(models.EmailContent).filter(models.EmailContent.id == email_id).first()
        if not email:
            raise HTTPException(status_code=404, detail="Email log not found")
        db.delete(email)
        db.commit()
        return {"message": f"Email log {email_id} deleted successfully"}

    elif log_id.startswith("call-"):
        call_id = int(log_id.replace("call-", ""))
        call = db.query(models.CallRecord).filter(models.CallRecord.id == call_id).first()
        if not call:
            raise HTTPException(status_code=404, detail="Call log not found")
        db.delete(call)
        db.commit()
        return {"message": f"Call log {call_id} deleted successfully"}

    else:
        raise HTTPException(status_code=400, detail="Invalid log ID format")