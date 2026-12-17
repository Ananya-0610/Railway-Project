
from fastapi import FastAPI
from app.routes.trains import router as train_router

app = FastAPI(
    title="Railway Project API",
    description="Backend API for railway information and live train data.",
    version="1.0.0"
)

app.include_router(train_router)

@app.get("/")
def home():
    return {"message": "Railway Project API is running!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
