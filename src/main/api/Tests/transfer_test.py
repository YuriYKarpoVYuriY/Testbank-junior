import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.fixtures.api_fixture import api_manager


@pytest.mark.api
class TestTransfer:
    #Позитивная проверка перевода между счетами
    def test_deposit_account_valid(self, api_manager: ApiManager, transfer_account_request  ):
        #  В первой части используем значения полученные в Return в фикстурах transfer_account_request
        create_user_req, deposit_account_req, transfer_account_req, id_account_one, id_account_two = transfer_account_request

        response = api_manager.user_steps.transfer_account(create_user_req, transfer_account_req)


        # Выполняем проверки (expected_balance это переменная, в которую считаем,
        # каким должен быть баланс после операции, а потом сравниваем его с фактическим ответом)
        assert response.fromAccountId == id_account_one
        assert response.toAccountId == id_account_two
        expected_balance = deposit_account_req.amount - transfer_account_req.amount
        assert response.fromAccountIdBalance == expected_balance

    # Негативная проверка перервода между счетами (Пользователь не авторизован)
    def test_deposit_account_invalid_401(self, api_manager: ApiManager, transfer_account_invalid_request_401  ):
        #  В первой части используем значения полученные в Return в фикстурах transfer_account_request
        deposit_account_req, transfer_account_req, id_account_one, id_account_two = transfer_account_invalid_request_401

        api_manager.user_steps.transfer_account_invalid_request_401(transfer_account_req)