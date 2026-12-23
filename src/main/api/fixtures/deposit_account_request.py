import pytest

from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest


@pytest.fixture
def deposit_account_request(api_manager):
    # Создаем пользователя, авторизуемся
    create_user_req = CreateUserRequest(username="Max1", password="Pas!sw05", role="ROLE_USER")
    api_manager.admin_steps.create_user(create_user_req)

    # Создаем аккаунт
    create_account_req = api_manager.user_steps.create_account(create_user_req)

    # Сохраняем id
    id_account = create_account_req.id

    deposit_account_req = DepositAccountRequest(accountId=id_account, amount=1000)

    return create_user_req, deposit_account_req



