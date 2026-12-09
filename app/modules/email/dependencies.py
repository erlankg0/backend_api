from app.shared import service_provider
from .service import EmailService

get_email_service = service_provider(EmailService)
