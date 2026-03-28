from fastapi import FastAPI
from app.api import incident

app = FastAPI(title = 'AI Incident Auto-Resolution System')

app.include_router(incident.router, prefix="/api")

@app.get("/")
def health_check():
    return {"status" : "running"}