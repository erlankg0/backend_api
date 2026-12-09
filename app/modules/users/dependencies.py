from app.shared import service_provider
from app.modules.users.service import UserService

get_user_service = service_provider(UserService)
