# ADR-0002: Modular Monolith and Domain Boundaries

- Status: Accepted
- Date: 3 December 2026
- Decision Owner: Principal Technology Architect

## 1. Context

Voyentra is an AI-powered, supplier-neutral travel planning and booking
facilitation platform.

The platform will coordinate customer requests, supplier research,
itinerary planning, quotations, payments and bookings.

The initial engineering team and operating budget require a maintainable
architecture with low infrastructure and operational overhead.

The system must nevertheless support future growth, additional suppliers,
AI agents, transaction processing and increased customer demand.

## 2. Decision

Adopt a modular monolith architecture.

The initial deployment consists of:

- One Next.js frontend.
- One FastAPI backend application.
- One PostgreSQL transactional database.
- Logical business domains within the backend.
- Supplier adapters for external travel providers.
- AI provider and orchestration boundaries.

Business domains remain logically independent without requiring separate
deployments.

## 3. Domain Boundaries

The initial logical domains are:

1. Identity and Access
2. Customers
3. Trip Requests
4. Destination Research
5. Itinerary Planning
6. Suppliers
7. Pricing
8. Quotations
9. Bookings
10. Payments
11. Cancellations
12. AI Orchestration
13. Notifications
14. Audit

Each domain owns its business rules and public application interfaces.

Domains must not depend on another domain's private implementation.

Cross-domain interactions must use explicit interfaces and avoid
circular dependencies.

## 4. Alternatives Considered

### Microservices

Rejected for the initial implementation.

Reasons:
- Higher infrastructure and hosting costs.
- Distributed transaction complexity.
- More deployment and monitoring overhead.
- Increased operational burden for a small engineering team.

### Serverless-first distributed architecture

Deferred.

It may be useful for selected workloads later, but introducing it
throughout the initial platform would increase complexity.

### Monolithic application without domain boundaries

Rejected.

It would create excessive coupling between supplier integrations,
financial operations, AI orchestration and booking workflows.

## 5. Mandatory Engineering Constraints

- Financial calculations must be deterministic.
- PostgreSQL is the authoritative transactional data store.
- Supplier implementations must use provider adapters.
- AI output must be validated before application use.
- AI agents cannot directly own or modify transactional records.
- Booking and payment state transitions must be explicit.
- Consequential actions require controlled authorization and approval.
- External operations must handle retries, duplicate requests and timeouts.
- Significant architecture changes require an ADR.

Issued quotations and financial records must preserve historical
auditability rather than silently rewriting prior transaction details.

## 6. Consequences

Positive:
- Lower initial infrastructure costs.
- Simpler local development and deployment.
- Clear business ownership boundaries.
- Easier automated testing.
- A path to independent workload scaling.

Trade-offs:
- Domain boundaries require engineering discipline.
- The application must avoid becoming a tightly coupled monolith.
- Shared database access requires clear ownership and migration controls.

## 7. Conditions for Reconsideration

Reconsider the architecture when measurable evidence demonstrates:

- A domain requires independent scaling.
- A workload needs a separate availability or security boundary.
- Deployment coupling materially slows delivery.
- Background workloads require independent execution capacity.
- Supplier integration workloads create resource contention.
- Operational requirements justify separate services.

A microservice must solve a demonstrated problem, not merely anticipate
hypothetical future scale.

## 8. Related Documents

- ADR-0001: Voyentra Initial Technology Stack
- VOYENTRA_ARCHITECTURE.md
- ENGINEERING_STANDARDS.md
