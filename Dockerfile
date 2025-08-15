
# Simple Cloud Run container for Flask + Vision API
FROM python:3.12-slim

# Avoid writing .pyc files and enable unbuffered logs
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Cloud Run listens on $PORT; default to 8080 locally
ENV PORT=8080
CMD ["gunicorn", "-w", "2", "-b", ":8080", "app:app"]
