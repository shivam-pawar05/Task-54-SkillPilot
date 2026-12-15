# Python health checker

The script checks whether it can connect to Oracle and execute a lightweight query.
It can send an email alert when the check fails.

## Install
`python -m pip install -r python/requirements.txt`

## Environment variables
Required:
- `DB_USER`
- `DB_PASSWORD`
- `DB_DSN` (for example `localhost:1521/FREEPDB1`)

Optional email alert settings:
- `SMTP_HOST`
- `SMTP_PORT` (default `587`)
- `SMTP_USER`
- `SMTP_PASSWORD`
- `ALERT_FROM`
- `ALERT_TO` (comma-separated recipients)
- `SMTP_STARTTLS` (default `true`)

Do not commit secrets to Git. Use a secret manager or protected environment variables.

Run:
`python python/health_check.py`
