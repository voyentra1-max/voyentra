# Voyentra

AI-powered, supplier-neutral travel planning and booking platform.

## Vision

Voyentra researches, compares, plans and facilitates travel bookings across flights, accommodation, activities, transfers and itineraries.

Customers receive three package options:

- Relaxed
- Balanced
- Budget

## Engineering Principles

- Modular monolith before microservices.
- Local-first development.
- Minimize infrastructure and operating costs.
- Docker Compose for local services.
- Deterministic financial calculations.
- Explicit booking state management.
- AI-assisted research and recommendations.
- Human approval before consequential booking and payment actions.
- Supplier API and commercial agreement compliance.
- Production infrastructure isolated from developer workstations.

## Application Environments

Voyentra maintains two permanent application environments initially:

- **Development:** Local Docker Compose environment using non-production data and credentials.
- **Production:** Separately managed live infrastructure with isolated databases, storage, credentials and secrets.

Automated testing runs through GitHub Actions using isolated, disposable resources where required. CI testing is not a permanent application environment.

Permanent QA and staging environments are deferred until justified by operational requirements and approved through an Architecture Decision Record.

See [ADR-0003](docs/architecture/adr/0003-environment-strategy.md) for the accepted environment strategy.

## Repository Structure

| Path              | Purpose                             |
| ----------------- | ----------------------------------- |
| apps/api          | Backend application                 |
| apps/web          | Customer-facing frontend            |
| tests/unit        | Unit tests                          |
| tests/integration | Integration tests                   |
| tests/e2e         | End-to-end tests                    |
| infra/docker      | Docker development infrastructure   |
| infra/deployment  | Deployment configuration            |
| docs/architecture | Architecture documentation          |
| docs/operations   | Operational procedures              |
| docs/security     | Security policies                   |
| scripts           | Development and maintenance scripts |
| .github/workflows | CI/CD workflows                     |

## Security

- Never commit credentials, private keys or production secrets.
- Never commit customer personal information.
- Never commit database contents or backups.
- Never commit downloaded AI model weights.
- Use environment-specific configuration.
- Require human approval for consequential booking and payment actions.

## Development Status

Milestone 1: Workstation and Infrastructure — Complete.

Milestone 2: Codebase and Release Management — In Progress.

Application development has not yet started.

## License

Proprietary. All rights reserved.

Copyright belongs to the applicable Voyentra business entity or its lawful intellectual-property owner, subject to incorporation and legal documentation.
