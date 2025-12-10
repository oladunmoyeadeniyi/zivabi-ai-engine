# Ziva BI - AI Engine Dockerfile
# ------------------------------
# This container image runs the Python FastAPI AI engine.

FROM python:3.11-slim

# Ensure stdout/stderr are not buffered (useful for logging on Render).
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies first (better Docker layer caching).
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code.
COPY app ./app

# Expose default port used by uvicorn.
EXPOSE 8000

# Start the FastAPI app via uvicorn.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
