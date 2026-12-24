from api.api_manager import ApiManager


class TestMoviesCrud:
    """Позитивные и негативные CRUD-тесты с Bearer-токеном."""

    # ========== Позитивные ==========

    def test_create_movie_returns_created_entity(
        self,
        admin_api_manager: ApiManager,
        movie_payload: dict,
    ):
        """Позитивный: POST /movies создаёт фильм и возвращает его данные."""
        response = admin_api_manager.movies_api.create_movie(
            movie_payload,
            expected_status=201,
        )
        created = response.json()

        assert created["name"] == movie_payload["name"]
        assert created["price"] == movie_payload["price"]
        assert created["location"] == movie_payload["location"]
        assert "id" in created

        # cleanup
        admin_api_manager.movies_api.delete_movie(
            created["id"],
            expected_status=200,
        )

    def test_update_movie_changes_fields(
        self,
        admin_api_manager: ApiManager,
        created_movie: dict,
        update_movie_payload: dict,
    ):
        """Позитивный: PATCH /movies/{id} обновляет переданные поля."""
        response = admin_api_manager.movies_api.update_movie(
            movie_id=created_movie["id"],
            payload=update_movie_payload,
            expected_status=200,
        )
        updated = response.json()

        assert updated["name"] == update_movie_payload["name"]
        assert updated["price"] == update_movie_payload["price"]
        assert updated["rating"] == update_movie_payload["rating"]

    def test_delete_movie_removes_entity(
        self,
        admin_api_manager: ApiManager,
        created_movie_id: int,
    ):
        """Позитивный: DELETE /movies/{id} удаляет фильм."""
        admin_api_manager.movies_api.delete_movie(
            created_movie_id,
            expected_status=200,
        )

        # фильм больше не доступен
        admin_api_manager.movies_api.get_movie_by_id(
            movie_id=created_movie_id,
            expected_status=404,
        )

    # ========== Негативные ==========

    def test_create_movie_with_invalid_payload_returns_400(
        self,
        admin_api_manager: ApiManager,
        invalid_movie_payload: dict,
    ):
        """Негативный: POST /movies с невалидным payload возвращает 400."""
        admin_api_manager.movies_api.create_movie(
            invalid_movie_payload,
            expected_status=400,
        )

    def test_update_nonexistent_movie_returns_404(
        self,
        admin_api_manager: ApiManager,
        nonexistent_movie_id: int,
        update_movie_payload: dict,
    ):
        """Негативный: PATCH /movies/{id} для несуществующего ID даёт 404."""
        admin_api_manager.movies_api.update_movie(
            movie_id=nonexistent_movie_id,
            payload=update_movie_payload,
            expected_status=404,
        )

    def test_delete_nonexistent_movie_returns_404(
        self,
        admin_api_manager: ApiManager,
        nonexistent_movie_id: int,
    ):
        """Негативный: DELETE /movies/{id} для несуществующего ID даёт 404."""
        admin_api_manager.movies_api.delete_movie(
            movie_id=nonexistent_movie_id,
            expected_status=404,
        )

    def test_create_movie_without_token_returns_401(
        self,
        unauthorized_api_manager: ApiManager,
        movie_payload: dict,
    ):
        """Негативный: POST /movies без токена возвращает 401."""
        unauthorized_api_manager.movies_api.create_movie(
            movie_payload,
            expected_status=401,
        )

    def test_create_movie_with_user_role_returns_403(
        self,
        user_api_manager: ApiManager,
        movie_payload: dict,
    ):
        """Негативный: POST /movies с ролью USER возвращает 403."""
        user_api_manager.movies_api.create_movie(
            movie_payload,
            expected_status=403,
        )