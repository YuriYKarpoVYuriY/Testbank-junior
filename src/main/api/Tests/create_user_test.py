import pytest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.requests.create_user_requester import CreateUserRequester
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs


@pytest.mark.api
class TestCreateUser:
    def test_creat_user_valid(self, api_manager):
        # Позитивный сценарий создания USER
        create_user_request = CreateUserRequest(username="Max3", password="Pas!sw05", role="ROLE_USER")
        response = api_manager.admin_steps.create_user(create_user_request)

        assert create_user_request.username == response.username
        assert create_user_request.role ==  response.role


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
    def test_creat_user_invalid_400(self, username, password, api_manager):
        create_user_request = CreateUserRequest(username=username, password=password, role="ROLE_USER")
        api_manager.admin_steps.create_user_invalid_400(create_user_request)





    # Негативная проверка создания пользователя - отсутствие токена ОР 401
    def test_creat_user_invalid_token(self, api_manager):
        create_user_request = CreateUserRequest(username="Max1", password="Pas!sw05", role="ROLE_USER")
        api_manager.admin_steps.create_user_invalid_401(create_user_request)


