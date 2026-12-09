from app.shared import service_provider
from .service import HotelService

get_hotel_service = service_provider(HotelService)
