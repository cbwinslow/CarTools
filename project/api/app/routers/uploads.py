from fastapi import APIRouter
from pydantic import BaseModel
from app.services.storage import presign_put

router = APIRouter()

class PresignReq(BaseModel):
    key: str
    bucket: str = "images"
    minutes: int = 10

@router.post("/presign")
def presign(req: PresignReq):
    return {"url": presign_put(req.key, req.bucket, req.minutes)}
