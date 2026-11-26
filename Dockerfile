# Use an official lightweight Python base image
FROM python:3.12-slim

# Prevent Python from writing .pyc files and force logs to appear immediately
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Set the working directory inside the container
WORKDIR /app

# Copy only requirements first so Docker caches installed packages across code changes
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application source code into the container
COPY main.py .

# Create and switch to a non-root user as a container security best practice
RUN useradd --create-home --shell /bin/bash appuser
USER appuser

# Document the port that Uvicorn listens on inside the container
EXPOSE 8000

# Run FastAPI in production mode using Uvicorn (no auto-reload)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
