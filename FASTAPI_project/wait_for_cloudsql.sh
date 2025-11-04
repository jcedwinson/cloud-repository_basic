#!/bin/bash
set -e

DB_HOST="${DB_HOST:-/cloudsql/project-25d32435-bcaa-4d80-bff:asia-south1:cloud-db}"
DB_PORT="${DB_PORT:-3306}"

echo "Checking Cloud SQL availability at $DB_HOST:$DB_PORT..."

# If DB is not reachable, wait up to ~30 seconds before starting
for i in {1..15}; do
    if nc -z "$DB_HOST" "$DB_PORT" 2>/dev/null; then
        echo "Database reachable!"
        break
    fi
    echo "Waiting for Cloud SQL ($i/15)..."
    sleep 2
done

echo "Starting FastAPI..."
exec uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8080} --workers 3
