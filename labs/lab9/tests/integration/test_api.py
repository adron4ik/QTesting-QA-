"""Інтеграційні тести: utils.api_client (requests) + Playwright APIRequest."""

import pytest

from utils.api_client import JsonPlaceholderClient


@pytest.mark.lab9
@pytest.mark.integration
class TestIntegrationJsonPlaceholderRequests:
    """Інтеграція модулів: клієнт HTTP + реальний тестовий сервіс."""

    def test_get_post_returns_200_and_json_shape(self):
        with JsonPlaceholderClient() as client:
            r = client.get_post(1)
        assert r.status_code == 200
        body = r.json()
        assert body["id"] == 1
        assert "title" in body
        assert "userId" in body

    def test_get_posts_limited_returns_list(self):
        with JsonPlaceholderClient() as client:
            r = client.get_posts_limited(3)
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data, list)
        assert len(data) == 3


@pytest.mark.lab9
@pytest.mark.integration
class TestIntegrationPlaywrightApiRequest:
    """API-тестування через Playwright.request (без UI)."""

    def test_get_post_via_playwright(self, jsonplaceholder_api):
        resp = jsonplaceholder_api.get("/posts/1")
        assert resp.ok
        data = resp.json()
        assert data["id"] == 1
        assert data["userId"] == 1

    def test_get_posts_collection(self, jsonplaceholder_api):
        resp = jsonplaceholder_api.get("/posts", params={"_limit": "2"})
        assert resp.ok
        data = resp.json()
        assert len(data) == 2
