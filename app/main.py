
from fastapi import FastAPI

app = FastAPI(
    title="Evidentrix API",
    description="AI-Powered Document Intelligence Platform",
    version="0.1.0",
)


@app.get("/", tags=["General"])
async def root():
    return {
        "message": "Welcome to Evidentrix API",
        "version": "0.1.0",
        "docs": "/docs",
    }


@app.get("/health", tags=["Health"])
async def health_check():
    return {
        "status": "ok",
        "service": "evidentrix-api",
        "version": "0.1.0",
    }
