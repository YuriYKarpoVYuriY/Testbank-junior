import pytest

from src.main.api.models.create_user_request import CreateUserRequest


@pytest.fixture
def create_user_credit_request(api_manager):
    create_user_req = CreateUserRequest(username="Max1", password="Pas!sw05", role="ROLE_CREDIT_SECRET")
    api_manager.admin_steps.create_user(create_user_req)
    return create_user_req
