from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from datetime import datetime
from fastapi.responses import StreamingResponse
import io
import csv
from database import get_db
from users.models import Users
from agents import models as agent_models


router = APIRouter(prefix="/api/logs", tags=["Logs & Troubleshooting"])


@router.get("/")
def get_logs(
    db: Session = Depends(get_db),
    agent: Optional[str] = None,
    user: Optional[str] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    keyword: Optional[str] = None,
    user_id: Optional[int] = None,
):

    logs = []

    # EMAIL LOGS
    emails_query = (
    db.query(
        Users.firstName,
        Users.lastName,
        agent_models.EmailContent.status,
        agent_models.EmailContent.is_sent,
        agent_models.EmailContent.id.label("email_id"),
        agent_models.EmailCampaign.user_id,
    )
    .join(agent_models.EmailCampaign, Users.id == agent_models.EmailCampaign.user_id)
    .join(agent_models.EmailContent, agent_models.EmailCampaign.id == agent_models.EmailContent.campaign_id)
    )

    if user_id:
        emails_query = emails_query.filter(agent_models.EmailCampaign.user_id == user_id)

    emails = emails_query.all()

    for e in emails:
        logs.append({
            "id": f"email-{e.email_id}",
            "user_name": f"{e.firstName or ''} {e.lastName or ''}".strip(),
            "agent_name": None,   # emails don’t have agent_name
            "date": None,         # email_content has no created_at in your schema
            "type": "Email",
            "description": e.status or ("Sent to recipient" if e.is_sent else "Not sent")
        })

    # CALL LOGS
    calls = (
        db.query(
            agent_models.CallRecord.id,
            agent_models.CallRecord.from_contact_number,
            agent_models.CallRecord.contact_number,
            agent_models.CallRecord.result,
            agent_models.CallRecord.created_at,
        ).all()
    )

    for c in calls:
        logs.append({
            "id": f"call-{c.id}",
            "user_name": None,    # no relation to Users table
            "agent_name": None,   # no relation to PhoneAgent table
            "date": c.created_at,
            "type": "Call",
            "description": f"From {c.from_contact_number} to {c.contact_number} - {c.result}"
        })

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



# DOWNLOAD LOGS 
@router.get("/download/{log_id}")
def download_log(log_id: str, db: Session = Depends(get_db)):
    if log_id.startswith("email-"):
        email_id = int(log_id.replace("email-", ""))
        email = (
            db.query(
                Users.firstName,
                Users.lastName,
                agent_models.EmailContent.status,
                agent_models.EmailContent.is_sent,
                agent_models.EmailContent.id.label("email_id"),
                agent_models.EmailCampaign.user_id,
            )
            .join(agent_models.EmailCampaign, Users.id == agent_models.EmailCampaign.user_id)
            .join(agent_models.EmailContent, agent_models.EmailCampaign.id == agent_models.EmailContent.campaign_id)
            .filter(agent_models.EmailContent.id == email_id)
            .first()
        )
        if not email:
            raise HTTPException(status_code=404, detail="Email log not found")

        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["ID", "User Name", "Agent Name", "Date", "Type", "Description"])
        writer.writerow([
            f"email-{email.email_id}",
            f"{email.firstName or ''} {email.lastName or ''}".strip(),
            None,
            None,
            "Email",
            email.status or ("Sent to recipient" if email.is_sent else "Not sent"),
        ])
        output.seek(0)
        return StreamingResponse(
            output,
            media_type="text/csv",
            headers={"Content-Disposition": f"attachment; filename=email-{email_id}.csv"}
        )
    elif log_id.startswith("call-"):
        call_id = int(log_id.replace("call-", ""))
        call = db.query(agent_models.CallRecord).filter(agent_models.CallRecord.id == call_id).first()
        if not call:
            raise HTTPException(status_code=404, detail="Call log not found")

        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["ID", "User Name", "Agent Name", "Date", "Type", "Description"])
        writer.writerow([
            f"call-{call.id}",
            None,
            None,
            call.created_at,
            "Call",
            f"From {call.from_contact_number} to {call.contact_number} - {call.result}",
        ])
        output.seek(0)

        return StreamingResponse(
            output,
            media_type="text/csv",
            headers={"Content-Disposition": f"attachment; filename=call-{call_id}.csv"}
        )

    else:
        raise HTTPException(status_code=400, detail="Invalid log ID format")




# DELETE LOG
@router.delete("/{log_id}")
def delete_log(log_id: str, db: Session = Depends(get_db)):
    if log_id.startswith("email-"):
        email_id = int(log_id.replace("email-", ""))
        email = db.query(agent_models.EmailContent).filter(agent_models.EmailContent.id == email_id).first()
        if not email:
            raise HTTPException(status_code=404, detail="Email log not found")
        db.delete(email)
        db.commit()
        return {"message": f"Email log {email_id} deleted successfully"}

    elif log_id.startswith("call-"):
        call_id = int(log_id.replace("call-", ""))
        call = db.query(agent_models.CallRecord).filter(agent_models.CallRecord.id == call_id).first()
        if not call:
            raise HTTPException(status_code=404, detail="Call log not found")
        db.delete(call)
        db.commit()
        return {"message": f"Call log {call_id} deleted successfully"}

    else:
        raise HTTPException(status_code=400, detail="Invalid log ID format")
