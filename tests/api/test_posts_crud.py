"""CRUD coverage — POST/PUT/PATCH/DELETE against the demo posts resource.
Run: pytest tests/api/test_posts_crud.py
"""
import pytest

pytestmark = [pytest.mark.regression, pytest.mark.api]


@pytest.fixture
def sample_post_payload():
    return {"title": "QA Portfolio Regression Test", "body": "Created by automated regression suite.", "userId": 7}


def test_create_post_returns_201_with_echoed_data(api, sample_post_payload):
    resp = api.post(api.base_url + "/posts", json=sample_post_payload)
    assert resp.status_code == 201
    created = resp.json()
    assert created["title"] == sample_post_payload["title"]
    assert created["body"] == sample_post_payload["body"]
    assert created["userId"] == sample_post_payload["userId"]
    assert created["id"] == 101  # jsonplaceholder assigns id 101 to new records


def test_update_post_with_put(api, sample_post_payload):
    payload = {**sample_post_payload, "title": "PUT — title replaced"}
    resp = api.put(api.base_url + "/posts/1", json=payload)
    assert resp.status_code == 200
    assert resp.json()["title"] == "PUT — title replaced"


def test_partial_update_with_patch(api):
    resp = api.patch(api.base_url + "/posts/1", json={"title": "PATCH — partial update"})
    assert resp.status_code == 200
    updated = resp.json()
    assert updated["title"] == "PATCH — partial update"
    assert updated["id"] == 1  # identity untouched by patch


def test_delete_post_returns_success(api):
    resp = api.delete(api.base_url + "/posts/1")
    assert resp.status_code == 200


def test_filtered_posts_by_user(api):
    resp = api.get(api.base_url + "/posts", params={"userId": 1})
    assert resp.status_code == 200
    posts = resp.json()
    assert len(posts) == 10
    assert all(p["userId"] == 1 for p in posts)
