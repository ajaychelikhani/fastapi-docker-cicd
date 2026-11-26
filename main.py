"""Minimal FastAPI service used to demonstrate Dockerization and CI/CD."""

from datetime import datetime, timezone
from fastapi import FastAPI

# Create the FastAPI application instance with basic metadata for /docs.
app = FastAPI(
    title="FastAPI Docker CI/CD Pipeline",
    description="A beginner-friendly REST API containerized with Docker and deployed to AWS EC2.",
    version="1.0.0",
)

# In-memory sample dataset so the /data endpoint works without an external database.
SAMPLE_SERVICES = [
    {"id": 1, "name": "FastAPI", "role": "Web API framework", "port": 8000},
    {"id": 2, "name": "Docker", "role": "Application containerization", "port": 80},
    {"id": 3, "name": "GitHub Actions", "role": "CI/CD automation", "port": None},
    {"id": 4, "name": "AWS EC2", "role": "Cloud virtual server", "port": 22},
]


@app.get("/")
def read_root():
    """Root endpoint returning a welcome message and available API routes."""
    return {
        "project": "FastAPI Docker CI/CD Pipeline",
        "message": "Hello! The FastAPI service is running.",
        "endpoints": {
            "health": "/health",
            "data": "/data",
            "docs": "/docs",
        },
    }


@app.get("/health")
def health_check():
    """Health check endpoint used to verify that the container is alive and responding."""
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/data")
def get_sample_data():
    """Return sample DevOps stack records as JSON."""
    return {
        "count": len(SAMPLE_SERVICES),
        "items": SAMPLE_SERVICES,
    }
