import requests

from api.custom_requester import CustomRequester


class AuthApi(CustomRequester):
    """API-класс для аутентификации."""

    def __init__(self, api_manager: "ApiManager"):
        super().__init__(
            api_manager,
            base_url=api_manager.auth_base_url,
            session=api_manager.session,
        )
        self.login_url = f"{api_manager.auth_base_url}/login"

    def login(
        self,
        email: str,
        password: str,
        expected_status: int = 201,
    ) -> requests.Response:
        """POST /login, получить accessToken по email и password.

        API возвращает 201 Created.
        """
        return self.post(
            url=self.login_url,
            json={"email": email, "password": password},
            expected_status=expected_status,
        )