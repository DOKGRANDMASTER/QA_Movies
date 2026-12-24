import pytest

from api.api_manager import ApiManager


@pytest.fixture(scope="session")
def movies_list(api_manager: ApiManager):
    """Список фильмов, один раз на сессию (GET публичный)."""
    response = api_manager.movies_api.get_movies(expected_status=200)
    return response.json()


@pytest.fixture(scope="session")
def existing_movie(movies_list: dict) -> dict:
    """Первый фильм из списка для тестов, которым нужны поля."""
    movies = movies_list.get("movies", [])
    assert movies, "В списке фильмов нет ни одного элемента"
    return movies[0]


@pytest.fixture(scope="session")
def existing_movie_id(existing_movie: dict) -> int:
    """ID реально существующего фильма."""
    return existing_movie["id"]


@pytest.fixture
def created_movie(admin_api_manager: ApiManager, movie_payload: dict) -> dict:
    """Создаёт фильм (нужен ADMIN-токен), возвращает его данные.

    После теста удаляет (teardown).
    """
    response = admin_api_manager.movies_api.create_movie(
        movie_payload,
        expected_status=201,
    )
    movie = response.json()
    movie_id = movie.get("id")

    yield movie

    if movie_id:
        try:
            admin_api_manager.movies_api.delete_movie(
                movie_id,
                expected_status=200,
            )
        except AssertionError as exc:
            # 404, фильм уже удалён тестом, это нормально
            assert "404" in str(exc), str(exc)


@pytest.fixture
def created_movie_id(created_movie: dict) -> int:
    """Только ID созданного фильма."""
    return created_movie["id"]