from api.custom_requester import CustomRequester
from api.movies_api import MoviesApi
from api.auth_api import AuthApi


class ApiManager:
    """Единая точка доступа к API."""

    def __init__(self, base_url: str, auth_base_url: str):
        self.base_url = base_url.rstrip("/")
        self.auth_base_url = auth_base_url.rstrip("/")
        self.requester = CustomRequester(self, base_url=self.base_url)
        self.movies_api = MoviesApi(self)
        self.auth_api = AuthApi(self)