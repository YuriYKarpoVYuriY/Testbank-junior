import requests
import pytest
from src.main.api.models.auth_login_request import AuthLoginRequest
from src.main.api.models.auth_login_response import AuthLoginResponse
@pytest.mark.api
class TestAuthAdmin:
    #Валидные данные
    def test_auth_admin_valid(self):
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

        #assert auth_admin_response.json()["user"]["username"] == "admin"
        #assert auth_admin_response.json()["user"]["role"] == "ROLE_ADMIN"

    # Не валидные данные логина и пароля ОР - 400
    @pytest.mark.parametrize(
        "username,password",
        [
            ("", "123456"),
            ("admin", ""),
        ]
        )
    def test_auth_admin_invalid(self, username, password):
        auth_admin_request = AuthLoginRequest(username=username, password=password)
        auth_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json=auth_admin_request.model_dump(),
            headers={
                "accept": "*/*",
                "Content-Type": "application/json",

            }
        )
        assert auth_admin_response.status_code == 400

    # НЕверные данные логина или пароля ОР - 401
    @pytest.mark.parametrize(
        "username,password",
        [
            ("qwerty", "123456"),
            ("admin", "qwerty"),
        ]
        )
    def test_auth_admin_invalid(self, username, password):
        auth_admin_request = AuthLoginRequest(username=username, password=password)
        auth_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json=auth_admin_request.model_dump(),
            headers={
                "accept": "*/*",
                "Content-Type": "application/json",

            }
        )
        assert auth_admin_response.status_code == 401