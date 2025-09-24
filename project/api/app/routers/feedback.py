from fastapi import APIRouter

router = APIRouter()

@router.post("")
def submit_feedback(event: dict):
    return {"status":"received","event":event}
