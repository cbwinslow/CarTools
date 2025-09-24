from fastapi import APIRouter
from pydantic import BaseModel
import tempfile, os
from app.services.report import build_condition_report
from app.services.storage import s3, S3_BUCKET_REPORTS

router = APIRouter()
class ReportReq(BaseModel):
    vin: str
    findings: list[dict] = []
    key: str | None = None

@router.post("")
async def generate(req: ReportReq):
    key = req.key or f"reports/{req.vin}.pdf"
    with tempfile.TemporaryDirectory() as td:
        p = os.path.join(td,"report.pdf")
        build_condition_report(req.vin, req.findings, p)
        with open(p,"rb") as fh:
            s3.upload_fileobj(fh, S3_BUCKET_REPORTS, key)
    return {"report_key": key}
