import requests
import pytest
from src.main.api.models.auth_login_request import AuthLoginRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.auth_login_response import AuthLoginResponse
from src.main.api.models.create_account_response import CreateAccountResponse

@pytest.mark.api
class TestCreatAccount:
    #Валидные данные авторизации админа
    def test_create_account_valid(self):
        # Использую pydantic модель
        auth_admin_request = AuthLoginRequest(username="admin", password="123456")
        auth_admin_response = requests.post(
            url = "http://localhost:4111/api/auth/token/login",
            json = auth_admin_request.model_dump(),
            headers = {
                "accept": "*/*",
                "Content-Type": "application/json",

            }
        )
        assert auth_admin_response.status_code == 200
        auth_login_response = AuthLoginResponse(**auth_admin_response.json())
        assert auth_admin_request.username == auth_login_response.user.username
        assert auth_login_response.user.role == "ROLE_ADMIN"


        token_admin = auth_admin_response.json().get("token")

        # Позитивный сценарий создания USER
        create_user_request = CreateUserRequest(username="Max1", password="Pas!sw05", role="ROLE_USER")
        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json=create_user_request.model_dump(),
            headers = {
                "accept": "*/*",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token_admin}"
            }
        )

        assert create_user_response.status_code == 200
        c_r_response = CreateUserResponse(**create_user_response.json())
        assert create_user_request.username == c_r_response.username
        assert c_r_response.role == create_user_request.role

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
11