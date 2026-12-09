from app.shared import service_provider
from .service import RequestService

get_request_service = service_provider(RequestService)
