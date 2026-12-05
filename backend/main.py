from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="U-TRUST AI",
    description="AI-powered trust, verification, diagnostics and intelligence platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "platform": "U-TRUST AI",
        "status": "operational",
        "message": "Welcome to U-TRUST AI backend"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "U-TRUST AI API"
    }
