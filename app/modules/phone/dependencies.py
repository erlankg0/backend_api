from app.shared import service_provider

from .service import PhoneService

get_phone_service = service_provider(PhoneService)
