# ============================================================
# FoodGorilla Backend — Application/Logic Layer (FastAPI)
# ============================================================
FROM python:3.12-slim

# Keep Python output unbuffered so logs stream to `docker logs` / Jenkins
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Install dependencies first so this layer is cached between code changes
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

# --reload is convenient for development; drop it for production images
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
