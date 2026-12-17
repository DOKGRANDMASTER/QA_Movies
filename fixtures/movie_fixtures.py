import pytest

from api.api_manager import ApiManager


@pytest.fixture(scope="session")
def movies_list(api_manager: ApiManager):
    """Один раз получает список фильмов для тестов, которые зависят от реальных данных."""
    response = api_manager.movies_api.get_movies(expected_status=200)
    return response.json()


@pytest.fixture(scope="session")
def existing_movie_id(movies_list: dict) -> int:
    """ID реально существующего фильма из списка для позитивных тестов."""
    movies = movies_list.get("movies", [])
    assert movies, "В списке фильмов нет ни одного элемента"
    return movies[0]["id"]