from fastapi import FastAPI

from src.config import settings
from src.database.database import init_db

app = FastAPI(
    title="Hospital Bulk Processing System",
    description="API for bulk processing hospital data",
    version="1.0.0",
)


@app.on_event("startup")
async def startup_event():
    """Initialize database on application startup."""
    await init_db()


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Hospital Bulk Processing System",
        "base_url": settings.BASE_URL,
        "database": settings.DATABASE_URL,
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}
