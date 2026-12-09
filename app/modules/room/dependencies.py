from app.shared import service_provider
from .service import RoomService

get_room_service = service_provider(RoomService)
