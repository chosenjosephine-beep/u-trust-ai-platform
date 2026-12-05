from fastapi import FastAPI

app = FastAPI(
    title="U-TRUST AI",
    description="AI-powered Smartphone Trust Intelligence Ecosystem",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "platform": "U-TRUST AI",
        "status": "operational",
        "message": "Welcome to the U-TRUST AI platform"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "U-TRUST AI Backend"
    }
