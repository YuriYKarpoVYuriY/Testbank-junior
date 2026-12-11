import pytest
import requests


from src.main.api.models.auth_login_request import AuthLoginRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_response import CreateUserResponse


@pytest.mark.api
class TestCreateUser:
    def test_creat_user_valid(self):
        auth_admin_request = AuthLoginRequest(username="admin", password="123456")

        auth_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json=auth_admin_request.model_dump(),
            headers={
                "accept": "*/*",
                "Content-Type": "application/json",

            }
        )
        assert auth_admin_response.status_code == 200

        token = auth_admin_response.json().get("token")

        # Позитивный сценарий создания USER
        create_user_request = CreateUserRequest(username="Max1", password="Pas!sw05", role="ROLE_USER")
        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json=create_user_request.model_dump(),
            headers = {
                "accept": "*/*",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )

        assert create_user_response.status_code == 200
        c_r_response = CreateUserResponse(**create_user_response.json())
        assert create_user_request.username == c_r_response.username
        assert c_r_response.role == create_user_request.role


    @pytest.mark.parametrize(
        "username,password",
        [
            ("Юрий", "Pas!sw05"), # Кириллица в логине
            ("MA", "Pas!sw05"),   # Меньше трех знаков в логине
            ("qwertyuiopasdfgh", "Pas!sw05"), # Больше 5ти знаков в логине
            ("*&^*№", "Pas!sw05"), # Спец. символы в логине
            ("Max1111", "Юрий1@"),  # Кириллица в пароле
            ("Max1111", "Wqert1@"),  # Меньше 8ми символов в пароле
            ("Max1111", "qwertyqwerty1@"),  # Все маленькие буквы в пароле
            ("Max1111", "QWERTYQWERTY1@"),  # Все заглавные буквы в пароле
            ("Max1111", "Qwertyqwerty@"),  # Минимум одна цифра в пароле
            ("Max1111", "Qwertyqwerty1")  # Минимум один спец. символ в пароле
        ]
    )
    #  Создание пользователя негативные сценарии проверки Логина и Пароля
    def test_creat_user_invalid(self, username, password):
        auth_admin_request = AuthLoginRequest(username="admin", password="123456")
        auth_admin_response = requests.post(

            url="http://localhost:4111/api/auth/token/login",
            json= auth_admin_request.model_dump(),
            headers={
                "accept": "*/*",
                "Content-Type": "application/json",
            }
        )
        assert auth_admin_response.status_code == 200

        token = auth_admin_response.json().get("token")

        create_user_request = AuthLoginRequest(username=username, password=password)
        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json=create_user_request.model_dump(),
            headers={
                "accept": "*/*",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )

        assert create_user_response.status_code == 400



    # Негативная проверка создания пользователя - отсутствие токена ОР 401
    def test_creat_user_invalid_token(self):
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

        token = auth_admin_response.json().get("token")
        create_user_request = AuthLoginRequest(username="admin", password="123456")

        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json=create_user_request.model_dump(),
            headers={
                "accept": "*/*",
                "Content-Type": "application/json",
                "Authorization": f"Bearer"
            }
        )

        assert create_user_response.status_code == 401
