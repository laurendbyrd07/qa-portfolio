"""Negative tests — how the API handles invalid input and missing resources.
Includes a documented exploratory finding (see README and docs/bug-reports.md).
Run: pytest tests/api/test_negative.py
"""
import pytest

pytestmark = [pytest.mark.regression, pytest.mark.api]


@pytest.mark.parametrize("bad_id", [0, 999999, "abc"])
def test_get_post_with_invalid_id_returns_404(api, bad_id):
    resp = api.get(api.base_url + f"/posts/{bad_id}")
    assert resp.status_code == 404


def test_unknown_endpoint_returns_404(api):
    resp = api.get(api.base_url + "/nonexistent-resource")
    assert resp.status_code == 404


def test_post_with_empty_payload_is_accepted_but_omits_required_fields(api):
    """EXPLORATORY FINDING: jsonplaceholder accepts an empty POST body and
    returns 201 containing only an id — title, body, and userId are silently
    omitted instead of being validated or rejected with a 400.
    In a production API this would be a P2 input-validation defect:
    invalid records would enter the system with unpopulated required fields.
    Documented as a known quirk of the demo service; see BUG-004 in
    docs/bug-reports.md."""
    resp = api.post(api.base_url + "/posts", json={})
    assert resp.status_code == 201
    body = resp.json()
    assert "id" in body, "Expected the service to at least assign an id"
    assert "title" not in body and "body" not in body and "userId" not in body, \
        "Expected required fields to be absent when no payload is provided"
