from fastapi import APIRouter

router = APIRouter()

@router.post("/incident")
def create_incident():
    return {
        "message" : "Incident created successfully",
        "status" : "pending"
    }
