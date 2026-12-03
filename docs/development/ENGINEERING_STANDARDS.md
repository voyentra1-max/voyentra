# Voyentra Engineering Standards

**Status:** Approved – Initial Engineering Baseline
**Owner:** Principal Technology Architect
**Applies to:** All Voyentra contributors
**Last updated:** 3 December 2026

## 1. General Principles

- Prefer readable, maintainable, testable and secure code.
- Keep modules focused on individual business capabilities.
- Avoid unnecessary dependencies and abstractions.
- Never commit secrets or customer production data.
- Document architectural changes through Architecture Decision Records (ADRs).
- All changes must pass automated quality checks before merging.
- Prefer deterministic implementations for financial and booking operations.
- Maintain clear boundaries between application logic, infrastructure and external providers.
- Avoid premature microservices and unnecessary infrastructure complexity.

## 2. Backend Engineering – Python

### Runtime and dependency management

- Python 3.14.x.
- Python version must remain consistent with `.python-version`.
- Use `uv` for dependency management.
- Commit `uv.lock`.
- All dependency changes must update and validate the lockfile.
- Separate production and development dependencies.

### Frameworks and libraries

- FastAPI for API development.
- Pydantic for validation and application settings.
- SQLAlchemy 2.x for database access.
- Alembic for database migrations.
- Psycopg for PostgreSQL connectivity.
- Uvicorn for ASGI serving.

### Code quality

- Ruff for linting and formatting.
- Mypy with strict type checking.
- Pytest for automated testing.
- HTTPX2 for HTTP client-based API testing.
- Use type hints for application code.
- Follow the configured Ruff rules and formatting standards.
- Avoid unnecessary `Any` types and untyped interfaces.
- Keep business logic outside API route handlers.
- Use dependency injection for external services.
- Use timezone-aware UTC timestamps internally.

## 3. Frontend Engineering – TypeScript

### Runtime and package management

- Node.js 26.x.
- pnpm 12.x.
- Use `.nvmrc` to maintain the project Node.js version.
- Commit `pnpm-lock.yaml`.
- Use the root pnpm workspace for dependency management.

### Frameworks

- Next.js 16.
- React 19.
- TypeScript.
- Tailwind CSS 4.

### Code quality

- Biome for JavaScript and TypeScript linting.
- Biome for code formatting and import organization.
- Enable recommended React, accessibility and security rules.
- TypeScript strict mode is mandatory.
- Use `tsc --noEmit` for static type checking.
- Next.js production builds must pass before merging.
- Avoid `any` unless explicitly justified.
- Validate external API data.
- Keep presentation components separate from business logic.
- Never expose server-side secrets to browser code.

## 4. API Standards

- Use REST conventions.
- Maintain explicit request and response schemas.
- Validate all external inputs.
- Use consistent HTTP status codes.
- Return structured error responses.
- Document APIs through OpenAPI.
- Version APIs when breaking changes require it.
- Apply authentication and authorization at appropriate boundaries.
- Implement idempotency for operations that can create bookings or financial transactions.
- Never allow AI-generated instructions to bypass authorization.

## 5. Database Standards

- PostgreSQL is the authoritative transactional database.
- All schema changes must use Alembic migrations.
- Never modify production schemas manually.
- Use transactions for related financial and booking operations.
- Define appropriate foreign keys and constraints.
- Store timestamps in UTC.
- Add indexes based on actual query requirements.
- Never commit database files or production data.
- Maintain backup and restoration procedures.
- Test migrations before production deployment.

## 6. Financial Integrity

- Never use binary floating-point arithmetic for monetary calculations.
- Use Python Decimal for monetary calculations.
- Define currency precision explicitly.
- Store monetary values using appropriate database NUMERIC types.
- Record currency alongside monetary amounts.
- Make pricing calculations deterministic and reproducible.
- Record calculation inputs and pricing rule versions.
- Prevent duplicate payment and booking operations through idempotency controls.
- Maintain auditable financial records.
- AI-generated values must never directly determine payable amounts.
- Financial calculations must be independently testable.

## 7. Booking Integrity

