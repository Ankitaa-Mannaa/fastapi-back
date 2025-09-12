from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas
from ..database import get_db  

router = APIRouter(prefix="/api/agents", tags=["Agents"])

#list all
@router.get("/", response_model=List[schemas.AgentOut])
def get_agents(db: Session = Depends(get_db)):
    agents = (
        db.query(
            models.PhoneAgent.id,
            models.PhoneAgent.name,
            models.PhoneAgent.calls_handled,
            models.PhoneAgent.status,
            models.AppointmentSetter.appointments,
        )
        .join(models.AppointmentSetter, models.AppointmentSetter.agent_id == models.PhoneAgent.id)
        .all()
    )
    return [schemas.AgentOut(
        id=a.id,
        name=a.name,
        appointments=a.appointments,
        calls_handled=a.calls_handled,
        status=a.status
    ) for a in agents]


#get single agent
@router.get("/{agent_id}", response_model=schemas.AgentOut)
def get_agent(agent_id: int, db: Session = Depends(get_db)):
    agent = (
        db.query(
            models.PhoneAgent.id,
            models.PhoneAgent.name,
            models.PhoneAgent.calls_handled,
            models.PhoneAgent.status,
            models.AppointmentSetter.appointments,
        )
        .join(models.AppointmentSetter, models.AppointmentSetter.agent_id == models.PhoneAgent.id)
        .filter(models.PhoneAgent.id == agent_id)
        .first()
    )
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    return schemas.AgentOut(
        id=agent.id,
        name=agent.name,
        appointments=agent.appointments,
        calls_handled=agent.calls_handled,
        status=agent.status
    )


#toggle status
@router.patch("/{agent_id}/status", response_model=schemas.AgentOut)
def toggle_agent_status(agent_id: int, db: Session = Depends(get_db)):
    agent = db.query(models.PhoneAgent).filter(models.PhoneAgent.id == agent_id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    agent.status = "offline" if agent.status == "online" else "online"
    db.commit()
    db.refresh(agent)

    # fetch appointments for response
    appointments = db.query(models.AppointmentSetter).filter(models.AppointmentSetter.agent_id == agent.id).first()
    return schemas.AgentOut(
        id=agent.id,
        name=agent.name,
        appointments=appointments.appointments if appointments else 0,
        calls_handled=agent.calls_handled,
        status=agent.status
    )



@router.delete("/{agent_id}")
def delete_agent(agent_id: int, db: Session = Depends(get_db)):
    agent = db.query(models.PhoneAgent).filter(models.PhoneAgent.id == agent_id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    db.delete(agent)
    db.commit()
    return {"message": "Agent deleted successfully"}



@router.get("/{agent_id}/summary")
def get_agent_summary(agent_id: int, db: Session = Depends(get_db)):
    agent = db.query(models.PhoneAgent).filter(models.PhoneAgent.id == agent_id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    user_count = db.query(models.Users).filter(models.Users.id == agent.user_id).count()
    appointments = db.query(models.AppointmentSetter).filter(
        models.AppointmentSetter.user_id == agent.user_id
    ).count()
    emails_sent = (
        db.query(models.EmailContent)
        .join(models.EmailCampaign, models.EmailCampaign.id == models.EmailContent.campaign_id)
        .filter(models.EmailCampaign.user_id == agent.user_id, models.EmailContent.is_sent == True)
        .count()
    )
    calls_handled = (
        db.query(models.CallRecord).filter(models.CallRecord.agent_id == agent.id).count()
    )
    return {
        "id": agent.id,
        "name": agent.agent_name,
        "users": user_count,
        "appointments": appointments,
        "emails_sent": emails_sent,
        "calls_handled": calls_handled,
        "status": "Online" if agent.status else "Offline",
    }



@router.get("/{agent_id}/users")
def get_agent_users(agent_id: int, db: Session = Depends(get_db)):
    agent = db.query(models.PhoneAgent).filter(models.PhoneAgent.id == agent_id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    users = db.query(models.Users).filter(models.Users.id == agent.user_id).all()
    result = []

    for u in users:
        # Detect active agent role
        active_agent = None
        if db.query(models.PhoneAgent).filter(models.PhoneAgent.user_id == u.id).first():
            active_agent = "Telephony"
        elif db.query(models.AppointmentSetter).filter(models.AppointmentSetter.user_id == u.id).first():
            active_agent = "Appointment"
        elif (
            db.query(models.EmailContent)
            .join(models.EmailCampaign, models.EmailCampaign.id == models.EmailContent.campaign_id)
            .filter(models.EmailCampaign.user_id == u.id)
            .first()
        ):
            active_agent = "Emailing"

        result.append({
            "id": u.id,
            "name": f"{u.firstName} {u.lastName}",
            "email": u.email,
            "active_agent": active_agent,
            "status": "Active" if u.activeProfile else "Inactive"
        })

    return result
