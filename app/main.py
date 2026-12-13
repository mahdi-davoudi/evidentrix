
from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.core.database import engine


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


@app.get("/health/database", tags=["Health"])
async def database_health():
    try:
        async with engine.connect() as connection:
            result = await connection.execute(
                text(
                    "SELECT extversion "
                    "FROM pg_extension "
                    "WHERE extname = 'vector'"
                )
            )

            vector_version = result.scalar_one_or_none()

            if vector_version is None:
                raise HTTPException(
                    status_code=503,
                    detail="pgvector extension is not enabled",
                )

    except SQLAlchemyError as exc:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed",
        ) from exc

    return {
        "status": "ok",
        "database": "connected",
        "postgresql": "connected",
        "pgvector": {
            "enabled": True,
            "version": vector_version,
        },
    }
