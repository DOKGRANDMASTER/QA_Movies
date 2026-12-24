import pytest

from api.api_manager import ApiManager
from utils.data_generator import DataGenerator


# ============================================================
# GET /movies позитивные тесты
# ============================================================

class TestMoviesGet:
    """Позитивные и негативные тесты для GET /movies."""

    def test_get_movies_returns_valid_structure(self, movies_list: dict):
        """Позитивный: GET /movies возвращает 200 и корректную структуру."""
        assert "movies" in movies_list, "В ответе отсутствует поле 'movies'"
        assert isinstance(movies_list["movies"], list), (
            "'movies' должен быть списком"
        )
        assert "count" in movies_list, "В ответе отсутствует поле 'count'"
        assert "page" in movies_list, "В ответе отсутствует поле 'page'"
        assert "pageSize" in movies_list, (
            "В ответе отсутствует поле 'pageSize'"
        )
        assert "pageCount" in movies_list, (
            "В ответе отсутствует поле 'pageCount'"
        )

    def test_get_movies_default_page_size(self, movies_list: dict):
        """Позитивный: по умолчанию pageSize=10 и page=1."""
        assert movies_list["page"] == 1
        assert movies_list["pageSize"] == 10
        assert len(movies_list["movies"]) <= 10

    def test_get_movies_item_has_required_fields(self, movies_list: dict):
        """Позитивный: каждый фильм в списке содержит обязательные поля."""
        movies = movies_list["movies"]
        assert movies, "Список фильмов пуст"

        required_fields = {
            "id", "name", "description", "genreId",
            "imageUrl", "price", "rating", "location",
            "published", "createdAt", "genre",
        }

        for movie in movies:
            missing = required_fields - set(movie.keys())
            assert not missing, (
                f"Фильм id={movie.get('id')} не содержит полей: {missing}"
            )
            assert isinstance(movie["genre"], dict), (
                f"genre у фильма id={movie['id']} должен быть объектом"
            )
            assert "name" in movie["genre"], (
                f"genre у фильма id={movie['id']} не содержит поле 'name'"
            )

    def test_get_movies_pagination_changes_page(self, api_manager: ApiManager):
        """Позитивный: разные страницы возвращают разные данные."""
        page1 = api_manager.movies_api.get_movies(
            params={"page": 1, "pageSize": 10},
            expected_status=200,
        ).json()
        page2 = api_manager.movies_api.get_movies(
            params={"page": 2, "pageSize": 10},
            expected_status=200,
        ).json()

        ids_page1 = {m["id"] for m in page1["movies"]}
        ids_page2 = {m["id"] for m in page2["movies"]}

        assert ids_page1, "Первая страница пуста, пагинация не проверяема"
        assert ids_page2, "Вторая страница пуста, пагинация не проверяема"
        assert ids_page1.isdisjoint(ids_page2), (
            "Фильмы на page=1 и page=2 не должны пересекаться"
        )

    def test_get_movies_custom_page_size(self, api_manager: ApiManager):
        """Позитивный: явный pageSize ограничивает количество элементов."""
        page_size = DataGenerator.generate_page_size()

        response = api_manager.movies_api.get_movies(
            params={"page": 1, "pageSize": page_size},
            expected_status=200,
        ).json()

        assert response["pageSize"] == page_size
        assert len(response["movies"]) <= page_size


# ============================================================
# GET /movies тесты фильтров
# ============================================================

