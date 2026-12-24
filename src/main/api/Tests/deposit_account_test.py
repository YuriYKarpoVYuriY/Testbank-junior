import pytest

from src.main.api.classes.api_manager import ApiManager

@pytest.mark.api
class TestDepositAccount:
    # Позитивный сценарий пополнения счета
    def test_deposit_account_valid(self, deposit_account_request, api_manager: ApiManager):
        create_user_req, deposit_account_req = deposit_account_request
        response = api_manager.user_steps.deposit_account(create_user_req, deposit_account_req)

        assert response.balance == deposit_account_req.amount

    # Негативный сценарий status code - 401

    def test_deposit_account_invalid_401(self,deposit_account_invalid_request_401, api_manager: ApiManager):
        deposit_account_req = deposit_account_invalid_request_401
        api_manager.user_steps.deposit_account_invalid_401(deposit_account_req)



