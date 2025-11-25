from fastapi_mail import ConnectionConfig


# The configuration required for or when setting up FastAPI Mail
# Plans to create multiple Config each serving as fallbacks or for different needs
# Gmail, SendGrid, Outlook, Apple Mail.
email_conf = ConnectionConfig(
    MAIL_USERNAME = "username",
    MAIL_PASSWORD = "**********",
    MAIL_FROM = "test@email.com",
    MAIL_PORT = 587,
    MAIL_SERVER = "mail server",
    MAIL_FROM_NAME="Desired Name",
    MAIL_STARTTLS = True,
    MAIL_SSL_TLS = False,
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = True
)