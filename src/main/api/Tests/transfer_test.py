
import requests
import pytest
from src.main.api.models.auth_login_request import AuthLoginRequest

@pytest.mark.api
class TestTransfer:
    #Валидные данные авторизации админа
    def test_transfer_valid(self):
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

        # Позитивный сценарий создания USER
        auth_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "admin",
                "password": "123456"
            },
            headers={
                "accept": "*/*",
                "Content-Type": "application/json",

            }
        )
        assert auth_admin_response.status_code == 200

        token = auth_admin_response.json().get("token")

        # Позитивный сценарий создания USER
        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json={
                "username": "Max1",
                "password": "Pas!sw05",
                "role": "ROLE_USER"

            },
            headers={
                "accept": "*/*",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )

        assert create_user_response.status_code == 200
        assert create_user_response.json().get("username") == "Max1"
        assert create_user_response.json().get("role") == "ROLE_USER"

        #Позитивный сценарий авторизации созданного пользователя USER
        auth_user_response = requests.post(
            url = "http://localhost:4111/api/auth/token/login",
            json = {
                "username": "Max1",
                "password": "Pas!sw05"
            },
            headers = {
                "accept": "*/*",
                "Content-Type": "application/json",

            }
        )
        assert auth_user_response.status_code == 200
        token_user = auth_user_response.json().get("token")

        # Позитивный сценарий создания банковского счета #1
        create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "accept": "*/*",
                "Authorization": f"Bearer {token_user}"
            }
        )
        assert create_account_response.status_code == 201

        id_1 = create_account_response.json().get("id")

        # Позитивный сценарий пополнения счета
        deposit_account_response = requests.post(
            url="http://localhost:4111/api/account/deposit",
            json={
                "accountId": id_1,
                "amount": 1000
            },
            headers={
                "Content-Type": "application/json",
                "accept": "application/json",
                "Authorization": f"Bearer {token_user}",
            }
        )

        # Проверка валидности данных
        assert deposit_account_response.status_code == 200



        # Позитивный сценарий создания банковского счета #2
        create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "accept": "*/*",
                "Authorization": f"Bearer {token_user}"
            }
        )
        assert create_account_response.status_code == 201

        id_2 = create_account_response.json().get("id")

        # Позитивный сценарий перевода между счетами
        transfer_response = requests.post(
            url="http://localhost:4111/api/account/transfer",
            json={
                "fromAccountId": id_1,
                "toAccountId": id_2,
                "amount": 500
            },
            headers={
                "accept": "*/*",
                "Authorization": f"Bearer {token_user}",
                "Content-Type": "application/json"
            }
        )
        assert transfer_response.status_code == 200
        assert transfer_response.json().get("fromAccountId") == id_1
        assert transfer_response.json().get("toAccountId") == id_2
        assert transfer_response.json().get("fromAccountIdBalance") == 500


#Негативный сценарий перевода средств
#Валидные данные авторизации админа
    def test_transfer_invalid(self):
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

        # Позитивный сценарий создания USER
        auth_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "admin",
                "password": "123456"
            },
            headers={
                "accept": "*/*",
                "Content-Type": "application/json",

            }
        )
        assert auth_admin_response.status_code == 200

        token = auth_admin_response.json().get("token")

        # Позитивный сценарий создания USER
        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json={
                "username": "Max1",
                "password": "Pas!sw05",
                "role": "ROLE_USER"

            },
            headers={
                "accept": "*/*",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )

        assert create_user_response.status_code == 200
        assert create_user_response.json().get("username") == "Max1"
        assert create_user_response.json().get("role") == "ROLE_USER"

        #Позитивный сценарий авторизации созданного пользователя USER
        auth_user_response = requests.post(
            url = "http://localhost:4111/api/auth/token/login",
            json = {
                "username": "Max1",
                "password": "Pas!sw05"
            },
            headers = {
                "accept": "*/*",
                "Content-Type": "application/json",

            }
        )
        assert auth_user_response.status_code == 200
        token_user = auth_user_response.json().get("token")

        # Позитивный сценарий создания банковского счета #1
        create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "accept": "*/*",
                "Authorization": f"Bearer {token_user}"
            }
        )
        assert create_account_response.status_code == 201

        id_1 = create_account_response.json().get("id")

        # Позитивный сценарий пополнения счета
        deposit_account_response = requests.post(
            url="http://localhost:4111/api/account/deposit",
            json={
                "accountId": id_1,
                "amount": 1000
            },
            headers={
                "Content-Type": "application/json",
                "accept": "application/json",
                "Authorization": f"Bearer {token_user}",
            }
        )

        # Проверка валидности данных
        assert deposit_account_response.status_code == 200



        # Позитивный сценарий создания банковского счета #2
        create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "accept": "*/*",
                "Authorization": f"Bearer {token_user}"
            }
        )
        assert create_account_response.status_code == 201

        id_2 = create_account_response.json().get("id")

        # Позитивный сценарий перевода между счетами
        transfer_response = requests.post(
            url="http://localhost:4111/api/account/transfer",
            json={
                "fromAccountId": id_1,
                "toAccountId": id_2,
                "amount": 500
            },
            headers={
                "accept": "*/*",
                "Authorization": f"Bearer",
                "Content-Type": "application/json"
            }
        )
        assert transfer_response.status_code == 401
        assert transfer_response.json().get("code") == 401



