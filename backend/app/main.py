
from fastapi import FastAPI

app = FastAPI(
    title="Railway Project API",
    description="Backend API for railway information and live train data.",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Railway Project API is running!"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
