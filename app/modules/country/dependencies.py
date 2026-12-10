from app.shared import service_provider
from .service import CountryService

get_service = service_provider(CountryService)
