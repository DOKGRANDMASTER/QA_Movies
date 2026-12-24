import requests

from api.auth_api import AuthApi
from api.movies_api import MoviesApi


class ApiManager:
    """Единая точка доступа к API."""

    def __init__(self, base_url: str, auth_base_url: str):
        self.base_url = base_url.rstrip("/")
        self.auth_base_url = auth_base_url.rstrip("/")
        self.session = requests.Session()
        self.movies_api = MoviesApi(self)
        self.auth_api = AuthApi(self)