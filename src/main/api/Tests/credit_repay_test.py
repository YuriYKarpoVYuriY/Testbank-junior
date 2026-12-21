import requests
import pytest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.requests.credit_repay_requester import CreditRepayRequester
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.requests.create_user_requester import CreateUserRequester
from src.main.api.models.credit_request_request import CreditRequestRequest
from src.main.api.requests.login_account_requester import CreateAccountRequester
from src.main.api.requests.credit_request_requester import CreditRequestRequester


@pytest.mark.api
class TestRepayCredit:
    # Позитивная проверка погашения кредита
    def test_repay_credit_valid(self):
        # Использую pydantic модель
        create_user_request = CreateUserRequest(username="Max2", password="Pas!sw05", role="ROLE_CREDIT_SECRET")
        create_user_response = CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.status_code_200()
        ).post(create_user_request)

        assert create_user_request.username == create_user_response.username
        assert create_user_request.role == create_user_response.role

        # Использование Requester для создания счета
        account_response = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Max2", password="Pas!sw05"),
            response_spec=ResponseSpecs.status_code_201()
        ).post()

        assert account_response.balance == 0

        id_account = account_response.id

        # Позитивная проверка получения кредита
        credit_request_request = CreditRequestRequest(accountId=id_account, amount=5000, termMonths=12)
        credit_request_response = CreditRequestRequester(
            request_spec=RequestSpecs.auth_headers(username="Max2", password="Pas!sw05"),
            response_spec=ResponseSpecs.status_code_201()
        ).post(credit_request_request)

        assert credit_request_response.amount == credit_request_request.amount
        assert credit_request_response.termMonths == credit_request_request.termMonths

        credit_id = credit_request_response.creditId  # получение Id кредита

        # Позитивная проверка погашения кредита
        credit_repay_request = CreditRepayRequest(creditId=credit_id,accountId=id_account, amount=5000)
        credit_repay_response = CreditRepayRequester(
            request_spec=RequestSpecs.auth_headers(username="Max2", password="Pas!sw05"),
            response_spec=ResponseSpecs.status_code_200()
        ).post(credit_repay_request)

        assert credit_repay_response.amountDeposited == credit_repay_request.amount
        assert credit_repay_request.creditId == credit_id

    # Негативная проверка погашения кредита ОР 422
    def test_repay_credit_invalid_422(self):
        # Использую pydantic модель
        create_user_request = CreateUserRequest(username="Max2", password="Pas!sw05", role="ROLE_CREDIT_SECRET")
        create_user_response = CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.status_code_200()
        ).post(create_user_request)

        assert create_user_request.username == create_user_response.username
        assert create_user_request.role == create_user_response.role

        # Использование Requester для создания счета
        account_response = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Max2", password="Pas!sw05"),
            response_spec=ResponseSpecs.status_code_201()
        ).post()

        assert account_response.balance == 0

        id_account = account_response.id

        # Позитивная проверка получения кредита
        credit_request_request = CreditRequestRequest(accountId=id_account, amount=5000, termMonths=12)
        credit_request_response = CreditRequestRequester(
            request_spec=RequestSpecs.auth_headers(username="Max2", password="Pas!sw05"),
            response_spec=ResponseSpecs.status_code_201()
        ).post(credit_request_request)

        assert credit_request_response.amount == credit_request_request.amount
        assert credit_request_response.termMonths == credit_request_request.termMonths

        credit_id = credit_request_response.creditId  # получение Id кредита

        # Позитивная проверка погашения кредита
        credit_repay_request = CreditRepayRequest(creditId=credit_id,accountId=id_account, amount=4000)
        credit_repay_response = CreditRepayRequester(
            request_spec=RequestSpecs.auth_headers(username="Max2", password="Pas!sw05"),
            response_spec=ResponseSpecs.status_code_422()
        ).post(credit_repay_request)

