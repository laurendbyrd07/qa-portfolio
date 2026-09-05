# Test Plan — qa-portfolio

**Author:** Lauren Byrd | **Version:** 1.0 | **Status:** Active
**System under test:** JSONPlaceholder demo API + demo application database (SQLite)

---

## 1. Test Objectives

1. Verify core API behavior: availability, CRUD response contracts, filtering.
2. Verify negative-path handling: invalid IDs, unknown resources, empty payloads.
3. Verify response contracts (fields present, correct types) to catch shape drift.
4. Verify database integrity rules: uniqueness, foreign keys, business calculations.
5. Demonstrate tool-portable test design (pytest + Postman/Newman executing equivalent assertions).

## 2. Scope

**In scope:** HTTP behavior of `/posts` and `/users` resources; response contracts; negative paths; demo-DB integrity checks.
**Out of scope:** authentication/authorization (demo API has none), load/stress testing, write persistence (service does not persist), UI testing.

## 3. Test Environment

- **API:** production JSONPlaceholder (`https://jsonplaceholder.typicode.com`) — public, no credentials required.
- **Database:** in-memory SQLite built from `sql/schema.sql` per test run (fully isolated — see §6).
- **CI:** GitHub Actions, Python 3.12 (pytest job) + Node 20 (Newman job), ubuntu-latest.

## 4. Entry / Exit Criteria

**Entry:** service reachable; dependencies installed (`requirements.txt`).
**Exit (for CI green):** all 23 pytest tests pass; all 13 Newman assertions pass across 7 requests.

## 5. Test Matrix (implemented coverage)

| ID area | Suite / file | Type | Automated? | Runs in CI |
|---------|--------------|------|-----------|------------|
| API availability & collections | `tests/api/test_smoke.py` (4) | Smoke | ✅ pytest + Postman | ✅ |
| CRUD: POST/PUT/PATCH/DELETE/filter | `tests/api/test_posts_crud.py` (5) | Functional / regression | ✅ pytest + Postman | ✅ |
| Invalid IDs, unknown routes, empty payload | `tests/api/test_negative.py` (4) | Negative | ✅ pytest | ✅ |
| Response shape & data types | `tests/api/test_schema.py` (3) | Contract | ✅ pytest | ✅ |
| Latency budget | `tests/api/test_performance_smoke.py` (1) | Performance smoke | ✅ pytest | ✅ |
| DB integrity: dupes, orphans, FKs, order math, incomplete orders | `tests/data/test_sql_validation.py` (5) | Data validation | ✅ pytest | ✅ |
| Manual login-flow test cases | `docs/qa-test-cases.md` | Manual design doc | Manual (by design) | n/a |
| Defect reporting practice | `docs/bug-reports.md` | Documentation | Manual (by design) | n/a |

## 6. Test Isolation

API tests use a shared `requests.Session` (connection pooling only — every request is independent; the demo API is stateless). SQL tests build a fresh in-memory SQLite database per module, seeded deterministically — no inter-test coupling, no external DB required.

## 7. Execution Instructions

```bash
pip install -r requirements.txt
pytest                      # full regression (23 tests)
pytest -m smoke             # smoke pass only
pytest --junitxml=report.xml # CI-style JUnit report
newman run postman/qa-portfolio-api-collection.postman_collection.json  # Postman suite
```

## 8. Defect Reporting

Defects found during design/exploration are recorded in Jira format in `docs/bug-reports.md`. Automated tests that encode a defect (e.g., BUG-004's empty-POST behavior) reference the bug ID in their docstring so the trace stays intact.

## 9. Known Limitations

See [QA_STRATEGY.md §7](./QA_STRATEGY.md#7-known-limitations--out-of-scope) — no write persistence, no auth layer, smoke-level performance only, single environment.
