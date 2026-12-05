# Automated Testing Strategy

**Status:** Initial baseline
**Owner:** Principal Technology Architect

## Purpose

Automated checks provide repeatable evidence that application behavior and repository controls remain correct. Tests must use isolated, disposable data and must never access Production credentials, databases, or customer data.

## Current test layers

| Layer | Current scope | Location |
|---|---|---|
| Unit | Environment configuration validation and security rules | `tests/unit/` |
| API integration | Health endpoint behavior through FastAPI's test client | `tests/integration/` |
| Kanban control-plane tests | History replay, update governance, transaction recovery, and static transition rules | `tests/kanban/` |
| Frontend checks | Environment configuration tests, lint, type checking, and production build | `apps/web/` |

Kanban control-plane tests validate repository governance. They are not a substitute for customer-facing API, booking, payment, or supplier integration tests.

## Required local checks

Run the backend suite and static checks with:

```bash
pnpm run check:api
```

This checks the lockfile, runs pytest with API coverage, enforces a 90% API coverage floor, runs Ruff lint and formatting checks, runs strict mypy, and validates the canonical Kanban registers and history replay.

Run frontend checks with:

```bash
pnpm run check:web
```

## CI requirements

- Pull requests targeting `main` run both backend and frontend quality jobs.
- CI installs dependencies from the committed lockfiles.
- The backend coverage floor applies to `voyentra_api`; Kanban engine tests are counted by pytest but excluded from the API coverage denominator.
- CI must not use Production secrets, databases, or real customer records.
- A check is considered passed only after the corresponding CI job completes successfully.

## Current baseline and limits

The current Python suite covers the existing small API surface and Kanban controls. Coverage is measured against `voyentra_api`; a high percentage at this stage does not imply broad product coverage. The frontend currently has environment configuration tests; customer journey and component tests will be added as those features are implemented.

## Deferred testing work

- Add unit and API integration tests alongside each new business capability.
- Add isolated PostgreSQL-backed migration and repository tests when database-backed API behavior is implemented.
- Add browser end-to-end tests when the customer journey exists.
- Add security, resilience, supplier-contract, and performance testing under their approved milestone workstreams.
- Revisit the coverage threshold when the API surface and test fixtures grow; any change should be reviewed and recorded.

Future test work remains governed by the approved M2 and M9 task records. This document does not activate proposed roadmap tasks.
