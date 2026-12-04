import requests
import pytest
from src.main.api.models.auth_login_request import AuthLoginRequest
from src.main.api.models.create_user_request import CreateUserRequest

@pytest.mark.api
class TestRepayCredit:
    #Валидные данные авторизации админа
    def test_repay_credit_valid(self):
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


        token = auth_admin_response.json().get("token")

        # Позитивный сценарий создания USER
        create_user_request = CreateUserRequest(username="Max1", password="Pas!sw05", role="ROLE_CREDIT_SECRET")
        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json=create_user_request.model_dump(),
            headers={
                "accept": "*/*",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )

        assert create_user_response.status_code == 200
        assert create_user_response.json().get("username") == "Max1"
        assert create_user_response.json().get("role") == "ROLE_CREDIT_SECRET"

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
        token_user = auth_user_response.json().get("token")

        # Позитивный сценарий создания банковского счета
        create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "accept": "*/*",
                "Authorization": f"Bearer {token_user}"
            }
        )
        assert create_account_response.status_code == 201
        id = create_account_response.json().get("id")  # получение Id банковского счета

        # Позитивный сценарий получения кредита
        credit_response = requests.post(
            url="http://localhost:4111/api/credit/request",
            json={
                "accountId": id,
                "amount": 5000,
                "termMonths": 12
            },
            headers={
                "accept": "*/*",
                "Authorization": f"Bearer {token_user}",
                "Content-Type": "application/json"
            }
        )
        assert credit_response.status_code == 201

        credit_id = credit_response.json().get("creditId")  # получение Id кредита

        # Позитивный сценарий погашения кредита
        repay_credit_response = requests.post(
            url="http://localhost:4111/api/credit/repay",
            json={
                "creditId": credit_id,
                "accountId": id,
                "amount": 5000,
            },
            headers={
                "accept": "*/*",
                "Authorization": f"Bearer {token_user}",
                "Content-Type": "application/json"
            }
        )

        assert repay_credit_response.status_code == 200

        assert repay_credit_response.json().get("amountDeposited") == 5000

# Негативная проверка
    def test_repay_credit_invalid(self):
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

        token = auth_admin_response.json().get("token")

        # Позитивный сценарий создания USER
        create_user_request = CreateUserRequest(username="Max1", password="Pas!sw05", role="ROLE_CREDIT_SECRET")
        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json=create_user_request.model_dump(),
            headers={
                "accept": "*/*",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )

        assert create_user_response.status_code == 200
        assert create_user_response.json().get("username") == "Max1"
        assert create_user_response.json().get("role") == "ROLE_CREDIT_SECRET"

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
        token_user = auth_user_response.json().get("token")

        # Позитивный сценарий создания банковского счета
        create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "accept": "*/*",
                "Authorization": f"Bearer {token_user}"
            }
        )
        assert create_account_response.status_code == 201
        id = create_account_response.json().get("id")  # получение Id банковского счета

        # Позитивный сценарий получения кредита
        credit_response = requests.post(
            url="http://localhost:4111/api/credit/request",
            json={
                "accountId": id,
                "amount": 5000,
                "termMonths": 12
            },
            headers={
                "accept": "*/*",
                "Authorization": f"Bearer {token_user}",
                "Content-Type": "application/json"
            }
        )
        assert credit_response.status_code == 201

        credit_id = credit_response.json().get("creditId")  # получение Id кредита

        # НЕгативный сценарий погашения кредита (Недостаточно средств для погашения ОР 422)
        repay_credit_response = requests.post(
            url="http://localhost:4111/api/credit/repay",
            json={
                "creditId": credit_id,
                "accountId": id,
                "amount": 4999
            },
            headers={
                "accept": "*/*",
                "Authorization": f"Bearer {token_user}",
                "Content-Type": "application/json"
            }
        )

        assert repay_credit_response.status_code == 422



tbss5
yhndtyj
sef
sc


