"""Basic Oracle connectivity health check with optional email alerting."""
import os
import sys
import smtplib
from email.message import EmailMessage

try:
    import oracledb
except ImportError:
    print("Missing dependency. Install with: python -m pip install -r python/requirements.txt")
    raise

def send_alert(subject: str, body: str) -> None:
    host = os.getenv("SMTP_HOST")
    sender = os.getenv("ALERT_FROM")
    recipients = [x.strip() for x in os.getenv("ALERT_TO", "").split(",") if x.strip()]
    if not all([host, sender, recipients]):
        print("Email alert not sent: SMTP_HOST, ALERT_FROM, and ALERT_TO must be configured.")
        return

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = ", ".join(recipients)
    msg.set_content(body)

    port = int(os.getenv("SMTP_PORT", "587"))
    with smtplib.SMTP(host, port, timeout=15) as smtp:
        if os.getenv("SMTP_STARTTLS", "true").lower() == "true":
            smtp.starttls()
        user = os.getenv("SMTP_USER")
        password = os.getenv("SMTP_PASSWORD")
        if user and password:
            smtp.login(user, password)
        smtp.send_message(msg)

def main() -> int:
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    dsn = os.getenv("DB_DSN")
    if not all([user, password, dsn]):
        print("Set DB_USER, DB_PASSWORD, and DB_DSN environment variables.")
        return 2

    try:
        with oracledb.connect(user=user, password=password, dsn=dsn) as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1 FROM dual")
                result = cursor.fetchone()
                if not result or result[0] != 1:
                    raise RuntimeError("Unexpected response from database.")
        print("HEALTHY: Oracle connection and test query succeeded.")
        return 0
    except Exception as exc:
        message = f"Oracle health check failed: {type(exc).__name__}: {exc}"
        print(message, file=sys.stderr)
        try:
            send_alert("Oracle database health check FAILED", message)
        except Exception as mail_exc:
            print(f"Email alert failed: {mail_exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
