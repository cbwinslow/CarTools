# File: app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import health, vin, inspections, feedback

app = FastAPI(title="AutoInspect API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"]
)

app.include_router(health.router, prefix="/api/v1/health", tags=["health"])
app.include_router(vin.router, prefix="/api/v1/vin", tags=["vin"])
app.include_router(inspections.router, prefix="/api/v1/inspections", tags=["inspections"])
app.include_router(feedback.router, prefix="/api/v1/feedback", tags=["feedback"])
