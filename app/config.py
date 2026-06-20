import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://qa_admin:qa_password@localhost:5432/qa_validator_db")
