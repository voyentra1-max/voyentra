# Voyentra System Architecture

**Status:** Approved initial architecture baseline
**Architecture:** Modular monolith
**Owner:** Principal Technology Architect
**Last updated:** 3 December 2026

## 1. Purpose

Voyentra is an AI-powered, supplier-neutral travel planning and booking facilitation platform.

It researches travel options, compares suppliers, builds itineraries, prepares quotations and facilitates bookings.

Customers receive three package approaches:
- Relaxed
- Balanced
- Budget

## 2. Initial System Architecture

The initial system consists of:

- Next.js customer-facing web application.
- FastAPI backend modular monolith.
- PostgreSQL transactional database.
- Supplier integration adapters.
- AI orchestration and model-provider adapters.
- Background processing when operationally required.

The backend initially remains one deployable application. Business domains are logically separated inside that application.

## 3. Backend Business Domains

| Domain | Responsibility |
|---|---|
| Identity and Access | Authentication, authorization and roles |
| Customers | Customer profiles and preferences |
| Trip Requests | Structured travel requirements |
| Destination Research | Destination information and research |
| Itinerary Planning | Itinerary generation and management |
| Suppliers | External travel supplier integrations |
| Pricing | Deterministic pricing, taxes, fees and currency |
| Quotations | Relaxed, Balanced and Budget proposals |
| Bookings | Supplier booking lifecycle and confirmation |
| Payments | Payment records, reconciliation and refunds |
| Cancellations | Cancellation workflows and policy application |
| AI Orchestration | Agent coordination, tools and model providers |
| Notifications | Customer and operational communications |
| Audit | Traceability of consequential business actions |

These are logical business boundaries, not separate microservices.

## 4. Backend Dependency Rules

1. API routes validate requests and invoke application services.
2. Business rules belong to their owning domain.
3. Domain logic must not depend on HTTP frameworks.
4. Database access follows explicit persistence boundaries.
5. Supplier implementations remain behind supplier adapters.
6. AI providers remain behind model-provider interfaces.
7. Cross-domain interactions use public application interfaces.
8. Domains must not import another domain's private implementation.
9. Circular dependencies are prohibited.
10. Avoid abstractions without a concrete requirement.

## 5. Frontend Architecture

The frontend uses feature-oriented organization:

- app/: Next.js routes and layouts.
- features/: customer-facing business capabilities.
- components/: reusable interface components.
- lib/: shared frontend utilities and API client.
- types/: types not generated from the API contract.

FastAPI OpenAPI is the authoritative API contract.
Generated TypeScript types should be used where practical.

## 6. Supplier Integration Architecture

Supplier integrations use provider adapters.

Future integration categories include:

- Flights
- Hotels
- Transfers
- Activities and attractions
- Travel experiences

The core application must not depend on supplier-specific request formats,
authentication mechanisms or response structures.

Adapters translate supplier-specific data into normalized internal models.

Supplier API permissions, commercial terms, rate limits and booking
conditions must be respected.

## 7. AI Architecture

AI orchestration coordinates research, comparison and itinerary preparation.

Rules:

- AI output is untrusted until validated.
- AI agents do not own transactional business records.
- AI agents cannot directly modify payment or booking records.
- Financial calculations are deterministic.
- Tool access follows least privilege.
- Consequential actions require controlled approval.
- Prompts, models and tool configurations must be versioned.
- Agent execution must be traceable.

## 8. Financial and Booking Integrity

PostgreSQL is the authoritative transactional data store.

Financial calculations use deterministic application logic and
appropriate decimal arithmetic.

The platform must distinguish:

- Research results
- Proposed travel components
- Customer quotations
- Customer payment status
- Supplier booking status
- Supplier confirmation
- Customer booking confirmation
- Cancellation and refund status

A successful customer payment does not automatically mean a supplier
booking is confirmed.

Booking and payment state transitions must be explicit, validated
and auditable.

External operations must account for timeouts, duplicate requests,
retries and partial failures.

## 9. Data Ownership

The database is authoritative for:

- Customer records
- Trip requests
- Itineraries and selected components
- Quotations and pricing breakdowns
- Payment and refund records
- Supplier booking references and booking status
- Cancellation records
- Audit events

AI conversation history is not an authoritative transactional record.

## 10. Database and API

- PostgreSQL is the initial relational database.
- SQLAlchemy handles persistence.
- Alembic manages schema migrations.
- FastAPI exposes versioned APIs under /api/v1.
- Pydantic validates requests and responses.
- OpenAPI provides API documentation.
- Health and readiness endpoints are distinct.
- Authentication and authorization are enforced server-side.

Schema changes use versioned migrations. Backups and restore procedures
must be tested. Destructive migrations require a recovery plan.

## 11. Security

- Never commit credentials or production secrets.
- Separate secrets by environment.
- Apply least-privilege access.
- Protect customer and supplier data.
- Avoid logging sensitive customer information.
- Audit consequential operations.
- Review dependencies and container images.
- Do not copy production customer data into development environments
  without approved sanitization.

## 12. Environment Strategy

Voyentra maintains two permanent application environments initially:

### Development
- Runs locally using Docker Compose.
- Uses a dedicated local database and development-only credentials.
- Uses synthetic or non-production data.
- Uses supplier and payment-provider sandbox integrations wherever available.
- Must never contain production secrets.

### Production
- Runs on separately managed production infrastructure.
- Uses a separate database, storage, credentials and secrets.
- Handles real customer data and live supplier/payment operations.
- Is not hosted on or dependent on the developer workstation.
- Access is restricted and auditable.

### CI testing
- GitHub Actions executes automated checks and tests using isolated,
  disposable resources where required.
- CI test resources are not a permanent application environment.
- CI must never access production databases, credentials or customer data.
- Temporary test resources must be discarded after the workflow completes.

A permanent QA or staging environment is deferred. It may be introduced
only when justified by operational requirements and approved through an ADR.

Environment-specific configuration is injected at runtime or deployment.
Backend configuration uses Pydantic Settings; frontend configuration uses
appropriately scoped Next.js environment variables. Public frontend variables
must never contain secrets.

See ADR-0003 for the accepted environment decision.

## 13. Deployment Evolution

Initial deployment remains simple and cost-efficient.

Future components may include:

- Background workers
- Scheduled research workers
- Supplier integration workers
- AI orchestration workers

These are not initial infrastructure requirements.

Microservices, Kubernetes, Kafka, Redis and dedicated model servers
remain deferred until measurable requirements justify their cost.

## 14. Target Repository Organization

The intended repository structure is:

apps/
  api/
    voyentra_api/
      api/
      core/
      infrastructure/
      modules/
      shared/
  web/
    src/
      app/
      features/
      components/
      lib/
      types/

docs/
  architecture/
  development/
  operations/
  security/

infra/
  docker/
  deployment/

scripts/

tests/
  unit/
  integration/
  e2e/

Directories and modules are introduced when implementation begins,
not created speculatively.

## 15. Architecture Change Control

Significant architectural decisions must be recorded as ADRs.

Each ADR documents:

- Context
- Decision
- Alternatives
- Consequences
- Security implications
- Review conditions

The architecture evolves based on actual product requirements,
measured performance, supplier constraints and operational experience.
