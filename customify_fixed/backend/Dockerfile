FROM python:3.11-slim
WORKDIR /app

# Install system dependencies for Pillow
RUN apt-get update && apt-get install -y --no-install-recommends \
    libjpeg-dev libpng-dev libwebp-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN mkdir -p uploads outputs

EXPOSE 8000
# Fix: removed --reload flag for production (it's a dev-only option)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
