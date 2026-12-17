from typing import Any, Dict, Optional

from api.custom_requester import CustomRequester


class MoviesApi(CustomRequester):
    """API-класс для работы с эндпоинтом /movies."""

    def __init__(self, api_manager: "ApiManager"):
        super().__init__(api_manager, base_url=api_manager.base_url)
        self.session = api_manager.requester.session
        self.movies_url = f"{api_manager.base_url}/movies"

    def get_movies(
        self,
        params: Optional[Dict[str, Any]] = None,
        expected_status: int = 200,
    ):
        """GET /movies получить список фильмов с опциональной фильтрацией."""
        return self.get(
            url=self.movies_url,
            params=params,
            expected_status=expected_status,
        )

    def get_movie_by_id(self, movie_id: int, expected_status: int = 200):
        """GET /movies/{id} получить фильм по идентификатору."""
        return self.get(
            url=f"{self.movies_url}/{movie_id}",
            expected_status=expected_status,
        )