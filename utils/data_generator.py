import random
import uuid


class DataGenerator:
    """Генератор тестовых данных."""

    @staticmethod
    def generate_movie_payload() -> dict:
        """Payload для создания фильма."""
        return {
            "name": f"фильм-{uuid.uuid4().hex[:5]}",
            "description": f"Test description {uuid.uuid4().hex[:8]}",
            "genreId": 1,
            "imageUrl": "https://image.url",
            "price": random.randint(100, 900),
            "rating": 0,
            "location": random.choice(["MSK", "SPB"]),
            "published": True,
        }

    @staticmethod
    def generate_update_movie_payload() -> dict:
        """Payload для PATCH, частичное обновление фильма."""
        return {
            "name": f"обновлённый-{uuid.uuid4().hex[:5]}",
            "price": random.randint(100, 900),
            "rating": random.randint(1, 5),
        }


    @staticmethod
    def generate_nonexistent_id() -> int:
        """ID, которого точно нет в базе."""
        return random.randint(10_000_000, 99_999_999)

    @staticmethod
    def generate_page_size() -> int:
        """Случайный размер страницы для пагинации."""
        return random.choice([5, 10, 20])