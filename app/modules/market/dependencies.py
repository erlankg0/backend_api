from app.shared import service_provider
from .service import MarketService

get_service = service_provider(MarketService)
