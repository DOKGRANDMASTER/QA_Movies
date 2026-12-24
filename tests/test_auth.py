from api.api_manager import ApiManager


class TestAuth:
    """Позитивные и негативные тесты для POST /login."""

    def test_login_returns_access_token(
        self,
        api_manager: ApiManager,
        admin_credentials: dict,
    ):
        """Позитивный: логин админа возвращает accessToken и refreshToken."""
        response = api_manager.auth_api.login(
            admin_credentials["email"],
            admin_credentials["password"],
            expected_status=201,
        )
        body = response.json()

        assert "accessToken" in body, "В ответе нет accessToken"
        assert "refreshToken" in body, "В ответе нет refreshToken"
        assert isinstance(body["accessToken"], str)
        assert len(body["accessToken"]) > 0
        assert body["user"]["email"] == admin_credentials["email"]
        assert "ADMIN" in body["user"]["roles"]

    def test_login_with_wrong_password_returns_401(
        self,
        api_manager: ApiManager,
        admin_credentials: dict,
    ):
        """Негативный: неверный пароль возвращает 401."""
        api_manager.auth_api.login(
            admin_credentials["email"],
            "wrong_password",
            expected_status=401,
        )

    def test_login_with_nonexistent_email_returns_401(
        self,
        api_manager: ApiManager,
    ):
        """Негативный: несуществующий email возвращает 401."""
        api_manager.auth_api.login(
            "nonexistent_xyz@email.com",
            "some_password",
            expected_status=401,
        )