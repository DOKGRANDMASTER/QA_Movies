from api.custom_requester import CustomRequester
from api.movies_api import MoviesApi


class ApiManager:


    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self.requester = CustomRequester(self, base_url=self.base_url)
        self.movies_api = MoviesApi(self)