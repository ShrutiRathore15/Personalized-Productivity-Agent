from __future__ import annotations
import os, smtplib
from email.message import EmailMessage
from datetime import datetime
from pathlib import Path
from typing import Optional

from .config import settings

TEMPLATE = """Subject: {subject}

Hi {recipient_name},

{body}

Best,
{sender_name}
"""

def draft_email(
    to: str,
    subject: str,
    context: str,
    sender_name: str = "Your Name",
    recipient_name: str = "there",
    drafts_dir: Optional[str] = None,
) -> str:
    body = f"""{context}

Action items:
- ...

Let me know if you need anything else."""
    content = TEMPLATE.format(subject=subject, recipient_name=recipient_name, body=body, sender_name=sender_name)
    out_dir = Path(drafts_dir or settings.drafts_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    fname = out_dir / f"draft_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    fname.write_text(content, encoding="utf-8")
    return str(fname)

def send_via_smtp(to: str, subject: str, body: str) -> None:
    if not (settings.smtp_host and settings.smtp_port and settings.smtp_username and settings.smtp_password and settings.sender_email):
        raise RuntimeError("SMTP env vars not configured. See .env.example")
    msg = EmailMessage()
    msg["From"] = settings.sender_email
    msg["To"] = to
    msg["Subject"] = subject
    msg.set_content(body)
    with smtplib.SMTP(settings.smtp_host, settings.smtp_port) as server:
        server.starttls()
        server.login(settings.smtp_username, settings.smtp_password)
        server.send_message(msg)
