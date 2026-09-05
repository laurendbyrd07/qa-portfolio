"""Performance smoke — generous latency bounds, meant to catch gross degradation.
Run: pytest tests/api/test_performance_smoke.py
"""
import pytest

pytestmark = [pytest.mark.regression, pytest.mark.api]

RESPONSE_TIME_BUDGET_MS = 5000  # intentionally generous to avoid CI flakiness


def test_posts_response_time_within_budget(api):
    resp = api.get(api.base_url + "/posts")
    assert resp.status_code == 200
    assert resp.elapsed.total_seconds() * 1000 < RESPONSE_TIME_BUDGET_MS, \
        f"Response took {resp.elapsed.total_seconds() * 1000:.0f}ms (budget: {RESPONSE_TIME_BUDGET_MS}ms)"
