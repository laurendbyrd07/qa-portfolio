# QA Strategy — qa-portfolio

**Author:** Lauren Byrd
**Status:** Active
**System under test:** [JSONPlaceholder](https://jsonplaceholder.typicode.com) demo REST API + a demo application database (SQLite schema in `sql/`)

---

## 1. Purpose

This portfolio demonstrates my QA practice across three layers: **manual test design**, **API test automation**, and **data validation**. The strategy is risk-driven: each automated suite exists because of a specific failure mode I wanted coverage against — not to maximize test count.

## 2. System Under Test

Two targets, deliberately chosen so every assertion is verifiable by anyone who clones the repo:

1. **JSONPlaceholder demo API** — a public fake REST service (posts, users resources). It accepts real HTTP traffic but **does not persist writes** (a documented limitation — see §7).
2. **Demo application database** — an e-commerce-style schema (customers, products, orders, order_items) representing the backend a QA analyst validates after API/UI actions.

## 3. Test Layers & What Each Protects Against

| Layer | Suite | Failure modes protected against |
|-------|-------|-------------------------------|
| Smoke | `tests/api/test_smoke.py` | Service outage, basic availability, collection-shape regressions |
| Functional / CRUD | `tests/api/test_posts_crud.py` | Broken create/update/delete flows, filter logic errors |
| Negative | `tests/api/test_negative.py` | Missing 404 handling, silent acceptance of invalid input (see BUG-004) |
| Contract / schema | `tests/api/test_schema.py` | Undocumented response-shape changes, type drift between releases |
| Performance smoke | `tests/api/test_performance_smoke.py` | Gross latency degradation (generous 5s budget — intentional, see §7) |
| Data validation | `tests/data/test_sql_validation.py` | Duplicate records, orphaned foreign keys, bad order math, incomplete checkouts |
| Postman/Newman | `postman/` | Same API coverage executed a second way — tool-portability of the assertions |

**Deliberate redundancy:** the Postman collection intentionally repeats key pytest assertions. This demonstrates the same test design can be executed in different harnesses — and guards against a defect in one tool masking a real regression.

## 4. What Is Automated vs. Manual

**Automated (CI-verified on every push):** all layers in the table above — 23 pytest tests + 7 Newman requests / 13 assertions.

**Manual (documented, not automated):**
- Manual test case design — `docs/qa-test-cases.md` (login-flow suite in TestRail/Jira format)
- API test design walkthroughs — `docs/api-testing-examples.md`
- Backend validation queries with analyst reasoning — `docs/sql-query-examples.md`
- Defect reporting practice — `docs/bug-reports.md` (Jira format, severity/priority discipline)

**Exploratory finding:** BUG-004 (empty POST accepted; required fields silently omitted) was found by exploratory testing, captured as an automated regression test, and written up as a defect report. A finding should reproduce itself.

## 5. Regression Approach

Every push and pull request triggers CI (`.github/workflows/ci.yml`): the pytest suite and the Newman collection run in parallel jobs. Any contract change, status-code change, or response-shape drift fails the build. The SQL data-validation suite runs in the same pytest invocation, so schema-level regressions are caught in the same pass.

## 6. Defect & Reporting Approach

Defects are documented in Jira format (`docs/bug-reports.md`) with severity, priority, environment, reproduction steps, expected vs. actual, and user impact. The `production failure` framing of BUG-004 documents how I would report a live finding in a production system.

## 7. Known Limitations & Out of Scope

- **No write persistence:** JSONPlaceholder does not persist POST/PUT/DELETE. Tests verify the *response contract*, not stored state. A true persistence check requires a real backend — flagged as future work (see `api-contract-testing-lab`, the planned next step in my API progression).
- **No authentication/authorization layer:** the demo API has none, so auth-related negative testing is out of scope here and deferred to the contract-testing tier.
- **Performance coverage is smoke-level only:** a single generous latency budget (5s) catches gross degradation; it is not load or stress testing.
- **Single environment:** tests run against production JSONPlaceholder; a staging duplicate would be preferable in a real environment.

## 8. Related Documents

- [TEST_PLAN.md](./TEST_PLAN.md) — scope, entry/exit criteria, test matrix, execution instructions
- [RISK_ASSESSMENT.md](./RISK_ASSESSMENT.md) — risk register with mitigations and residual risk
