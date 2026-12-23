
import pytest

@pytest.mark.api
class TestCreatAccount:
    #Валидные данные авторизации админа
    def test_create_account_valid(self, api_manager, create_user_request):
        # Использую pydantic модель
        response = api_manager.user_steps.create_account(create_user_request)

        assert response.balance == 0

        # Негативный cценарий создания счета ОР 403
        # Использование Requester для создания счета
    def test_create_account_invalid_403(self, api_manager):
        api_manager.user_steps.create_account_invalid_403()
