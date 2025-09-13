from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
from database import get_db
from users.models import Users
from . import models, schemas


router = APIRouter(prefix="/api/agents", tags=["Agents"])


# List agents
@router.get("/", response_model=List[schemas.AgentOut])
def get_agents(db: Session = Depends(get_db)):
    agents = (
        db.query(
            models.PhoneAgent.id,
            models.PhoneAgent.agent_name,
            models.PhoneAgent.status,
            func.count(models.CallRecord.id).filter(
                models.CallRecord.from_contact_number == models.PhoneAgent.phone_number
            ).label("calls_handled"),
            func.count(models.AppointmentSetter.id).filter(
                models.AppointmentSetter.user_id == models.PhoneAgent.user_id
            ).label("appointments"),
            func.count(models.EmailContent.id).filter(
                (models.EmailContent.is_sent == True) &
                (models.EmailCampaign.user_id == models.PhoneAgent.user_id)
            ).label("emails_sent"),
            func.count(models.Users.id).filter(
                models.Users.id == models.PhoneAgent.user_id
            ).label("users"),
        )
        .outerjoin(
            models.CallRecord,
            models.CallRecord.from_contact_number == models.PhoneAgent.phone_number,
        )
        .outerjoin(
            models.AppointmentSetter,
            models.AppointmentSetter.user_id == models.PhoneAgent.user_id,
        )
        .outerjoin(
            models.EmailCampaign,
            models.EmailCampaign.user_id == models.PhoneAgent.user_id,
        )
        .outerjoin(
            models.EmailContent,
            models.EmailContent.campaign_id == models.EmailCampaign.id,
        )
        .outerjoin(
            models.Users,
            models.Users.id == models.PhoneAgent.user_id,
        )
        .group_by(models.PhoneAgent.id)
        .all()
    )

    return [
        schemas.AgentOut(
            id=a.id,
            name=a.agent_name,
            status="Online" if a.status else "Offline",
            calls_handled=a.calls_handled,
            appointments=a.appointments,
            emails_sent=a.emails_sent,
            users=a.users,
        )
        for a in agents
    ]



# Get single agent
@router.get("/{agent_id}", response_model=schemas.AgentOut)
def get_agent(agent_id: int, db: Session = Depends(get_db)):
    agent = db.query(models.PhoneAgent).filter(models.PhoneAgent.id == agent_id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    calls_handled = (
        db.query(func.count(models.CallRecord.id))
        .filter(models.CallRecord.from_contact_number == agent.phone_number)
        .scalar()
    )
    appointments = (
        db.query(func.count(models.AppointmentSetter.id))
        .filter(models.AppointmentSetter.user_id == agent.user_id)
        .scalar()
    )
    emails_sent = (
        db.query(func.count(models.EmailContent.id))
        .join(models.EmailCampaign, models.EmailCampaign.id == models.EmailContent.campaign_id)
        .filter(models.EmailCampaign.user_id == agent.user_id, models.EmailContent.is_sent == True)
        .scalar()
    )
    users = db.query(func.count(models.Users.id)).filter(models.Users.id == agent.user_id).scalar()

    return schemas.AgentOut(
        id=agent.id,
        name=agent.agent_name,
        status="Online" if agent.status else "Offline",
        calls_handled=calls_handled,
        appointments=appointments,
        emails_sent=emails_sent,
        users=users,
    )

# Toggle status
@router.patch("/{agent_id}/status", response_model=schemas.AgentOut)
def toggle_agent_status(agent_id: int, db: Session = Depends(get_db)):
    agent = db.query(models.PhoneAgent).filter(models.PhoneAgent.id == agent_id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")

    agent.status = not agent.status
    db.commit()
    db.refresh(agent)
    calls_handled = (
        db.query(func.count(models.CallRecord.id))
        .filter(models.CallRecord.from_contact_number == agent.phone_number)
        .scalar()
    )
    appointments = (
        db.query(func.count(models.AppointmentSetter.id))
        .filter(models.AppointmentSetter.user_id == agent.user_id)
        .scalar()
    )
    emails_sent = (
        db.query(func.count(models.EmailContent.id))
        .join(models.EmailCampaign, models.EmailCampaign.id == models.EmailContent.campaign_id)
        .filter(models.EmailCampaign.user_id == agent.user_id, models.EmailContent.is_sent == True)
        .scalar()
    )
    users = db.query(func.count(models.Users.id)).filter(models.Users.id == agent.user_id).scalar()

    return schemas.AgentOut(
        id=agent.id,
        name=agent.agent_name,
        status="Online" if agent.status else "Offline",
        calls_handled=calls_handled,
        appointments=appointments,
        emails_sent=emails_sent,
        users=users,
    )


# Delete agent
@router.delete("/{agent_id}")
def delete_agent(agent_id: int, db: Session = Depends(get_db)):
    agent = db.query(models.PhoneAgent).filter(models.PhoneAgent.id == agent_id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")

    db.delete(agent)
    db.commit()
    return {"message": f"Agent {agent.agent_name} deleted successfully"}


# Get users linked to an agent
@router.get("/{agent_id}/users")
def get_agent_users(agent_id: int, db: Session = Depends(get_db)):
    # find the agent
    agent = db.query(models.PhoneAgent).filter(models.PhoneAgent.id == agent_id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")

    users = db.query(Users).filter(Users.id == agent.user_id).all()
    if not users:
        return []

    result = []
    for u in users:
        active_agent = None
        if db.query(models.PhoneAgent).filter(models.PhoneAgent.user_id == u.id).first():
            active_agent = "Telephony"
        elif db.query(models.AppointmentSetter).filter(models.AppointmentSetter.user_id == u.id).first():
            active_agent = "Appointment"
        elif (
            db.query(models.EmailContent)
            .join(models.EmailCampaign, models.EmailCampaign.id == models.EmailContent.campaign_id)
            .filter(models.EmailCampaign.user_id == u.id, models.EmailContent.is_sent == True)
            .first()
        ):
            active_agent = "Emailing"

        result.append({
            "id": u.id,
            "firstName": u.firstName,
            "lastName": u.lastName,
            "email": u.email,
            "phoneNumber": u.phoneNumber,
            "role": u.role,
            "status": "Active" if u.activeProfile else "Inactive",
            "active_agent": active_agent
        })

    return result
