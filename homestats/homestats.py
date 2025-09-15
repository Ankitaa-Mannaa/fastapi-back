from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from users.models import Users
from agents.models import PhoneAgent, AppointmentSetter, CallRecord, EmailCampaign, EmailContent
from database import get_db
from homestats import models


router = APIRouter(prefix="/api/stats", tags=["Dashboard Stats"])


# ---- USERS ----
@router.get("/users")
def get_user_stats(db: Session = Depends(get_db)):
    total_users = db.query(Users).count()
    daily_subs = db.query(Users).filter(Users.subscriptionStatus == "active").count()
    profile_deletions = db.query(Users).filter(Users.isDeleted == True).count()
    return {
        "total_users": total_users,
        "daily_subscriptions": daily_subs,
        "profile_deletions": profile_deletions
    }


# ---- AGENTS ----
@router.get("/agents")
def get_agent_stats(db: Session = Depends(get_db)):
    total_active = db.query(PhoneAgent).filter(PhoneAgent.status == True).count()
    appointment = db.query(AppointmentSetter).filter(AppointmentSetter.is_active == True).count()
    emailing = db.query(EmailCampaign).count()
    telephony = db.query(PhoneAgent).count()

    return {
        "total_active_agents": total_active,
        "agent_types": {
            "appointment": appointment,
            "emailing": emailing,
            "telephony": telephony
        }
    }


# ---- ACTIVITIES ----
@router.get("/activities")
def get_activity_stats(db: Session = Depends(get_db)):
    messages = (
        db.query(models.AccountChatHistory).count()
        + db.query(models.ContentCreationChatHistory).count()
        + db.query(models.CooChatHistory).count()
        + db.query(models.HrChatHistory).count()
        + db.query(models.SeoChatHistory).count()
    )
    emails = db.query(EmailCampaign).count()
    calls = db.query(CallRecord).count()

    return {
        "daily_messages": messages,
        "daily_emails": emails,
        "daily_calls": calls
    }

# ---- HEALTH ----
@router.get("/health")
def get_health_stats():
    # No health table in your DB
    return {
        "failed_integrations": 0,
        "long_response_delays": 0
    }