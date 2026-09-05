"""Contract/schema validation — response shape and data types.
Run: pytest tests/api/test_schema.py
"""
import pytest

pytestmark = [pytest.mark.regression, pytest.mark.api]

POST_FIELDS = {"userId": int, "id": int, "title": str, "body": str}
USER_FIELDS = {"id": int, "name": str, "username": str, "email": str,
               "address": dict, "phone": str, "website": str, "company": dict}


def test_all_posts_match_expected_contract(api):
    posts = api.get(api.base_url + "/posts").json()
    assert len(posts) > 0
    for post in posts:
        for field, expected_type in POST_FIELDS.items():
            assert field in post, f"Post {post.get('id')} missing field: {field}"
            assert isinstance(post[field], expected_type), \
                f"Post {post['id']} field {field}: expected {expected_type.__name__}"


def test_all_users_match_expected_contract(api):
    users = api.get(api.base_url + "/users").json()
    assert len(users) > 0
    for user in users:
        for field, expected_type in USER_FIELDS.items():
            assert field in user, f"User {user.get('id')} missing field: {field}"
            assert isinstance(user[field], expected_type), \
                f"User {user['id']} field {field}: expected {expected_type.__name__}"


def test_content_type_is_json(api):
    resp = api.get(api.base_url + "/posts/1")
    assert resp.headers["Content-Type"].startswith("application/json")
