from agency_swarm.tools import BaseTool
from pydantic import Field
from typing import List, Optional
import os
from dotenv import load_dotenv
import smtplib
from email.message import EmailMessage

load_dotenv()


class EmailItinerary(BaseTool):
    """
    Send an email with optional attachments using SMTP settings from environment.
    """

    to_email: str = Field(..., description="Recipient email address")
    subject: str = Field(..., description="Email subject")
    body: str = Field(..., description="Email body (plain text)")
    attachments: Optional[List[str]] = Field(default=None, description="List of file paths to attach")

    def run(self) -> str:
        host = os.getenv("SMTP_HOST")
        port = int(os.getenv("SMTP_PORT", "587"))
        user = os.getenv("SMTP_USER")
        password = os.getenv("SMTP_PASS")
        from_email = os.getenv("SMTP_FROM") or user

        if not host or not user or not password or not from_email:
            raise ValueError("SMTP configuration incomplete: ensure SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, SMTP_FROM are set")

        msg = EmailMessage()
        msg["From"] = from_email
        msg["To"] = self.to_email
        msg["Subject"] = self.subject
        msg.set_content(self.body)

        # Attach files
        for path in self.attachments or []:
            if not os.path.exists(path):
                raise FileNotFoundError(f"Attachment not found: {path}")
            with open(path, "rb") as f:
                data = f.read()
            filename = os.path.basename(path)
            msg.add_attachment(data, maintype="application", subtype="octet-stream", filename=filename)

        with smtplib.SMTP(host, port) as server:
            server.starttls()
            server.login(user, password)
            response = server.send_message(msg)

        return str(response)


if __name__ == "__main__":
    tool = EmailItinerary(to_email="test@example.com", subject="Test", body="Hello from City Guides")
    print(tool.run())

