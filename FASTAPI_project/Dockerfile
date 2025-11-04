# Base image
FROM python:3.11-slim

# Environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PORT=8080

# Set working directory
WORKDIR /app

# Install system dependencies for MySQL client & Cloud SQL
RUN apt-get update && apt-get install -y \
    gcc \
    default-libmysqlclient-dev \
    pkg-config \
    netcat-traditional \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Copy and set permissions for wait script
COPY wait_for_cloudsql.sh /app/wait_for_cloudsql.sh
RUN chmod +x /app/wait_for_cloudsql.sh

# Expose the Cloud Run port
EXPOSE 8080


CMD ["./wait_for_cloudsql.sh"]

