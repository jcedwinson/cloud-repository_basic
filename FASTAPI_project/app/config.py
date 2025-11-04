import os

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")
INSTANCE_CONNECTION_NAME = os.getenv("INSTANCE_CONNECTION_NAME")

# Build SQLAlchemy-compatible connection URL for Cloud SQL
DB_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@/{DB_NAME}"
    f"?unix_socket=/cloudsql/{INSTANCE_CONNECTION_NAME}"
)

