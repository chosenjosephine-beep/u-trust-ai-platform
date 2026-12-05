from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError


from app.api.auth import router as auth_router
from app.api.identity import router as identity_router
from app.api.verification import router as verification_router
from app.db.database import engine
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
app.include_router(identity_router)

app.include_router(verification_router)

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

@app.get("/health/database")
def database_health():

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database connection unavailable"
        )