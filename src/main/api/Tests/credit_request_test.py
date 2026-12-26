import pytest

from src.main.api.models.credit_request_request import CreditRequestRequest

@pytest.mark.api
class TestCredit:
    # Позитивная проверка получения кредита
    def test_credit_request_valid(self, api_manager, create_user_credit_request):
        #  Создаем пользователя,авторизируемся, создаем счет
        acc = api_manager.user_steps.create_account(create_user_credit_request)

        # Сохраняем id счета
        id_account = acc.id

        # Выполняем запрос на получение кредита
        credit_request = CreditRequestRequest(accountId=id_account, amount=5000, termMonths=12)
        response = api_manager.user_steps.credit_request(create_user_credit_request,credit_request)

        assert credit_request.amount == response.amount
        assert credit_request.termMonths == response.termMonths

# Негативная проверка получения кредита (получение второго кредита)
    def test_credit_request_invalid_404(self, api_manager, create_user_credit_request):
        #  Создаем пользователя,авторизируемся, создаем счет
        acc = api_manager.user_steps.create_account(create_user_credit_request)

        # Сохраняем id счета
        id_account = acc.id

        # Выполняем первый запрос на получение кредита
        credit_request_one = CreditRequestRequest(accountId=id_account, amount=5000, termMonths=12)
        api_manager.user_steps.credit_request(create_user_credit_request,credit_request_one)

        # Выполняем второй запрос на получение кредита
        credit_request_two = CreditRequestRequest(accountId=id_account, amount=5000, termMonths=12)
        api_manager.user_steps.credit_request_invalid_request_404(create_user_credit_request,credit_request_two)






