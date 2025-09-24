from fastapi import APIRouter
from pydantic import BaseModel
from app.services.inference import mock_findings
router=APIRouter()
class AnalyzeReq(BaseModel):
    inspection_id: str
    photos: list[str]
@router.post("")
def analyze(req: AnalyzeReq):
    findings=[]; 
    for pid in req.photos:
        findings+=mock_findings(pid, req.inspection_id)
    return {"inspection_id": req.inspection_id, "findings": findings}
