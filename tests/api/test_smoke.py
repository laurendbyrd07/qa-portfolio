"""Smoke suite — quick read-only health checks against the demo API.
Run: pytest -m smoke
"""
import pytest

pytestmark = [pytest.mark.smoke, pytest.mark.api]


def test_api_root_is_up(api):
    resp = api.get(api.base_url + "/")
    assert resp.status_code == 200


def test_posts_collection_loads(api):
    resp = api.get(api.base_url + "/posts")
    assert resp.status_code == 200
    body = resp.json()
    assert isinstance(body, list)
    assert len(body) == 100, f"Expected 100 posts, got {len(body)}"


def test_single_post_has_expected_fields(api):
    resp = api.get(api.base_url + "/posts/1")
    assert resp.status_code == 200
    post = resp.json()
    for field in ("userId", "id", "title", "body"):
        assert field in post, f"Missing expected field: {field}"


def test_users_collection_loads(api):
    resp = api.get(api.base_url + "/users")
    assert resp.status_code == 200
    assert len(resp.json()) == 10
