
import pytest

from src.main.api.classes import api_manager
from src.main.api.models.auth_login_request import AuthLoginRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.requests.create_user_requester import CreateUserRequester


from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.requests.login_user_requester import LoginUserRequester
@pytest.mark.api
class TestAuthAdmin:
    #Валидные данные
    def test_auth_admin_valid(self, api_manager):
        auth_admin_request = AuthLoginRequest(username="admin", password="123456")
        response = api_manager.admin_steps.login_user(auth_admin_request)

        assert auth_admin_request.username == response.user.username
        assert response.user.role == "ROLE_ADMIN"



    # Не валидные данные логина и пароля ОР - 400
    @pytest.mark.parametrize(
        "username,password",
        [
            ("", "123456"),
            ("admin", ""),
        ]
        )
    def test_auth_admin_invalid_400(self, username, password, api_manager):
        auth_admin_request = AuthLoginRequest(username=username, password=password)
        api_manager.admin_steps.login_user_invalid_400(auth_admin_request)



    # НЕверные данные логина или пароля ОР - 401
    @pytest.mark.parametrize(
        "username,password",
        [
            ("qwerty", "123456"),
            ("admin", "qwerty"),
        ]
        )
    def test_auth_admin_invalid_401(self, username, password, api_manager):
        auth_admin_request = AuthLoginRequest(username=username, password=password)
        api_manager.admin_steps.login_user_invalid_401(auth_admin_request)


    #Проверка валидности авторизации User
    #Валидные данные авторизации админа
    def test_auth_user_valid(self,api_manager, create_user_request):
        #Использую pydantic модель
        # Позитивный сценарий создания USER
        response = api_manager.admin_steps.login_user(create_user_request)



        assert create_user_request.username == response.user.username
        assert create_user_request.role == response.user.role


    # Негативный сценарий авторизации созданного пользователя USER ОР-401
    def test_auth_user_invalid_401(self,api_manager, create_user_request):
        auth_admin_request = AuthLoginRequest(username="Max2", password="Pas!sw06")

        api_manager.admin_steps.login_user_invalid_401(auth_admin_request)