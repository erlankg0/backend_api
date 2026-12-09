from app.shared import service_provider
from .service import AgencyService

get_agency_service = service_provider(AgencyService)
