import requests
import pytest

from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.models.auth_login_request import AuthLoginRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.requests.create_user_requester import CreateUserRequester
from src.main.api.requests.login_user_requester import LoginUserRequester
from src.main.api.requests.login_account_requester import CreateAccountRequester
@pytest.mark.api
class TestCreatAccount:
    #Валидные данные авторизации админа
    def test_create_account_valid(self):
        # Использую pydantic модель
        create_user_request = CreateUserRequest(username="Max1", password="Pas!sw05", role="ROLE_USER")
        create_user_response = CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.status_code_200()
        ).post(create_user_request)

        assert create_user_request.username == create_user_response.username
        assert create_user_request.role == create_user_response.role

        # Использование Requester для создания счета
        account_response = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Max1", password="Pas!sw05"),
            response_spec=ResponseSpecs.status_code_201()
        ).post()

        assert account_response.balance == 0

        # Негативный ценарий создания счета ОР 403
        # Использование Requester для создания счета
    def test_create_account_invalid_403(self):
        CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.status_code_403()
        ).post()


















































        # Позитивный сценарий авторизации созданного пользователя USER
        auth_user_request = AuthLoginRequest(username="Max1", password="Pas!sw05")
        auth_user_response = LoginUserRequester(
            request_spec=RequestSpecs.no_auth_headers(),
            response_spec=ResponseSpecs.status_code_200()
        ).post(auth_user_request)
        assert auth_user_response.user.username == auth_user_request.username
        assert auth_user_response.user.role == "ROLE_USER"

        # Позитивный сценарий авторизации созданного пользователя USER
        auth_admin_request = AuthLoginRequest(username="Max1", password="Pas!sw05")
        auth_user_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json=auth_admin_request.model_dump(),
            headers = {
                "accept": "*/*",
                "Content-Type": "application/json",

            }
        )
        assert auth_user_response.status_code == 200
        assert auth_user_response.json()["user"]["username"] == "Max1"
        assert auth_user_response.json()["user"]["role"] == "ROLE_USER"




        token_user = auth_user_response.json().get("token")

        # Позитивный сценарий создания банковского счета
        create_account_user_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "accept": "*/*",
                "Authorization": f"Bearer {token_user}"
            }
        )
        assert create_account_user_response.status_code == 201
        c_a_user_response = CreateAccountResponse(**create_account_user_response.json())
        assert c_a_user_response.balance == 0
        #assert create_account_user_response.json().get("balance") == 0

    # Негативный сценарий создания банковского счета ОР 403
    def test_create_account_invalid(self):
        # Использую pydantic модель
        auth_admin_request = AuthLoginRequest(username="admin", password="123456")
        auth_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json = auth_admin_request.model_dump(),
            headers={
                 "accept": "*/*",
                "Content-Type": "application/json",

            }
        )
        assert auth_admin_response.status_code == 200

        token_admin = auth_admin_response.json().get("token")

        create_account_user_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "accept": "*/*",
                "Authorization": f"Bearer {token_admin}"
            }
        )
        assert create_account_user_response.status_code == 403
