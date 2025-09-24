from fastapi import APIRouter

router = APIRouter()

@router.post("")
def start_inspection():
    return {"inspection_id":"stub","status":"started"}

@router.post("/{inspection_id}/analyze")
def analyze(inspection_id: str):
    return {"inspection_id": inspection_id, "findings": []}
