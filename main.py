from fastapi import FastAPI
from agents import agents
from ai_brain import ai_brain
from billing import billing
from logs import logs
from homestats import homestats
from database import engine, Base
from users import user

# Create all tables (only if models.py Base is correct; for PostgreSQL dump, tables already exist)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Backend")

# Register routes
app.include_router(agents.router)
app.include_router(ai_brain.router)
app.include_router(billing.router)
app.include_router(homestats.router)
app.include_router(logs.router)
app.include_router(user.router)

@app.get("/")
def root():
    return {"message": "Backend API is running"}