class TestMoviesFilters:
    """Тесты фильтрации для GET /movies."""

    def test_filter_by_locations_returns_only_msk(
        self,
        api_manager: ApiManager,
    ):
        """Позитивный фильтр: locations=MSK возвращает только MSK-фильмы."""
        response = api_manager.movies_api.get_movies(
            params={"locations": ["MSK"]},
            expected_status=200,
        ).json()

        movies = response["movies"]
        assert len(movies) >= 1, (
            "Ожидался хотя бы один фильм с locations=MSK"
        )
        for movie in movies:
            assert movie["location"] == "MSK", (
                f"Фильм id={movie['id']} имеет location={movie['location']}, "
                f"ожидалось MSK"
            )

    def test_filter_by_locations_returns_only_spb(
        self,
        api_manager: ApiManager,
    ):
        """Позитивный фильтр: locations=SPB возвращает только SPB-фильмы."""
        response = api_manager.movies_api.get_movies(
            params={"locations": ["SPB"]},
            expected_status=200,
        ).json()

        movies = response["movies"]
        assert len(movies) >= 1, (
            "Ожидался хотя бы один фильм с locations=SPB"
        )
        for movie in movies:
            assert movie["location"] == "SPB", (
                f"Фильм id={movie['id']} имеет location={movie['location']}, "
                f"ожидалось SPB"
            )

    def test_filter_by_multiple_locations(self, api_manager: ApiManager):
        """Позитивный фильтр: locations=MSK и SPB возвращает оба города."""
        response = api_manager.movies_api.get_movies(
            params={"locations": ["MSK", "SPB"]},
            expected_status=200,
        ).json()

        movies = response["movies"]
        assert len(movies) >= 1
        locations = {movie["location"] for movie in movies}
        assert locations.issubset({"MSK", "SPB"}), (
            f"В ответе неожиданные локации: {locations}"
        )

    def test_filter_by_genre_id(
        self,
        api_manager: ApiManager,
        movies_list: dict,
    ):
        """Позитивный фильтр: genreId возвращает фильмы указанного жанра."""
        movies = movies_list.get("movies", [])
        assert movies, "Список фильмов пуст"
        genre_id = movies[0]["genreId"]

        response = api_manager.movies_api.get_movies(
            params={"genreId": genre_id},
            expected_status=200,
        ).json()

        filtered = response["movies"]
        assert len(filtered) >= 1, (
            f"Ожидался хотя бы один фильм с genreId={genre_id}"
        )
        for movie in filtered:
            assert movie["genreId"] == genre_id, (
                f"Фильм id={movie['id']} имеет genreId={movie['genreId']}, "
                f"ожидалось {genre_id}"
            )

    def test_filter_by_price_range(
        self,
        api_manager: ApiManager,
        movies_list: dict,
    ):
        """Позитивный фильтр: minPrice/maxPrice ограничивают цену."""
        movies = movies_list.get("movies", [])
        assert movies, "Список фильмов пуст"

        prices = [m["price"] for m in movies]
        min_price = min(prices)
        max_price = max(prices)

        response = api_manager.movies_api.get_movies(
            params={"minPrice": min_price, "maxPrice": max_price},
            expected_status=200,
        ).json()

        filtered = response["movies"]
        assert len(filtered) >= 1, (
            f"Ожидался хотя бы один фильм в диапазоне цен "
            f"[{min_price}, {max_price}]"
        )
        for movie in filtered:
            assert min_price <= movie["price"] <= max_price, (
                f"Фильм id={movie['id']} имеет price={movie['price']}, "
                f"ожидалось в диапазоне [{min_price}, {max_price}]"
            )

    def test_filter_by_nonexistent_genre_returns_empty(
        self,
        api_manager: ApiManager,
    ):
        """Негативный фильтр: несуществующий genreId даёт пустой список."""
        nonexistent_genre_id = DataGenerator.generate_nonexistent_id()

        response = api_manager.movies_api.get_movies(
            params={"genreId": nonexistent_genre_id},
            expected_status=200,
        ).json()

        assert response["movies"] == [], (
            f"Ожидался пустой список для genreId={nonexistent_genre_id}, "
            f"получено {len(response['movies'])} фильмов"
        )


# ============================================================
# GET /movies/{id} позитивные и негативные тесты
# ============================================================

class TestMovieById:
    """Тесты для GET /movies/{id}."""

    def test_get_movie_by_existing_id_returns_movie(
        self,
        api_manager: ApiManager,
        existing_movie_id: int,
    ):
        """Позитивный: GET /movies/{id} по существующему ID возвращает фильм."""
        response = api_manager.movies_api.get_movie_by_id(
            movie_id=existing_movie_id,
            expected_status=200,
        ).json()

        assert response["id"] == existing_movie_id
        assert "name" in response
        assert "description" in response
        assert "genreId" in response
        assert "price" in response

    def test_get_movie_by_nonexistent_id_returns_404(
        self,
        api_manager: ApiManager,
    ):
        """Негативный: GET /movies/{id} с несуществующим ID даёт 404."""
        nonexistent_id = DataGenerator.generate_nonexistent_id()

        api_manager.movies_api.get_movie_by_id(
            movie_id=nonexistent_id,
            expected_status=404,
        )