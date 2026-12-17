import os
import pytest

from api.api_manager import ApiManager


BASE_URL = os.getenv("BASE_URL", "https://api.dev-cinescope.f5qa.ru")

pytest_plugins = [
    "fixtures.movie_fixtures",
]


@pytest.fixture(scope="session")
def api_manager():
    return ApiManager(base_url=BASE_URL)