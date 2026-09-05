# QA Portfolio — Lauren Byrd

![CI](https://github.com/laurendbyrd07/qa-portfolio/actions/workflows/ci.yml/badge.svg)

> Software QA Analyst | Manual & API Testing | Jira • Postman • TestRail • SQL | MBA | Open to Remote

---

## About This Repo

This portfolio demonstrates my QA practice across **manual testing, API test automation, and data validation** — with a test suite that actually runs. The `main` branch is wired to **GitHub Actions CI**, so every commit executes the API test suite (pytest + Postman/Newman) and the SQL data-validation suite. **The badge above shows live CI status.**

The test suites target the [JSONPlaceholder](https://jsonplaceholder.typicode.com) demo API and a demo application database, letting every assertion in this repo be verified by anyone who clones it.

---

## What's Inside

| Path | What It Demonstrates |
|------|----------------------|
| [`tests/api/`](./tests/api) | Automated API testing with **pytest + requests** — smoke, CRUD, negative, contract/schema, and performance-smoke suites |
| [`postman/`](./postman) | Runnable **Postman collection** (same coverage, executed in CI via Newman) |
| [`sql/`](./sql) | QA data validation with **SQL** — schema, integrity queries, and executable checks via sqlite3 |
| [`tests/data/`](./tests/data) | SQL data-integrity tests (FK orphans, duplicate detection, order-math validation) |
| [`docs/qa-test-cases.md`](./docs/qa-test-cases.md) | Manual test cases — login flow suite in TestRail/Jira format |
| [`docs/api-testing-examples.md`](./docs/api-testing-examples.md) | API test design with Postman request/test-script examples |
| [`docs/sql-query-examples.md`](./docs/sql-query-examples.md) | Backend data validation queries used in release testing |
| [`docs/bug-reports.md`](./docs/bug-reports.md) | Defect reporting in Jira format — severity/priority discipline, reproducible steps |
| [`.github/workflows/ci.yml`](./.github/workflows/ci.yml) | CI pipeline — runs both suites on every push/PR |

---

## Quickstart

```bash
# API + data validation suites (pytest)
pip install -r requirements.txt
pytest                      # full regression
pytest -m smoke             # quick smoke pass
pytest --junitxml=report.xml # CI-style report

# Postman suite (Newman)
npm install -g newman
newman run postman/qa-portfolio-api-collection.postman_collection.json
```

Or view the latest CI run on the **Actions tab** — no local setup needed.

---

---

## Professional Documentation

| Document | Purpose |
|----------|---------|
| [`QA_STRATEGY.md`](./QA_STRATEGY.md) | Test layers, automated-vs-manual split, regression & defect approach, known limitations |
| [`TEST_PLAN.md`](./TEST_PLAN.md) | Objectives, scope, entry/exit criteria, test matrix of implemented coverage, execution instructions |
| [`RISK_ASSESSMENT.md`](./RISK_ASSESSMENT.md) | Risk register — each risk mapped to the tests that mitigate it |

---

## Exploratory Finding Worth Noting

The negative suite documents a real observed behavior: the demo API accepts an **empty POST body** and returns `201` with `null` required fields instead of rejecting the request. In a production service this is a **P2 input-validation defect** (silent data corruption). The finding is captured as an automated test *and* written up in [docs/bug-reports.md](./docs/bug-reports.md) — because a defect report should reproduce itself.

---

## About Me

I'm a QA Analyst with hands-on experience in manual, functional, regression, UI, and API testing across web and mobile applications. My background in compliance, auditing, and operational reporting gives me a structured, detail-oriented approach to quality assurance — I find what others miss.

- 🔍 **Specialties:** Manual testing, API validation, defect lifecycle management, cross-browser testing
- 🛠 **Tools:** Jira, Postman, TestRail, Chrome DevTools, BrowserStack, SQL, pytest, GitHub Actions
- 🤖 **AI Fluent:** Claude, ChatGPT, Gemini, Jasper AI, Midjourney, Stable Diffusion, Lovable, DeepSeek
- 🎓 **Education:** MBA — Benedict College | Software QA Engineering Cert — Careerist
- 📍 **Location:** United States — Open to Remote

---

## Skills Snapshot

**Testing Types:** Manual & Functional • Regression & Smoke • UI & Cross-Browser • API Testing & Validation • Data Validation (SQL)

**Defect Management:** Jira bug reporting with severity/priority, steps to reproduce • Defect lifecycle tracking from open → resolved → verified

**Tools & Platforms:** Jira, TestRail, Postman, Chrome DevTools, BrowserStack, Charles Proxy • Chrome, Safari, Firefox, Edge • Web, iOS, Android, macOS, Windows, Linux

---

## Certifications

- ✅ Software QA Engineering — Careerist (Dec 2025) | ID: CERT-2026-9540-541111FH
- ✅ SQA Career Course — Careerist (Oct 2025)
- ✅ API Testing 4.0 — Careerist (Sep 2025) | ID: No. 00061412-M
- ✅ Write Your First Automation Test — Careerist (Sep 2025) | ID: No. 00061410-M
- ✅ SQL for Beginners — Careerist (Aug 2025) | ID: No. 00061411-D
- ✅ Generative AI Fundamentals — Coursera (2025)
- ✅ AI Tool Proficiency x8 — Coursiv (2025–2026): Claude • ChatGPT • Gemini • Jasper AI • Midjourney • Stable Diffusion • Lovable • DeepSeek

---

## Related Repos

- [jobfit-gpt-qa-assistant](https://github.com/laurendbyrd07/jobfit-gpt-qa-assistant) — AI-powered QA job-fit analyzer comparing resumes against job descriptions (Python)
- Profile: [github.com/laurendbyrd07](https://github.com/laurendbyrd07)

---

## Contact

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Lauren_Byrd-blue)](https://www.linkedin.com/in/lauren-byrd-bb076354)
