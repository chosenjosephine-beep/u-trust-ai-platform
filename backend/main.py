from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.auth import router as auth_router

app = FastAPI(
    title="U-TRUST AI",
    description="AI-powered trust and intelligence platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type"],
)

app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "platform": "U-TRUST AI",
        "status": "operational"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "U-TRUST AI API"
    }