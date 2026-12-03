# ADR-0001: Voyentra Initial Technology Stack

- Status: Accepted
- Date: 2026-12-03
- Decision Owner: Principal Technology Architect

## Context

Voyentra requires a cost-efficient, maintainable and scalable platform for AI-assisted travel research, supplier comparison, itinerary generation, quotation management and booking facilitation.

The initial engineering approach must minimize infrastructure complexity while preserving a path to production scale.

## Architecture Decision

### Backend

- Language: Python
- API framework: FastAPI
- Validation: Pydantic
- ORM: SQLAlchemy 2.x
- Database migrations: Alembic
- Package management: uv
- Testing: pytest

### Frontend

- Framework: Next.js
- Language: TypeScript
- Styling: Tailwind CSS
- Package management: pnpm
- Unit/component testing: Vitest
- Browser testing: Playwright

### Data and Infrastructure

- Primary database: PostgreSQL
- Local infrastructure: Docker Engine and Docker Compose
- CI/CD: GitHub Actions
- API contract: OpenAPI
- Source control: Git and private GitHub repository

## Architectural Principles

1. Begin with a modular monolith.
2. Separate business capabilities into clearly defined modules.
3. Keep financial calculations deterministic.
4. Treat PostgreSQL as the authoritative transactional data store.
5. Enforce explicit booking and payment state transitions.
6. Require human approval for consequential booking and payment actions.
7. Abstract AI model providers to avoid vendor lock-in.
8. Keep supplier integrations behind defined interfaces.
9. Separate development, testing, staging and production.
10. Minimize infrastructure and recurring operating costs.

## Explicitly Deferred

The following technologies are not approved for initial implementation without further justification:

- Kubernetes
- Microservices
- Redis
- Kafka
- Dedicated AI model servers
- Complex distributed orchestration systems

## Consequences

The selected stack supports rapid development, automated testing, transactional data integrity and future horizontal scaling.

The architecture must be reviewed when actual traffic, supplier integration complexity, operational requirements or performance measurements justify changes.

## Approval

Approved as Voyentra's initial engineering technology baseline.

## Supersession Note

The environment-separation requirement in Architectural Principle 9 is superseded by ADR-0003, which establishes Development and Production as the two permanent application environments initially. Automated CI testing uses isolated, disposable resources and does not constitute a permanent environment.

All other decisions in this ADR remain accepted.
