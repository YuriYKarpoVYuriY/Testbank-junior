
import pytest
from src.main.api.models.auth_login_request import AuthLoginRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.requests.create_user_requester import CreateUserRequester
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.requests.login_user_requester import LoginUserRequester
@pytest.mark.api
class TestAuthAdmin:
    #Валидные данные
    def test_auth_admin_valid(self):
        auth_admin_request = AuthLoginRequest(username="admin", password="123456")
        auth_admin_response = LoginUserRequester(
            request_spec=RequestSpecs.no_auth_headers(),
            response_spec=ResponseSpecs.status_code_200()
        ).post(auth_admin_request)

        assert auth_admin_request.username == auth_admin_response.user.username
        assert auth_admin_response.user.role == "ROLE_ADMIN"



    # Не валидные данные логина и пароля ОР - 400
    @pytest.mark.parametrize(
        "username,password",
        [
            ("", "123456"),
            ("admin", ""),
        ]
        )
    def test_auth_admin_invalid_400(self, username, password):
        auth_admin_request = AuthLoginRequest(username=username, password=password)
        LoginUserRequester(
            request_spec=RequestSpecs.no_auth_headers(),
            response_spec=ResponseSpecs.status_code_400()
        ).post(auth_admin_request)



    # НЕверные данные логина или пароля ОР - 401
    @pytest.mark.parametrize(
        "username,password",
        [
            ("qwerty", "123456"),
            ("admin", "qwerty"),
        ]
        )
    def test_auth_admin_invalid_401(self, username, password):
        auth_admin_request = AuthLoginRequest(username=username, password=password)
        LoginUserRequester(
            request_spec=RequestSpecs.no_auth_headers(),
            response_spec=ResponseSpecs.status_code_401()
        ).post(auth_admin_request)


    #Проверка валидности авторизации User
    #Валидные данные авторизации админа
    def test_auth_user_valid(self):
        #Использую pydantic модель
        # Позитивный сценарий создания USER

        create_user_request = CreateUserRequest(username="Max1", password="Pas!sw05", role="ROLE_USER")
        create_user_response = CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.status_code_200()
        ).post(create_user_request)

        assert create_user_request.username == create_user_response.username
        assert create_user_request.role == create_user_response.role


        assert create_user_response.username == create_user_request.username
        assert create_user_response.role == create_user_request.role



        #Позитивный сценарий авторизации созданного пользователя USER
        auth_user_request = AuthLoginRequest(username="Max1", password="Pas!sw05")
        auth_user_response = LoginUserRequester(
            request_spec=RequestSpecs.no_auth_headers(),
            response_spec=ResponseSpecs.status_code_200()
        ).post(auth_user_request)
        assert auth_user_response.user.username == auth_user_request.username
        assert auth_user_response.user.role == "ROLE_USER"



    # Негативный сценарий авторизации созданного пользователя USER ОР-401
    def test_auth_user_invalid_401(self):
        # Позитивный сценарий создания USER

        create_user_request = CreateUserRequest(username="Max1", password="Pas!sw05", role="ROLE_USER")
        create_user_response = CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.status_code_200()
        ).post(create_user_request)

        assert create_user_request.username == create_user_response.username
        assert create_user_request.role == create_user_response.role

        assert create_user_response.username == create_user_request.username
        assert create_user_response.role == create_user_request.role

        # Негативный сценарий авторизации созданного пользователя USER ОР-401
        auth_user_request = AuthLoginRequest(username="Max1", password="Pas!sw06")
        LoginUserRequester(
            request_spec=RequestSpecs.no_auth_headers(),
            response_spec=ResponseSpecs.status_code_401()
        ).post(auth_user_request)
