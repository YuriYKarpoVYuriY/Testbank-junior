
import requests
import pytest

from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.requests.create_user_requester import CreateUserRequester
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.requests.login_account_requester import CreateAccountRequester
from src.main.api.requests.deposit_account_requester import DepositAccountRequester

@pytest.mark.api
class TestDepositAccount:
    #Валидные данные авторизации админа
    def test_deposit_account_valid(self):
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

        id_account = account_response.id

        #  пополнение счета
        deposit_account_request = DepositAccountRequest(
            accountId = id_account, amount = 1000)
        deposit_account_response = DepositAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Max1", password="Pas!sw05"),
            response_spec=ResponseSpecs.status_code_200()
        ).post(deposit_account_request)

        # Проверка валидности данных
        assert deposit_account_response.balance == 1000
        assert deposit_account_response.id == id_account



#Негативный сценарий status code - 401
#Валидные данные авторизации админа
    def test_deposit_account_invalid_401(self):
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

        id_account = account_response.id

        #  пополнение счета
        deposit_account_request = DepositAccountRequest(
            accountId=id_account, amount=1000)
        DepositAccountRequester(
            request_spec=RequestSpecs.no_auth_headers(),
            response_spec=ResponseSpecs.status_code_401()
        ).post(deposit_account_request)


