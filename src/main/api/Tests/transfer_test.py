
import requests
import pytest
from src.main.api.models.auth_login_request import AuthLoginRequest
from src.main.api.models.transfer_account_request import TransferAccountRequest
from src.main.api.models.transfer_account_response import TransferAccountResponse
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.requests.create_user_requester import CreateUserRequester
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.requests.login_account_requester import CreateAccountRequester
from src.main.api.requests.deposit_account_requester import DepositAccountRequester
from src.main.api.requests.transfer_account_requester import TransferAccountRequester

@pytest.mark.api
class TestTransfer:
    #Позитивная проверка перевода между счетами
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

        # Использование Requester для создания счета №1
        create_account_1_response = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Max1", password="Pas!sw05"),
            response_spec=ResponseSpecs.status_code_201()
        ).post()

        assert create_account_1_response.balance == 0

        id_1_account = create_account_1_response.id

        #  пополнение счета
        deposit_account_request = DepositAccountRequest(
            accountId=id_1_account, amount=1000)
        deposit_account_1_response = DepositAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Max1", password="Pas!sw05"),
            response_spec=ResponseSpecs.status_code_200()
        ).post(deposit_account_request)

        # Проверка валидности данных
        assert deposit_account_1_response.balance == 1000
        assert deposit_account_1_response.id == id_1_account

        # Использование Requester для создания счета №2
        create_2_account_response = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Max1", password="Pas!sw05"),
            response_spec=ResponseSpecs.status_code_201()
        ).post()

        assert create_2_account_response.balance == 0

        id_2_account = create_2_account_response.id

        # Использование Requester перевода между счетами №1 и №2
        transfer_account_request = TransferAccountRequest(
            fromAccountId=id_1_account, toAccountId=id_2_account, amount=500)
        transfer_account_response = TransferAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Max1", password="Pas!sw05"),
            response_spec=ResponseSpecs.status_code_200()
        ).post(transfer_account_request)


        assert transfer_account_response.fromAccountId == id_1_account
        assert transfer_account_response.toAccountId == id_2_account
        assert transfer_account_response.fromAccountIdBalance == 500

        # Негативная проверка перевода между счетами
        # Валидные данные авторизации админа
    def test_deposit_account_invalid_401(self):
        # Использую pydantic модель
        create_user_request = CreateUserRequest(username="Max1", password="Pas!sw05", role="ROLE_USER")
        create_user_response = CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.status_code_200()
        ).post(create_user_request)

        assert create_user_request.username == create_user_response.username
        assert create_user_request.role == create_user_response.role

        # Использование Requester для создания счета №1
        create_account_1_response = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Max1", password="Pas!sw05"),
            response_spec=ResponseSpecs.status_code_201()
        ).post()

        assert create_account_1_response.balance == 0

        id_1_account = create_account_1_response.id

        #  пополнение счета
        deposit_account_request = DepositAccountRequest(
            accountId=id_1_account, amount=1000)
        deposit_account_1_response = DepositAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Max1", password="Pas!sw05"),
            response_spec=ResponseSpecs.status_code_200()
        ).post(deposit_account_request)

        # Проверка валидности данных
        assert deposit_account_1_response.balance == 1000
        assert deposit_account_1_response.id == id_1_account

        # Использование Requester для создания счета №2
        create_2_account_response = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Max1", password="Pas!sw05"),
            response_spec=ResponseSpecs.status_code_201()
        ).post()

        assert create_2_account_response.balance == 0

        id_2_account = create_2_account_response.id

        # Использование Requester перевода между счетами №1 и №2
        transfer_account_request = TransferAccountRequest(
            fromAccountId=id_1_account, toAccountId=id_2_account, amount=500)
        transfer_account_response = TransferAccountRequester(
            request_spec=RequestSpecs.no_auth_headers(),
            response_spec=ResponseSpecs.status_code_401()
        ).post(transfer_account_request)
