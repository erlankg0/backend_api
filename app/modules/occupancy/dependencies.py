from app.shared import service_provider
from .service import OccupancyService

get_service = service_provider(OccupancyService)
