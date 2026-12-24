from typing import Any, Dict, Optional

from api.custom_requester import CustomRequester


class MoviesApi(CustomRequester):
    """API-класс для работы с эндпоинтом /movies."""

    def __init__(self, api_manager: "ApiManager"):
        super().__init__(
            api_manager,
            base_url=api_manager.base_url,
            session=api_manager.session,
        )
        self.movies_url = f"{api_manager.base_url}/movies"

    def get_movies(
        self,
        params: Optional[Dict[str, Any]] = None,
        expected_status: int = 200,
    ):
        """GET /movies, получить список фильмов с опциональной фильтрацией."""
        return self.get(
            url=self.movies_url,
            params=params,
            expected_status=expected_status,
        )

    def get_movie_by_id(self, movie_id: int, expected_status: int = 200):
        """GET /movies/{id}, получить фильм по идентификатору."""
        return self.get(
            url=f"{self.movies_url}/{movie_id}",
            expected_status=expected_status,
        )

    def create_movie(
        self,
        payload: Dict[str, Any],
        expected_status: int = 201,
    ):
        """POST /movies, создать новый фильм."""
        return self.post(
            url=self.movies_url,
            json=payload,
            expected_status=expected_status,
        )

    def update_movie(
        self,
        movie_id: int,
        payload: Dict[str, Any],
        expected_status: int = 200,
    ):
        """PATCH /movies/{id}, частичное обновление фильма."""
        return self.patch(
            url=f"{self.movies_url}/{movie_id}",
            json=payload,
            expected_status=expected_status,
        )

    def delete_movie(self, movie_id: int, expected_status: int = 200):
        """DELETE /movies/{id}, удалить фильм."""
        return self.delete(
            url=f"{self.movies_url}/{movie_id}",
            expected_status=expected_status,
        )