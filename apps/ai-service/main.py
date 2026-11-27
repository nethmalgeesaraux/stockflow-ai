
from fastapi import FastAPI

app = FastAPI(
    title="StockFlow AI Service",
    description="AI-powered inventory forecasting and business intelligence service",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to StockFlow AI Service",
        "status": "running",
        "version": "1.0.0"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "stockflow-ai-service"
    }
