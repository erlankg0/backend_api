from app.shared import service_provider
from .service import AmenityService

get_amenity_service = service_provider(AmenityService)
