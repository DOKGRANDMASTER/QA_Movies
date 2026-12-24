from typing import Optional

import requests


class CustomRequester:
    """Обёртка над requests с проверкой статуса и поддержкой Bearer-токена."""

    def __init__(
        self,
        api_manager=None,
        base_url: str = "",
        headers: Optional[dict] = None,
    ):
        self.api_manager = api_manager
        self.session = requests.Session()
        if headers:
            self.session.headers.update(headers)

    def set_token(self, token: str):
        """Установить Bearer-токен для всех последующих запросов."""
        self.session.headers["Authorization"] = f"Bearer {token}"

    def _send(self, method: str, url: str, expected_status: int, **kwargs):
        response = self.session.request(method=method, url=url, **kwargs)
        assert response.status_code == expected_status, (
            f"{method} {url}: ожидали статус {expected_status}, "
            f"получили {response.status_code}. Тело: {response.text}"
        )
        return response

    def get(self, url: str, expected_status: int = 200, **kwargs):
        """GET-запрос с проверкой статуса."""
        return self._send("GET", url, expected_status, **kwargs)

    def post(self, url: str, expected_status: int = 201, **kwargs):
        """POST-запрос с проверкой статуса."""
        return self._send("POST", url, expected_status, **kwargs)

    def put(self, url: str, expected_status: int = 200, **kwargs):
        """PUT-запрос с проверкой статуса."""
        return self._send("PUT", url, expected_status, **kwargs)

    def patch(self, url: str, expected_status: int = 200, **kwargs):
        """PATCH-запрос с проверкой статуса."""
        return self._send("PATCH", url, expected_status, **kwargs)

    def delete(self, url: str, expected_status: int = 200, **kwargs):
        """DELETE-запрос с проверкой статуса."""
        return self._send("DELETE", url, expected_status, **kwargs)