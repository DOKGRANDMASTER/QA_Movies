import os
import pytest

from dotenv import load_dotenv

from api.api_manager import ApiManager
from utils.data_generator import DataGenerator


# Загружаем переменные из .env (если файл существует)
load_dotenv()


BASE_URL = os.getenv("BASE_URL")
AUTH_BASE_URL = os.getenv("AUTH_BASE_URL")

EMAIL = os.getenv("API_EMAIL")
PASSWORD = os.getenv("API_PASSWORD")

USER_EMAIL = os.getenv("USER_EMAIL")
USER_PASSWORD = os.getenv("USER_PASSWORD")

# Проверяем, что обязательные переменные заданы
if not BASE_URL or not AUTH_BASE_URL:
    raise RuntimeError(
        "Не заданы BASE_URL / AUTH_BASE_URL. "
        "Скопируйте .env.example в .env и заполните значения."
    )

pytest_plugins = [
    "fixtures.movie_fixtures",
]


@pytest.fixture(scope="session")
def api_manager():
    """Базовая точка доступа к API (без токена)."""
    return ApiManager(base_url=BASE_URL, auth_base_url=AUTH_BASE_URL)


@pytest.fixture(scope="session")
def admin_token(api_manager: ApiManager) -> str:
    """JWT-токен администратора (USER/ADMIN/SUPER_ADMIN)."""
    if not EMAIL or not PASSWORD:
        pytest.skip(
            "API_EMAIL / API_PASSWORD не заданы. "
            "Скопируйте .env.example в .env и заполните значения."
        )
    response = api_manager.auth_api.login(EMAIL, PASSWORD, expected_status=201)
    body = response.json()
    token = body.get("accessToken")
    assert token, f"В ответе /login отсутствует accessToken: {body}"
    return token


@pytest.fixture
def admin_api_manager(admin_token: str) -> ApiManager:
    """ApiManager с Bearer-токеном администратора отдельная сессия,
    чтобы не перетирать токен в общей сессии api_manager.
    """
    manager = ApiManager(base_url=BASE_URL, auth_base_url=AUTH_BASE_URL)
    manager.requester.set_token(admin_token)
    return manager


@pytest.fixture(scope="session")
def user_token(api_manager: ApiManager) -> str:
    """JWT-токен обычного пользователя (роль USER)."""
    if not USER_EMAIL or not USER_PASSWORD:
        pytest.skip(
            "USER_EMAIL / USER_PASSWORD не заданы. "
            "Скопируйте .env.example в .env и заполните значения."
        )
    response = api_manager.auth_api.login(
        USER_EMAIL, USER_PASSWORD, expected_status=201
    )
    return response.json()["accessToken"]


@pytest.fixture
def user_api_manager(user_token: str) -> ApiManager:
    """ApiManager с Bearer-токеном USER отдельная сессия."""
    manager = ApiManager(base_url=BASE_URL, auth_base_url=AUTH_BASE_URL)
    manager.requester.set_token(user_token)
    return manager


@pytest.fixture
def unauthorized_api_manager():
    """ApiManager с чистой сессией без Authorization-заголовка.
    Используется для негативных тестов «без токена».
    """
    return ApiManager(base_url=BASE_URL, auth_base_url=AUTH_BASE_URL)


@pytest.fixture
def movie_payload() -> dict:
    """Payload для создания фильма без отправки запроса."""
    return DataGenerator.generate_movie_payload()


@pytest.fixture
def update_movie_payload() -> dict:
    """Payload для PATCH-обновления фильма."""
    return DataGenerator.generate_update_movie_payload()


@pytest.fixture
def invalid_movie_payload() -> dict:
    """Невалидный payload: пустое имя."""
    return {"name": ""}


@pytest.fixture
def nonexistent_movie_id() -> int:
    """ID, которого точно нет в базе."""
    return DataGenerator.generate_nonexistent_id()



@pytest.fixture(scope="session")
def admin_credentials() -> dict:
    """Credentials администратора из .env для тестов логина."""
    if not EMAIL or not PASSWORD:
        pytest.skip(
            "API_EMAIL / API_PASSWORD не заданы. "
            "Скопируйте .env.example в .env и заполните значения."
        )
    return {"email": EMAIL, "password": PASSWORD}