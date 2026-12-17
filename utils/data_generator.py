import random
import uuid


class DataGenerator:
    """Генератор тестовых данных без хардкода в тестах."""

    @staticmethod
    def generate_unique_string(prefix: str = "test_") -> str:
        return f"{prefix}{uuid.uuid4().hex[:10]}"

    @staticmethod
    def generate_nonexistent_id() -> int:
        return random.randint(10_000_000, 99_999_999)

    @staticmethod
    def generate_page_number() -> int:
        return random.randint(1, 5)

    @staticmethod
    def generate_page_size() -> int:
        return random.choice([5, 10, 20])

    @staticmethod
    def generate_location() -> str:
        return random.choice(["MSK", "SPB"])

    @staticmethod
    def generate_genre_id() -> int:
        return random.randint(1, 10)

    @staticmethod
    def generate_movie_payload() -> dict:
        """Оставлен для будущего если появится токен."""
        return {
            "name": f"фильм-{uuid.uuid4().hex[:5]}",
            "description": f"Test description {uuid.uuid4().hex[:8]}",
            "genreId": DataGenerator.generate_genre_id(),
            "imageUrl": "https://image.url",
            "price": random.randint(1, 1000),
            "rating": 0,
            "location": DataGenerator.generate_location(),
            "published": True,
        }