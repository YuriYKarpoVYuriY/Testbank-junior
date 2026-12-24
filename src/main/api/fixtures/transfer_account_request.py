import pytest

from src.main.api.models.transfer_account_request import TransferAccountRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest


@pytest.fixture
def transfer_account_request(api_manager):
    # Создаем пользователя, авторизуемся
    create_user_req = CreateUserRequest(username="Max1", password="Pas!sw05", role="ROLE_USER")
    api_manager.admin_steps.create_user(create_user_req)

    # Создаем первый аккаунт(счет)
    create_account_req_one = api_manager.user_steps.create_account(create_user_req)

    # Создаем второй аккаунт(счет)
    create_account_req_two = api_manager.user_steps.create_account(create_user_req)

    # Сохраняем первый id
    id_account_one = create_account_req_one.id

    # Сохраняем второй id
    id_account_two = create_account_req_two.id

    # Пополняем счет
    deposit_account_req = DepositAccountRequest(accountId=id_account_one, amount=1000)
    api_manager.user_steps.deposit_account(create_user_req, deposit_account_req)

    transfer_account_req = TransferAccountRequest(fromAccountId=id_account_one, toAccountId=id_account_two, amount=500)

    return create_user_req, deposit_account_req, transfer_account_req, id_account_one, id_account_two



