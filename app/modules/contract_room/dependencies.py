from app.shared import service_provider
from .service import ContractRoomService

get_service = service_provider(ContractRoomService)
