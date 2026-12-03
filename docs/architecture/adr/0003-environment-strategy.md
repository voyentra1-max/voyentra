# ADR-0003: Two-Environment Strategy

- Status: Accepted
- Date: 2026-12-03
- Decision Owner: Principal Technology Architect

## Context

Voyentra is being developed with a cost-conscious, local-first approach. Maintaining multiple permanent deployment environments would increase infrastructure costs, configuration complexity, operational overhead and maintenance requirements before the platform has a demonstrated need for them.

The initial architecture must provide strong isolation between local development and live customer operations without introducing unnecessary permanent environments.

ADR-0001 principle 9 originally specified separate development, testing, staging and production environments. This decision revises that environment strategy while preserving the remainder of ADR-0001.

## Decision

Voyentra will maintain exactly two permanent application environments initially:

1. **Development**
2. **Production**

A separate permanent QA, testing or staging deployment will not be provisioned initially.

### 1. Development Environment

- Runs locally on the development workstation using Docker Compose.
- Uses a dedicated local PostgreSQL database and development credentials.
- Uses synthetic, sample or otherwise non-production data.
- Uses supplier and payment-provider sandbox integrations wherever available.
- Must not contain production credentials or unrestricted production customer data.
- Supports application development, debugging and local integration testing.

### 2. Production Environment

- Runs on separately managed production infrastructure.
- Uses a separate production database, storage, credentials and secrets.
- Uses production supplier and payment-provider integrations.
- Handles real customer information and live transactions.
- Is not hosted on or dependent on the developer's workstation.
- Access is restricted through least-privilege controls and audited operational procedures.

### 3. Automated Testing and CI

Testing is an execution activity, not a permanent application environment.

GitHub Actions will execute automated quality checks and tests using isolated, disposable resources as required. For example, integration tests may provision a temporary PostgreSQL service for the duration of a workflow job.

These resources must be isolated from Development and Production and discarded after the job completes.

CI must never use production credentials, production databases or real customer data.

### 4. Configuration and Secrets

- Shared application defaults remain in version-controlled code.
- Environment-specific runtime configuration is injected at deployment or runtime.
- Development and Production credentials and secrets must be separate.
- Production secrets must never be stored on the development workstation or committed to source control.
- Backend configuration will use the established Pydantic Settings dependency.
- Frontend runtime/build configuration will use appropriately scoped Next.js environment variables.
- Public frontend variables must never contain secrets.
- Configuration implementation and validation are part of the environment-separation workstream.

### 5. Release Flow

The initial release flow is:

1. Developer works on a feature branch in Development.
2. Changes are submitted through a pull request.
3. GitHub Actions executes automated quality checks and tests.
4. Approved changes are merged into the main branch.
5. A controlled release process deploys the approved version to Production.
6. Production health and release outcome are verified.

Temporary pre-production validation may be used when a particular release risk justifies it. This does not create a permanent staging environment.

### 6. Future QA Environment

A permanent QA environment may be introduced later if demonstrated operational or business requirements justify it.

Potential triggers include:

- Multiple developers or teams requiring shared validation.
- Complex supplier integrations requiring persistent end-to-end testing.
- Formal QA approval gates.
- Release frequency or risk that cannot be managed adequately through local development and CI.
- Regulatory, contractual or operational requirements.

Introducing QA or another permanent environment requires a documented architectural decision, security review, cost assessment and updates to the project Kanban and operational documentation.

## Alternatives Considered

### Four permanent environments

Development, QA, staging and production would provide additional separation but introduce unnecessary cost and operational complexity at the current stage.

Rejected for the initial architecture.

### Three permanent environments

Development, staging and production would add a shared pre-production deployment. Current requirements do not justify maintaining it permanently.

Rejected for the initial architecture.

### Two permanent environments

Development and Production, supported by isolated automated CI testing.

Accepted as the simplest approach that provides the required separation and release controls.

## Consequences

### Positive

- Lower infrastructure and operating costs.
- Fewer environments to configure, secure and maintain.
- Clear separation between local development and live operations.
- Automated testing remains available through disposable CI resources.
- A documented path exists to introduce QA when justified.

### Trade-offs

- Shared persistent QA testing is not available initially.
- Release validation must rely on automated CI, local verification and controlled production deployment.
- More formal pre-production validation may require temporary infrastructure when release risk increases.

## Security Implications

- Development and Production must not share credentials, databases or storage.
- Production customer data must not be copied into Development or CI.
- Production access must be restricted and auditable.
- CI credentials must have the minimum permissions required.
- Disposable test resources must be isolated and destroyed after use.

## Supersession

This ADR supersedes only principle 9 of ADR-0001, which specified separate development, testing, staging and production environments.

All other decisions in ADR-0001 remain accepted.

## Review Conditions

Review this decision when team size, release risk, supplier integration complexity, regulatory requirements or operational needs demonstrate that an additional permanent environment is justified.
