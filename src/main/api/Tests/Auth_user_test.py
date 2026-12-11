import requests
import pytest

from src.main.api.models.auth_login_response import AuthLoginResponse
from src.main.api.models.auth_login_request import AuthLoginRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_response import CreateUserResponse


@pytest.mark.api
class TestAuthUser:
    #Валидные данные авторизации админа
    def test_auth_user_valid(self):
        #Использую pydantic модель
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


        token = auth_admin_response.json().get("token")

        # Позитивный сценарий создания USER

        create_user_request = CreateUserRequest(username="Max1", password="Pas!sw05",role="ROLE_USER")
        create_user_response = requests.post(
            url = "http://localhost:4111/api/admin/create",
            json = create_user_request.model_dump(),
            headers = {
                "accept": "*/*",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )

        assert create_user_response.status_code == 200
        create_user_response = CreateUserResponse(**create_user_response.json())
        assert create_user_response.username == create_user_request.username
        assert create_user_response.role == create_user_request.role

        #assert create_user_response.json().get("username") == "Max1"
        #assert create_user_response.json().get("role") == "ROLE_USER"



        #Позитивный сценарий авторизации созданного пользователя USER
        auth_user_request = AuthLoginRequest(username="Max1", password="Pas!sw05")
        auth_user_response = requests.post(
            url = "http://localhost:4111/api/auth/token/login",
            json = auth_user_request.model_dump(),
            headers = {
                "accept": "*/*",
                "Content-Type": "application/json",

            }
        )
        assert auth_user_response.status_code == 200
        auth_user_response = AuthLoginResponse(**auth_user_response.json())
        assert auth_user_response.user.username == auth_user_request.username
        assert auth_user_response.user.role == "ROLE_USER"



        #assert auth_user_response.json()["user"]["username"] == "Max1"
        #assert auth_user_response.json()["user"]["role"] == "ROLE_USER"



    # Негативный сценарий авторизации созданного пользователя USER ОР-401
    def test_auth_user_invalid(self):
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


        token = auth_admin_response.json().get("token")

        # Позитивный сценарий создания USER
        create_user_request = CreateUserRequest(username="Max1", password="Pas!sw05", role="ROLE_USER")
        create_user_response = requests.post(
            url = "http://localhost:4111/api/admin/create",
            json = create_user_request.model_dump(),
            headers = {
                "accept": "*/*",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )

        assert create_user_response.status_code == 200
        create_user_response = CreateUserResponse(**create_user_response.json())
        assert create_user_response.username == create_user_request.username
        assert create_user_response.role == create_user_request.role

        # Негатвный сценарий авторизации пользователя ОР 401
        auth_user_request = AuthLoginRequest(username="Max1", password="Pas!sw06")
        auth_user_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json = auth_user_request.model_dump(),
            headers={
                "accept": "*/*",
                "Content-Type": "application/json",

            }
        )
        assert auth_user_response.status_code == 401