- Implement explicit booking state transitions.
- Validate every state transition.
- Maintain supplier references and booking confirmations.
- Handle retries and duplicate requests safely.
- Require human approval before consequential booking and payment actions.
- Record relevant actions in an audit trail.
- Handle supplier timeouts and partial failures explicitly.
- Never assume a supplier booking succeeded without confirmation.

## 8. AI Engineering

- Keep prompts and model configurations version-controlled.
- Validate AI outputs against defined schemas.
- Treat external supplier content as untrusted input.
- Never allow AI output to bypass authorization.
- Record model, prompt and configuration versions.
- Support AI provider abstraction.
- Require human approval for consequential actions.
- Do not expose credentials or unnecessary customer information to models.
- Separate AI recommendations from deterministic business calculations.
- Maintain traceability for AI-generated recommendations.

## 9. Security

- Follow least-privilege access.
- Never hardcode credentials.
- Use environment-specific configuration.
- Validate and sanitize external input.
- Protect authentication and session mechanisms.
- Apply appropriate rate limits.
- Avoid logging passwords, tokens, payment credentials or sensitive personal information.
- Review dependency vulnerabilities regularly.
- Maintain separate Development and Production credentials and secrets.
- Never store Production secrets on the Development workstation.
- CI must use isolated test credentials and disposable resources, never Production credentials or data.
- Protect GitHub repositories and deployment credentials.
- Never commit `.env` files or private keys.

## 10. Testing

### Backend

- Unit tests for business logic.
- Integration tests for database and external service boundaries.
- API tests for endpoint behavior.
- Tests for financial calculations and rounding boundaries.
- Tests for booking state transitions.
- Tests for authorization boundaries.
- Use isolated test data.
- Treat warnings as errors.
- Never run destructive tests against production.

### Frontend

- Biome lint and formatting checks.
- TypeScript type checking.
- Production build validation.
- Unit tests using the established frontend testing framework.
- Browser-based end-to-end tests using Playwright.

### Testing principles

- Test critical business logic independently.
- Test failure scenarios and edge cases.
- Avoid relying exclusively on successful-path tests.
- Never run destructive tests against production.

## 11. Standard Developer Quality Gates

The following root-level commands are the standard verification entry points.

### Frontend

`pnpm run check:web`

Performs:
1. Biome checks.
2. TypeScript type checking.
3. Next.js production build.

### Backend

`pnpm run check:api`

Performs:
1. UV lockfile consistency.
2. Pytest with warnings treated as errors.
3. Ruff linting.
4. Ruff formatting verification.
5. Mypy strict type checking.

Both commands must pass before changes are considered ready for merging.

## 12. Code Review and Git

- All changes must go through pull requests.
- Direct commits to protected main are prohibited.
- Require successful CI checks.
- Require at least one independent approval before merging.
- Review security, financial integrity and database changes carefully.
- Keep pull requests focused and reasonably small.
- Do not commit generated build output, secrets or local runtime data.
- Use meaningful commit messages.
- Maintain traceability between requirements, issues, pull requests and releases.

## 13. Documentation

- Document significant architectural decisions through ADRs.
- Maintain setup and development instructions.
- Document operational and recovery procedures.
- Update documentation when system behavior changes.
- Keep configuration examples synchronized with actual application requirements.
- Document environment setup, deployment and rollback procedures.
- Maintain a technical handover at each major milestone boundary.

## 14. Infrastructure and Deployment

- Use Docker and Docker Compose for local development.
- Maintain exactly two permanent application environments initially: Development and Production.
- Development runs locally; Production runs on separately managed infrastructure.
- Automated CI testing uses isolated, disposable resources and is not a permanent environment.
- Do not provision permanent QA or staging infrastructure unless justified and approved through an ADR.
- Never use the development workstation as production infrastructure.
- Store deployment configuration in version control.
- Keep secrets outside source control.
- Automate build, test and deployment checks through CI/CD.
- Maintain rollback procedures.
- Monitor application health, errors and infrastructure capacity.

## 15. Dependency and Release Management

- Commit dependency lockfiles.
- Avoid unreviewed automatic dependency upgrades.
- Review security advisories and dependency vulnerabilities.
- Test dependency updates before merging.
- Use explicit release versions.
- Maintain release notes.
- Keep AI model and prompt versions traceable to releases.
