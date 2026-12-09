from app.shared import service_provider
from .service import OperatorService

get_operator_service = service_provider(OperatorService)
