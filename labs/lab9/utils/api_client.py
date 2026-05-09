"""HTTP-клієнт для інтеграційного тестування (requests + JSONPlaceholder)."""

from __future__ import annotations

import requests

DEFAULT_BASE = "https://jsonplaceholder.typicode.com"


class JsonPlaceholderClient:
    """Мінімальний клієнт до публічного тестового REST API."""

    def __init__(self, base_url: str = DEFAULT_BASE, timeout: float = 15.0) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self._session = requests.Session()
        self._session.headers.setdefault("Accept", "application/json")

    def close(self) -> None:
        self._session.close()

    def __enter__(self) -> JsonPlaceholderClient:
        return self

    def __exit__(self, *exc) -> None:
        self.close()

    def get_post(self, post_id: int) -> requests.Response:
        return self._session.get(
            f"{self.base_url}/posts/{post_id}",
            timeout=self.timeout,
        )

    def get_posts_limited(self, limit: int = 5) -> requests.Response:
        return self._session.get(
            f"{self.base_url}/posts",
            params={"_limit": limit},
            timeout=self.timeout,
        )
