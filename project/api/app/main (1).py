from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import uploads, reports, inference, valuation
app = FastAPI(title="AutoInspect API", version="0.2.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.include_router(uploads.router, prefix="/api/v1/uploads", tags=["uploads"])
app.include_router(reports.router, prefix="/api/v1/reports", tags=["reports"])
app.include_router(inference.router, prefix="/api/v1/inference", tags=["inference"])
app.include_router(valuation.router, prefix="/api/v1/valuation", tags=["valuation"])
