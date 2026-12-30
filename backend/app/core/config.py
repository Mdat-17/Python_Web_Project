import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://myuser:mypassword@db:5432/mydb",
)
