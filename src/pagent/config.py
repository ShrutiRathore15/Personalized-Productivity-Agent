from __future__ import annotations
import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    db_path: str = os.getenv("PAGENT_DB_PATH", "data/tasks.db")
    drafts_dir: str = os.getenv("PAGENT_DRAFTS_DIR", "drafts")
    smtp_host: str | None = os.getenv("SMTP_HOST")
    smtp_port: int | None = int(os.getenv("SMTP_PORT")) if os.getenv("SMTP_PORT") else None
    smtp_username: str | None = os.getenv("SMTP_USERNAME")
    smtp_password: str | None = os.getenv("SMTP_PASSWORD")
    sender_email: str | None = os.getenv("SENDER_EMAIL")

settings = Settings()
