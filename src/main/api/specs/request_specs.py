
import requests
from src.main.api.models.auth_login_request import AuthLoginRequest
from src.main.api.models.auth_login_response import AuthLoginResponse

class RequestSpec:
    BASE_URL = "http://localhost:4111/api"
    @staticmethod
    def base_headers():
        return {
            "accept": "application/json",
            "Content-type": "application/json"
        }
    @staticmethod
    def auth_headers(username: str, password: str):
        request = AuthLoginRequest(username=username, password=password)
        response = requests.post(
            url = "http://localhost:4111/api/auth/token/login",
            json = request.model_dump(),
            headers = RequestSpec.base_headers()
        )

        if response.status_code == 200:
            response_data = AuthLoginResponse(**response.json())
            token = response_data.token

            headers = RequestSpec.base_headers()
            headers["Authorization"] = f"Bearer {token}"

            return {
                "headers": headers,
                "base_url": RequestSpec.BASE_URL
            }
        raise Exception("Failed to authorization")