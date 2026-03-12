FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Build frontend (optional, if we want to build inside docker)
# For now assume frontend is pre-built in webapp/dist or we just copy it.
# Ideally we use multi-stage build but for simplicity let's stick to python.

CMD ["python", "main.py"]
