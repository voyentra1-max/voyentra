# Voyentra — Master Project Kanban























































- **Document status:** Canonical — generated from structured registers
- **Owner:** Project Owner / Principal Technology Architect
- **Original tracker revision date:** 3 December 2026
- **Canonical tracker generated:** 2026-12-05T21:10:57Z
- **Canonical authority:** `docs/kanban/tasks.json` and `docs/kanban/milestones.json` are canonical; this Markdown file is generated output.
- **Source Git HEAD:** `3924cb8e6281608cd293e0bc2cb45bc6430fba69`
- **Source Markdown SHA-256:** `d4ecec46afc4a2f2df9dd57c84341b97869528f7dbc61a63a972652197227356`
- **Canonical task register SHA-256:** `e544eb26d769b2ac55812997314ce52c0054732755e9cb5d20f46b3985252858`
- **Canonical milestone register SHA-256:** `ed2f80f5f4595df154aed6b0369d078e8ccb8f4f85df0de885ebaf28fe72200f`

## 1. Project Delivery Rules

1. Deliver milestones sequentially.
2. Complete and verify the current milestone before starting the next.
3. Work through feature branches and pull requests; do not commit routine changes directly to `main`.
4. Required CI checks must pass before merging.
5. Update this Kanban when work starts, changes status or is completed.
6. Record significant architecture decisions in ADRs.
7. Do not mark work complete until implementation and verification evidence exist.
8. Keep infrastructure and operating costs proportionate to demonstrated requirements.
9. Maintain a technical handover at every major milestone boundary.

## 2. Environment Policy

Voyentra will maintain **two permanent application environments initially**:

| Environment | Purpose | Initial implementation |
|---|---|---|
| Development | Application development, debugging and local integration | Local Docker Compose on the development workstation |
| Production | Live customer-facing application and operations | Separately managed production infrastructure |

### CI testing

- GitHub Actions runs automated quality checks and tests.
- CI may provision isolated, disposable resources, such as a temporary PostgreSQL service.
- CI test resources are not a permanent application environment.
- CI must not access Production credentials, databases or real customer data.
- Disposable resources must be destroyed after the workflow completes.

### Deferred environments

- No permanent QA environment initially.
- No permanent staging environment initially.
- QA or another additional environment may be introduced only when justified by operational, security, regulatory or release requirements.
- Any additional permanent environment requires an ADR, security and cost assessment, and an update to this Kanban.

**Environment decision:** `docs/architecture/adr/0003-environment-strategy.md`

**Superseded decision:** ADR-0003 supersedes only principle 9 of ADR-0001. All other ADR-0001 decisions remain accepted.

## 3. Milestone Overview

<!-- GENERATED: milestone-overview -->
| Milestone | Scope | Authority | Status | Tasks | Approved / Proposed |
|---|---|---|---|---:|---:|
| M1 | Workstation and Infrastructure | APPROVED | COMPLETE | 7 | 7 / 0 |
| M2 | Codebase and Release Management | APPROVED | IN_PROGRESS | 30 | 22 / 8 |
| M3 | Business Discovery and Product Definition | PROPOSED | NOT_STARTED | 22 | 0 / 22 |
| M4 | Core Platform and Product Development | PROPOSED | NOT_STARTED | 43 | 0 / 43 |
| M5 | Agentic AI Architecture and Governance | PROPOSED | NOT_STARTED | 32 | 0 / 32 |
| M6 | Supplier Integrations and Booking Operations | PROPOSED | NOT_STARTED | 30 | 0 / 30 |
| M7 | Business, Legal, Finance and Compliance | PROPOSED | NOT_STARTED | 30 | 0 / 30 |
| M8 | Website, UX and Customer Experience | PROPOSED | NOT_STARTED | 27 | 0 / 27 |
| M9 | Quality Engineering, Security and Validation | PROPOSED | NOT_STARTED | 42 | 0 / 42 |
| M10 | Production Readiness, Controlled Pilot and Launch | PROPOSED | NOT_STARTED | 27 | 0 / 27 |
| M11 | Production Operations, Maintenance and Evolution | PROPOSED | NOT_STARTED | 42 | 0 / 42 |

<!-- END GENERATED: milestone-overview -->
## 4. Milestone 1 — Workstation and Infrastructure

**Status: Complete**

- Ubuntu 26.04.1 LTS installed.
- Encrypted system and project storage configured.
- `/srv/voyentra` workspace established.
- Git, Docker Engine, Docker Compose, Python, uv, Node.js, npm, pnpm and Restic installed.
- Firewall and unattended security updates configured.
- External backup procedure and restore verification completed.

The external WD Elements backup drive is protected operationally. Do not modify its existing data or structure during routine project work.

## 5. Milestone 2 — Codebase and Release Management

**Status: In Progress**

| ID | Workstream | Status | Notes |
|---|---|---|---|
| M2.01 | Private Git repository and ownership | Complete | Private GitHub repository created; local repository initialized, SSH verified and initial synchronization completed. |
| M2.02 | Repository architecture and structure | Complete | Modular-monolith structure and architecture decisions committed. |
| M2.03 | Coding standards and tooling | Complete | Backend/frontend standards and quality-check entry points established. |
| M2.04 | Branching and pull requests | Operational | Feature-branch and PR workflow documented. Native branch protection is unavailable under the current private-repository plan. |
| M2.05 | Docker development workflow | Complete | Local API, web and PostgreSQL services, persistence, health checks and hot reload verified. |
| M2.06 | Environment separation | In Progress | Two-environment policy and backend/frontend configuration complete; Development isolation validated. The informational static page is live on Cloudflare Pages; Production application infrastructure and runtime isolation remain pending. |
| M2.07 | CI/CD pipeline | In Progress | GitHub Actions quality checks and the Cloudflare Pages static site are operational; PR #14 preview passed. Automatic production redeployment after later main merges, the application backend, and its controlled Production safeguards remain pending verification. |
| M2.08 | Automated testing | In Progress | Initial API health integration test exists; broader test coverage remains pending. |
| M2.09 | Secrets management | In Progress | Initial handling policy recorded; local `.env` is ignored and mode `600`, and the static site has no secret requirements. Select and verify server-side secret storage when a backend feature is approved. |
| M2.10 | Database migrations and backups | In Progress | Initial migration and recovery policy recorded. No migration configuration, Production database, backup schedule, or restore rehearsal exists yet. |
| M2.11 | Versioning and release management | In Progress | Initial source-release policy is documented; no tagged product release or Production release workflow exists yet. |
| M2.12 | Rollback procedures | Not Started | Define and verify application and database recovery/rollback procedures. |
| M2.13 | Monitoring and alerts | Not Started | Define health monitoring, logs, metrics, alerting and incident visibility. |
| M2.14 | Dependency and security updates | Complete | Configuration is merged; Dependabot created five update PRs. PRs #12, #14, #15 and #16 were merged after required checks passed. PR #13 (PostgreSQL 18 to 19) remains open pending a verified major-version migration plan. |
| M2.15 | AI configuration versioning | In Progress | Initial policy is documented; runtime manifests, immutable ID enforcement and execution traceability await an approved AI capability. |
| M2.16 | Technical documentation and handover | Not Started | Complete operational documentation and milestone handover. |

### M2.06 — Environment separation subtasks

| Subtask | Description | Status |
|---|---|---|
| M2.06.01 | Approve and document two-environment strategy | Complete |
| M2.06.02 | Align architecture, README and engineering standards | Complete |
| M2.06.03 | Implement backend environment configuration and validation | Complete |
| M2.06.04 | Implement frontend environment configuration and validation | Complete |
| M2.06.05 | Validate Development/Production isolation requirements | Complete | Development container identities, network boundaries, localhost bindings, secret handling, file permissions and health checks verified; Production isolation requirements documented. |
| M2.06.06 | Document environment setup and operational controls | Complete | Docker Development setup, network boundaries, container security, bind-mount permissions, health checks and Production isolation requirements documented in docs/development/docker.md. |

M2.06 is not complete merely because the policy has been documented. Configuration, isolation and operational controls must also be implemented and verified.

### CI/CD and repository constraints

- Main branch: `main`.
- Private repository: `voyentra1-max/voyentra`.
- Squash merging is the approved merge strategy.
- Feature branches are deleted after merging.
- Both backend and frontend CI quality checks must pass.
- Until native branch protection is available, follow the documented manual safeguards.
- The initial CI workflow is not a Production deployment pipeline.

### Additional M2 Task Records (generated)

The following M2 task records were present in the structured candidate but did not have an individual task row in the existing Markdown tracker.

| Task ID | Workstream | Task | Priority | Status | Dependencies |
|---|---|---|---|---|---|
| `M2.GOV.01` | Technical Governance | Technical governance and decision authority | HIGH | NOT_STARTED | — |
| `M2.GOV.02` | Technical Governance | Architecture Decision Record (ADR) process | HIGH | NOT_STARTED | M2.GOV.01 |
| `M2.GOV.03` | Technical Governance | Engineering and coding standards governance | HIGH | NOT_STARTED | M2.03, M2.GOV.01 |
| `M2.GOV.04` | Technical Governance | Repository and contribution governance | HIGH | NOT_STARTED | M2.01, M2.04 |
| `M2.GOV.05` | Technical Governance | Code review and quality gate policy | HIGH | NOT_STARTED | M2.GOV.03, M2.GOV.04, M2.07 |
| `M2.GOV.06` | Technical Governance | Dependency governance and Software Bill of Materials | HIGH | NOT_STARTED | M2.14 |
| `M2.GOV.07` | Technical Governance | Technical debt register and remediation policy | MEDIUM | NOT_STARTED | M2.GOV.01, M2.GOV.03 |
| `M2.GOV.08` | Technical Governance | Engineering risk, assumption and decision registers | HIGH | NOT_STARTED | M2.GOV.01, M2.GOV.02 |

## 6. Future Milestones

The following M3–M11 roadmap is the proposed successor roadmap represented by the structured migration candidate. These milestones remain **PROPOSED** and **NOT_STARTED**. Their inclusion in this preview does not authorize execution. M3 execution remains gated by M2 completion and formal handover approval. Milestones are delivered sequentially.

<!-- GENERATED: future-roadmap -->
### M3 — Business Discovery and Product Definition

- **Authority:** PROPOSED
- **Status:** NOT_STARTED
- **Task records:** 22 (0 approved; 22 proposed)
- **Description:** Define Voyentra business vision, target segments, value proposition, supplier-neutral service model, MVP scope, customer operating model, commercial assumptions, KPIs, regulatory assumptions and approved business/requirements baseline.

#### M3 Task Register

| Task ID | Workstream | Task | Priority | Status | Dependencies |
|---|---|---|---|---|---|
| `M3.BA.01` | Business Analysis and Product Definition | Business vision and measurable objectives | HIGH | NOT_STARTED | — |
| `M3.BA.02` | Business Analysis and Product Definition | Customer segments and personas | HIGH | NOT_STARTED | M3.BA.01 |
| `M3.BA.03` | Business Analysis and Product Definition | Value proposition and market positioning | HIGH | NOT_STARTED | M3.BA.01, M3.BA.02 |
| `M3.BA.04` | Business Analysis and Product Definition | Business model and revenue assumptions | HIGH | NOT_STARTED | M3.BA.01, M3.BA.03 |
| `M3.BA.05` | Business Analysis and Product Definition | Travel service catalogue and scope boundaries | HIGH | NOT_STARTED | M3.BA.01 |
| `M3.BA.06` | Business Analysis and Product Definition | End-to-end customer and service operating model | CRITICAL | NOT_STARTED | M3.BA.05 |
| `M3.BA.07` | Business Analysis and Product Definition | Supplier-neutral research and recommendation policy | CRITICAL | NOT_STARTED | M3.BA.03, M3.BA.06 |
| `M3.BA.08` | Business Analysis and Product Definition | MVP scope and prioritisation | CRITICAL | NOT_STARTED | M3.BA.05, M3.BA.06 |
| `M3.BA.09` | Business Analysis and Product Definition | Competitor and market assessment | MEDIUM | NOT_STARTED | M3.BA.02, M3.BA.03 |
| `M3.BA.10` | Business Analysis and Product Definition | Operational feasibility and risk assessment | HIGH | NOT_STARTED | M3.BA.06, M3.BA.07, M3.BA.08 |
| `M3.BA.11` | Business Analysis and Product Definition | Business KPIs and management reporting | MEDIUM | NOT_STARTED | M3.BA.01, M3.BA.04, M3.BA.08 |
| `M3.BA.12` | Business Analysis and Product Definition | Business discovery approval and baseline | HIGH | NOT_STARTED | M3.BA.01, M3.BA.02, M3.BA.03, M3.BA.04, M3.BA.05, M3.BA.06, M3.BA.07, M3.BA.08, M3.BA.10, M3.BA.09, M3.BA.11 |
| `M3.REQ.01` | Requirements Engineering | Business Requirements Document (BRD) | HIGH | NOT_STARTED | M3.BA.12 |
| `M3.REQ.02` | Requirements Engineering | Software Requirements Specification (SRS) | HIGH | NOT_STARTED | M3.REQ.01 |
| `M3.REQ.03` | Requirements Engineering | Functional requirements catalogue | CRITICAL | NOT_STARTED | M3.REQ.02 |
| `M3.REQ.04` | Requirements Engineering | Non-functional requirements catalogue | CRITICAL | NOT_STARTED | M3.REQ.02 |
| `M3.REQ.05` | Requirements Engineering | User stories and acceptance criteria | HIGH | NOT_STARTED | M3.REQ.03, M3.REQ.04 |
| `M3.REQ.06` | Requirements Engineering | Use cases and end-to-end process flows | HIGH | NOT_STARTED | M3.BA.06, M3.REQ.03 |
| `M3.REQ.07` | Requirements Engineering | Requirements traceability matrix | HIGH | NOT_STARTED | M3.REQ.03, M3.REQ.04, M3.REQ.05 |
| `M3.REQ.08` | Requirements Engineering | Requirements change and scope control | HIGH | NOT_STARTED | M3.REQ.01, M3.REQ.02, M3.REQ.07 |
| `M3.REQ.09` | Requirements Engineering | Definition of Ready (DoR) | MEDIUM | NOT_STARTED | M3.REQ.05, M3.REQ.06, M3.REQ.08 |
| `M3.REQ.10` | Requirements Engineering | Definition of Done (DoD) | HIGH | NOT_STARTED | M3.REQ.04, M3.REQ.07, M3.REQ.08 |

### M4 — Core Platform and Product Development

- **Authority:** PROPOSED
- **Status:** NOT_STARTED
- **Task records:** 43 (0 approved; 43 proposed)
- **Description:** Build the modular-monolith platform, customer identity, travel requests, itinerary, quotation, pricing, booking and administration foundations.

#### M4 Task Register

| Task ID | Workstream | Task | Priority | Status | Dependencies |
|---|---|---|---|---|---|
| `M4.ADMIN.01` | Administration and Operations | Internal operations dashboard | HIGH | NOT_STARTED | M4.PLAT.02, M4.PLAT.04, M4.IDENTITY.04 |
| `M4.ADMIN.02` | Administration and Operations | Customer administration | HIGH | NOT_STARTED | M4.IDENTITY.03, M4.IDENTITY.04 |
| `M4.ADMIN.03` | Administration and Operations | Quotation administration | HIGH | NOT_STARTED | M4.QUOTE.08, M4.QUOTE.09 |
| `M4.ADMIN.04` | Administration and Operations | Booking administration | CRITICAL | NOT_STARTED | M4.COMM.05, M4.IDENTITY.04 |
| `M4.ADMIN.05` | Administration and Operations | User and permission administration | HIGH | NOT_STARTED | M4.IDENTITY.04 |
| `M4.ADMIN.06` | Administration and Operations | Administrative audit logs | CRITICAL | NOT_STARTED | M4.PLAT.05, M4.IDENTITY.04, M4.COMM.08 |
| `M4.COMM.01` | Commercial, Payment and Booking Foundations | Pricing engine | CRITICAL | NOT_STARTED | M3.BA.04, M3.BA.08, M3.REQ.02, M4.PLAT.05 |
| `M4.COMM.02` | Commercial, Payment and Booking Foundations | Tax calculation interfaces | CRITICAL | NOT_STARTED | M3.BA.04, M3.BA.10, M3.REQ.04 |
| `M4.COMM.03` | Commercial, Payment and Booking Foundations | Service fee calculation | HIGH | NOT_STARTED | M3.BA.04, M3.BA.05, M3.REQ.03 |
| `M4.COMM.04` | Commercial, Payment and Booking Foundations | Foreign exchange handling | HIGH | NOT_STARTED | M3.REQ.04, M4.PLAT.05 |
| `M4.COMM.05` | Commercial, Payment and Booking Foundations | Booking lifecycle state machine | CRITICAL | NOT_STARTED | M4.PLAT.05, M3.REQ.03 |
| `M4.COMM.06` | Commercial, Payment and Booking Foundations | Payment provider abstraction | CRITICAL | NOT_STARTED | M3.BA.04, M3.REQ.04, M4.PLAT.04 |
| `M4.COMM.07` | Commercial, Payment and Booking Foundations | Cancellation and refund domain models | HIGH | NOT_STARTED | M4.COMM.05, M3.BA.05, M3.REQ.04 |
| `M4.COMM.08` | Commercial, Payment and Booking Foundations | Financial audit trail | CRITICAL | NOT_STARTED | M4.PLAT.05, M4.COMM.01, M4.COMM.05, M3.REQ.07 |
| `M4.IDENTITY.01` | Identity and Customer | Authentication foundation | CRITICAL | NOT_STARTED | M4.PLAT.01, M4.PLAT.02, M4.PLAT.05 |
| `M4.IDENTITY.02` | Identity and Customer | Customer registration | HIGH | NOT_STARTED | M4.IDENTITY.01 |
| `M4.IDENTITY.03` | Identity and Customer | Customer profile management | HIGH | NOT_STARTED | M4.IDENTITY.02 |
| `M4.IDENTITY.04` | Identity and Customer | Role-based access control | CRITICAL | NOT_STARTED | M4.IDENTITY.01, M4.PLAT.02 |
| `M4.IDENTITY.05` | Identity and Customer | Customer travel preferences | MEDIUM | NOT_STARTED | M4.IDENTITY.03, M3.BA.02, M3.BA.06 |
| `M4.IDENTITY.06` | Identity and Customer | Travel history and saved trips | MEDIUM | NOT_STARTED | M4.IDENTITY.03, M4.TRAVEL.01 |
| `M4.IDENTITY.07` | Identity and Customer | Account privacy and consent controls | CRITICAL | NOT_STARTED | M4.IDENTITY.03, M3.REQ.04, M3.REQ.07 |
| `M4.PLAT.01` | Platform Architecture | Modular-monolith application architecture | HIGH | NOT_STARTED | M3.REQ.01, M3.REQ.02, M3.REQ.04 |
| `M4.PLAT.02` | Platform Architecture | Backend domain module structure | HIGH | NOT_STARTED | M4.PLAT.01 |
| `M4.PLAT.03` | Platform Architecture | Frontend application structure | HIGH | NOT_STARTED | M4.PLAT.01 |
| `M4.PLAT.04` | Platform Architecture | API conventions and contract standards | HIGH | NOT_STARTED | M4.PLAT.01, M3.REQ.02 |
| `M4.PLAT.05` | Platform Architecture | Data architecture and ownership | CRITICAL | NOT_STARTED | M4.PLAT.01, M3.REQ.02, M3.REQ.07 |
| `M4.PLAT.06` | Platform Architecture | Application error handling and resilience | HIGH | NOT_STARTED | M4.PLAT.01, M4.PLAT.02, M4.PLAT.04 |
| `M4.QUOTE.01` | Research, Itinerary and Quotation | Supplier search orchestration interfaces | CRITICAL | NOT_STARTED | M4.PLAT.04, M4.PLAT.05, M6.INTEGRATION.01 |
| `M4.QUOTE.02` | Research, Itinerary and Quotation | Travel component domain models | HIGH | NOT_STARTED | M4.PLAT.05, M3.REQ.02 |
| `M4.QUOTE.03` | Research, Itinerary and Quotation | Flight offer normalization | HIGH | NOT_STARTED | M4.QUOTE.02, M6.INTEGRATION.03 |
| `M4.QUOTE.04` | Research, Itinerary and Quotation | Accommodation offer normalization | HIGH | NOT_STARTED | M4.QUOTE.02, M6.INTEGRATION.04 |
| `M4.QUOTE.05` | Research, Itinerary and Quotation | Activity and transfer offer models | MEDIUM | NOT_STARTED | M4.QUOTE.02, M6.INTEGRATION.05, M6.INTEGRATION.06 |
| `M4.QUOTE.06` | Research, Itinerary and Quotation | Itinerary domain model | HIGH | NOT_STARTED | M4.QUOTE.02, M4.TRAVEL.01 |
| `M4.QUOTE.07` | Research, Itinerary and Quotation | Package comparison engine | CRITICAL | NOT_STARTED | M4.QUOTE.03, M4.QUOTE.04, M4.QUOTE.05, M4.QUOTE.06 |
| `M4.QUOTE.08` | Research, Itinerary and Quotation | Quotation generation | CRITICAL | NOT_STARTED | M4.QUOTE.06, M4.QUOTE.07, M4.COMM.01, M4.COMM.03 |
| `M4.QUOTE.09` | Research, Itinerary and Quotation | Quotation versioning and validity | HIGH | NOT_STARTED | M4.QUOTE.08 |
| `M4.QUOTE.10` | Research, Itinerary and Quotation | Customer quotation approval | HIGH | NOT_STARTED | M4.QUOTE.08, M4.QUOTE.09, M4.ADMIN.03 |
| `M4.TRAVEL.01` | Travel Enquiry and Request | Travel enquiry creation | CRITICAL | NOT_STARTED | M4.PLAT.04, M4.PLAT.05, M3.REQ.03 |
| `M4.TRAVEL.02` | Travel Enquiry and Request | Destination and date capture | HIGH | NOT_STARTED | M4.TRAVEL.01 |
| `M4.TRAVEL.03` | Travel Enquiry and Request | Traveller and passenger information | HIGH | NOT_STARTED | M4.TRAVEL.01, M3.REQ.04 |
| `M4.TRAVEL.04` | Travel Enquiry and Request | Budget and preference capture | HIGH | NOT_STARTED | M4.TRAVEL.01, M4.IDENTITY.05, M3.BA.02 |
| `M4.TRAVEL.05` | Travel Enquiry and Request | Special requirements capture | HIGH | NOT_STARTED | M4.TRAVEL.01, M3.REQ.04 |
| `M4.TRAVEL.06` | Travel Enquiry and Request | Travel enquiry lifecycle | HIGH | NOT_STARTED | M4.TRAVEL.01, M4.TRAVEL.02, M4.TRAVEL.03, M4.TRAVEL.04, M4.TRAVEL.05 |

### M5 — Agentic AI Architecture and Governance

- **Authority:** PROPOSED
- **Status:** NOT_STARTED
- **Task records:** 32 (0 approved; 32 proposed)
- **Description:** Build governed AI orchestration, specialist research, recommendation, evidence, evaluation, security and human-approval capabilities.

#### M5 Task Register

| Task ID | Workstream | Task | Priority | Status | Dependencies |
|---|---|---|---|---|---|
| `M5.AIARCH.01` | AI Architecture | Agent architecture and boundaries | CRITICAL | NOT_STARTED | M4.PLAT.01, M3.REQ.04, M3.REQ.07 |
| `M5.AIARCH.02` | AI Architecture | AI orchestration service | CRITICAL | NOT_STARTED | M5.AIARCH.01, M4.PLAT.02, M4.PLAT.04 |
| `M5.AIARCH.03` | AI Architecture | Agent contracts and schemas | HIGH | NOT_STARTED | M5.AIARCH.01, M3.REQ.02 |
| `M5.AIARCH.04` | AI Architecture | Shared context and state management | HIGH | NOT_STARTED | M5.AIARCH.02, M4.PLAT.05 |
| `M5.AIARCH.05` | AI Architecture | AI tool registry | HIGH | NOT_STARTED | M5.AIARCH.01, M5.AIARCH.03 |
| `M5.AIARCH.06` | AI Architecture | Model provider abstraction | HIGH | NOT_STARTED | M5.AIARCH.01, M3.REQ.04 |
| `M5.AIGOV.01` | AI Safety and Governance | Model approval and versioning | CRITICAL | NOT_STARTED | M5.AIARCH.06 |
| `M5.AIGOV.02` | AI Safety and Governance | Prompt and instruction versioning | HIGH | NOT_STARTED | M5.AIARCH.03 |
| `M5.AIGOV.03` | AI Safety and Governance | AI test and regression framework | CRITICAL | NOT_STARTED | M5.AIARCH.02, M5.AIARCH.03 |
| `M5.AIGOV.04` | AI Safety and Governance | AI evaluation framework | CRITICAL | NOT_STARTED | M5.AIARCH.01, M5.AIARCH.03 |
| `M5.AIGOV.05` | AI Safety and Governance | Hallucination detection and handling | CRITICAL | NOT_STARTED | M5.AIGOV.04, M5.AIGOV.03 |
| `M5.AIGOV.06` | AI Safety and Governance | Price and availability verification | CRITICAL | NOT_STARTED | M6.INTEGRATION.07, M6.INTEGRATION.08, M4.QUOTE.03, M4.QUOTE.04 |
| `M5.AIGOV.07` | AI Safety and Governance | AI policy and guardrails | CRITICAL | NOT_STARTED | M5.AIARCH.01, M3.REQ.04 |
| `M5.AIGOV.08` | AI Safety and Governance | Human approval gates | CRITICAL | NOT_STARTED | M5.AIARCH.01, M4.ADMIN.04 |
| `M5.AIGOV.09` | AI Safety and Governance | AI tracing and observability | HIGH | NOT_STARTED | M5.AIARCH.02, M5.AIARCH.06 |
| `M5.AIGOV.10` | AI Safety and Governance | AI cost and token monitoring | HIGH | NOT_STARTED | M5.AIARCH.06 |
| `M5.AIGOV.11` | AI Safety and Governance | Model and provider fallback | HIGH | NOT_STARTED | M5.AIARCH.06 |
| `M5.AIGOV.12` | AI Safety and Governance | Prompt injection protection | CRITICAL | NOT_STARTED | M5.AIARCH.05, M3.REQ.04 |
| `M5.RECOMMEND.01` | Recommendations and Personalization | Preference interpretation | HIGH | NOT_STARTED | M5.AIARCH.03, M4.IDENTITY.05, M4.TRAVEL.04 |
| `M5.RECOMMEND.02` | Recommendations and Personalization | Recommendation ranking | CRITICAL | NOT_STARTED | M5.RECOMMEND.01, M5.RESEARCH.07, M4.QUOTE.07 |
| `M5.RECOMMEND.03` | Recommendations and Personalization | Relaxed option generation | HIGH | NOT_STARTED | M5.RECOMMEND.02, M3.BA.08, M3.BA.04 |
| `M5.RECOMMEND.04` | Recommendations and Personalization | Balanced option generation | HIGH | NOT_STARTED | M5.RECOMMEND.02, M3.BA.08, M3.BA.04 |
| `M5.RECOMMEND.05` | Recommendations and Personalization | Budget option generation | HIGH | NOT_STARTED | M5.RECOMMEND.02, M3.BA.08, M3.BA.04 |
| `M5.RECOMMEND.06` | Recommendations and Personalization | Trade-off explanations | HIGH | NOT_STARTED | M5.RECOMMEND.03, M5.RECOMMEND.04, M5.RECOMMEND.05 |
| `M5.RECOMMEND.07` | Recommendations and Personalization | Evidence and source attribution | CRITICAL | NOT_STARTED | M5.AIGOV.06, M5.RESEARCH.07 |
| `M5.RESEARCH.01` | Travel Research Agents | Travel discovery agent | HIGH | NOT_STARTED | M5.AIARCH.02, M5.AIARCH.03, M5.AIARCH.05 |
| `M5.RESEARCH.02` | Travel Research Agents | Flight research agent | HIGH | NOT_STARTED | M5.RESEARCH.01, M6.INTEGRATION.03, M6.INTEGRATION.07, M6.INTEGRATION.08 |
| `M5.RESEARCH.03` | Travel Research Agents | Accommodation research agent | HIGH | NOT_STARTED | M5.RESEARCH.01, M6.INTEGRATION.04, M6.INTEGRATION.07, M6.INTEGRATION.08 |
| `M5.RESEARCH.04` | Travel Research Agents | Activities research agent | MEDIUM | NOT_STARTED | M5.RESEARCH.01, M6.INTEGRATION.05, M6.INTEGRATION.07, M6.INTEGRATION.08 |
| `M5.RESEARCH.05` | Travel Research Agents | Transfers research agent | MEDIUM | NOT_STARTED | M5.RESEARCH.01, M6.INTEGRATION.06, M6.INTEGRATION.07, M6.INTEGRATION.08 |
| `M5.RESEARCH.06` | Travel Research Agents | Destination research agent | MEDIUM | NOT_STARTED | M5.AIARCH.02, M5.AIARCH.03 |
| `M5.RESEARCH.07` | Travel Research Agents | Itinerary composition agent | HIGH | NOT_STARTED | M5.RESEARCH.02, M5.RESEARCH.03, M5.RESEARCH.04, M5.RESEARCH.05, M5.RESEARCH.06, M4.QUOTE.06 |

### M6 — Supplier Integrations and Booking Operations

- **Authority:** PROPOSED
- **Status:** NOT_STARTED
- **Task records:** 30 (0 approved; 30 proposed)
- **Description:** Establish supplier due diligence, compliant integrations, price and availability verification, booking orchestration, exception handling and reconciliation.

#### M6 Task Register

| Task ID | Workstream | Task | Priority | Status | Dependencies |
|---|---|---|---|---|---|
| `M6.BOOKING.01` | Booking Orchestration | Booking orchestration engine | CRITICAL | NOT_STARTED | M4.COMM.05, M4.PLAT.05, M6.INTEGRATION.01, M6.INTEGRATION.07, M6.INTEGRATION.08 |
| `M6.BOOKING.02` | Booking Orchestration | Idempotency and duplicate prevention | CRITICAL | NOT_STARTED | M6.BOOKING.01, M4.PLAT.05 |
| `M6.BOOKING.03` | Booking Orchestration | Booking confirmation verification | CRITICAL | NOT_STARTED | M6.BOOKING.01, M6.BOOKING.02 |
| `M6.BOOKING.04` | Booking Orchestration | Supplier booking reference management | HIGH | NOT_STARTED | M6.BOOKING.01, M6.BOOKING.03 |
| `M6.BOOKING.05` | Booking Orchestration | Cancellation orchestration | HIGH | NOT_STARTED | M6.BOOKING.01, M6.SUPPLIER.03, M7.LEGAL.05 |
| `M6.BOOKING.06` | Booking Orchestration | Booking modification workflow | HIGH | NOT_STARTED | M6.BOOKING.01, M6.SUPPLIER.04 |
| `M6.BOOKING.07` | Booking Orchestration | Partial booking failure handling | CRITICAL | NOT_STARTED | M6.BOOKING.01, M6.BOOKING.02, M4.COMM.07 |
| `M6.BOOKING.08` | Booking Orchestration | Supplier outage continuity | HIGH | NOT_STARTED | M6.INTEGRATION.12, M6.BOOKING.07 |
| `M6.COMMERCIAL.01` | Supplier Commercial Operations | Commission tracking | MEDIUM | NOT_STARTED | M6.SUPPLIER.03, M6.BOOKING.03 |
| `M6.COMMERCIAL.02` | Supplier Commercial Operations | Supplier settlement management | HIGH | NOT_STARTED | M6.COMMERCIAL.01, M7.FINANCE.04, M7.FINANCE.07 |
| `M6.COMMERCIAL.03` | Supplier Commercial Operations | Booking and refund reconciliation | CRITICAL | NOT_STARTED | M6.BOOKING.03, M6.BOOKING.05, M4.COMM.07, M7.FINANCE.06, M7.FINANCE.08 |
| `M6.COMMERCIAL.04` | Supplier Commercial Operations | Supplier performance analytics | MEDIUM | NOT_STARTED | M6.SUPPLIER.06, M6.COMMERCIAL.01, M6.COMMERCIAL.02 |
| `M6.INTEGRATION.01` | Supplier Integration Engineering | Supplier adapter architecture | CRITICAL | NOT_STARTED | M4.PLAT.04, M4.PLAT.05, M6.SUPPLIER.02 |
| `M6.INTEGRATION.02` | Supplier Integration Engineering | Supplier API authentication | CRITICAL | NOT_STARTED | M6.INTEGRATION.01, M6.SUPPLIER.04 |
| `M6.INTEGRATION.03` | Supplier Integration Engineering | Flight supplier integration | HIGH | NOT_STARTED | M6.INTEGRATION.01, M6.INTEGRATION.02, M6.SUPPLIER.04 |
| `M6.INTEGRATION.04` | Supplier Integration Engineering | Accommodation supplier integration | HIGH | NOT_STARTED | M6.INTEGRATION.01, M6.INTEGRATION.02, M6.SUPPLIER.04 |
| `M6.INTEGRATION.05` | Supplier Integration Engineering | Activity supplier integration | MEDIUM | NOT_STARTED | M6.INTEGRATION.01, M6.INTEGRATION.02, M6.SUPPLIER.04 |
| `M6.INTEGRATION.06` | Supplier Integration Engineering | Transfer supplier integration | MEDIUM | NOT_STARTED | M6.INTEGRATION.01, M6.INTEGRATION.02, M6.SUPPLIER.04 |
| `M6.INTEGRATION.07` | Supplier Integration Engineering | Availability verification | CRITICAL | NOT_STARTED | M6.INTEGRATION.03, M6.INTEGRATION.04, M6.INTEGRATION.05, M6.INTEGRATION.06 |
| `M6.INTEGRATION.08` | Supplier Integration Engineering | Price revalidation | CRITICAL | NOT_STARTED | M6.INTEGRATION.03, M6.INTEGRATION.04, M6.INTEGRATION.05, M6.INTEGRATION.06 |
| `M6.INTEGRATION.09` | Supplier Integration Engineering | Currency and tax normalization | HIGH | NOT_STARTED | M4.COMM.04, M4.COMM.02, M6.INTEGRATION.03 |
| `M6.INTEGRATION.10` | Supplier Integration Engineering | Rate limiting and quotas | HIGH | NOT_STARTED | M6.INTEGRATION.01, M6.SUPPLIER.04 |
| `M6.INTEGRATION.11` | Supplier Integration Engineering | Timeouts and retry policy | HIGH | NOT_STARTED | M6.INTEGRATION.01 |
| `M6.INTEGRATION.12` | Supplier Integration Engineering | Circuit breakers and fallback | HIGH | NOT_STARTED | M6.INTEGRATION.11 |
| `M6.SUPPLIER.01` | Supplier Strategy and Due Diligence | Supplier discovery and evaluation | HIGH | NOT_STARTED | M3.BA.07, M3.BA.08, M3.BA.10 |
| `M6.SUPPLIER.02` | Supplier Strategy and Due Diligence | Supplier capability assessment | HIGH | NOT_STARTED | M6.SUPPLIER.01 |
| `M6.SUPPLIER.03` | Supplier Strategy and Due Diligence | Supplier commercial agreements | HIGH | NOT_STARTED | M6.SUPPLIER.02, M7.LEGAL.06 |
| `M6.SUPPLIER.04` | Supplier Strategy and Due Diligence | Supplier API access and onboarding | HIGH | NOT_STARTED | M6.SUPPLIER.02, M6.SUPPLIER.03, M7.LEGAL.06 |
| `M6.SUPPLIER.05` | Supplier Strategy and Due Diligence | Supplier compliance and due diligence | CRITICAL | NOT_STARTED | M6.SUPPLIER.01, M7.LEGAL.01, M7.LEGAL.09 |
| `M6.SUPPLIER.06` | Supplier Strategy and Due Diligence | Supplier performance framework | MEDIUM | NOT_STARTED | M6.SUPPLIER.01, M6.SUPPLIER.02 |

### M7 — Business, Legal, Finance and Compliance

- **Authority:** PROPOSED
- **Status:** NOT_STARTED
- **Task records:** 30 (0 approved; 30 proposed)
- **Description:** Establish corporate governance, travel regulatory review, contracts, privacy, tax, accounting, payment controls, insurance and unit economics.

#### M7 Task Register

| Task ID | Workstream | Task | Priority | Status | Dependencies |
|---|---|---|---|---|---|
| `M7.BUSINESSFIN.01` | Financial Planning and Risk | Operating budget | HIGH | NOT_STARTED | M3.BA.04, M3.BA.08, M7.CORP.01 |
| `M7.BUSINESSFIN.02` | Financial Planning and Risk | Cash flow and working capital model | CRITICAL | NOT_STARTED | M7.BUSINESSFIN.01, M7.BUSINESSFIN.03 |
| `M7.BUSINESSFIN.03` | Financial Planning and Risk | Unit economics | HIGH | NOT_STARTED | M3.BA.04, M3.BA.08, M4.COMM.01, M4.COMM.03 |
| `M7.BUSINESSFIN.04` | Financial Planning and Risk | Customer acquisition cost | MEDIUM | NOT_STARTED | M3.BA.02, M3.BA.08, M7.BUSINESSFIN.01 |
| `M7.BUSINESSFIN.05` | Financial Planning and Risk | Contribution margin | HIGH | NOT_STARTED | M7.BUSINESSFIN.03, M7.BUSINESSFIN.02 |
| `M7.BUSINESSFIN.06` | Financial Planning and Risk | Fraud and financial risk controls | CRITICAL | NOT_STARTED | M7.LEGAL.01, M7.FINANCE.06, M4.COMM.06 |
| `M7.BUSINESSFIN.07` | Financial Planning and Risk | Business insurance assessment | HIGH | NOT_STARTED | M7.CORP.01, M7.LEGAL.01, M7.BUSINESSFIN.01 |
| `M7.CORP.01` | Company and Governance | Company incorporation and structure | HIGH | NOT_STARTED | M3.BA.04, M3.BA.10 |
| `M7.CORP.02` | Company and Governance | Founder and shareholder agreements | HIGH | NOT_STARTED | M7.CORP.01 |
| `M7.CORP.03` | Company and Governance | Corporate governance | HIGH | NOT_STARTED | M7.CORP.01, M7.CORP.02 |
| `M7.CORP.04` | Company and Governance | Business banking and payment accounts | HIGH | NOT_STARTED | M7.CORP.01 |
| `M7.CORP.05` | Company and Governance | Professional advisor appointments | HIGH | NOT_STARTED | M7.CORP.01, M7.CORP.04 |
| `M7.FINANCE.01` | Tax and Accounting | GST registration and applicability decision | CRITICAL | NOT_STARTED | M7.CORP.01, M7.LEGAL.01, M3.BA.04 |
| `M7.FINANCE.02` | Tax and Accounting | Fee and commission tax treatment | CRITICAL | NOT_STARTED | M7.FINANCE.01, M3.BA.04, M4.COMM.02, M4.COMM.03 |
| `M7.FINANCE.03` | Tax and Accounting | Invoice and credit note design | HIGH | NOT_STARTED | M7.FINANCE.02, M7.FINANCE.04, M7.LEGAL.03 |
| `M7.FINANCE.04` | Tax and Accounting | Accounting system and chart of accounts | HIGH | NOT_STARTED | M7.CORP.01, M7.CORP.04 |
| `M7.FINANCE.05` | Tax and Accounting | Revenue recognition policy | HIGH | NOT_STARTED | M7.FINANCE.04, M7.FINANCE.02, M3.BA.04 |
| `M7.FINANCE.06` | Tax and Accounting | Payment reconciliation process | CRITICAL | NOT_STARTED | M7.FINANCE.04, M7.FINANCE.05, M4.COMM.06 |
| `M7.FINANCE.07` | Tax and Accounting | Supplier payable controls | HIGH | NOT_STARTED | M7.FINANCE.04, M6.SUPPLIER.03 |
| `M7.FINANCE.08` | Tax and Accounting | Refund accounting and reporting | HIGH | NOT_STARTED | M7.FINANCE.04, M7.FINANCE.05, M7.FINANCE.06, M7.LEGAL.05 |
| `M7.LEGAL.01` | Legal and Regulatory | Travel regulatory assessment | CRITICAL | NOT_STARTED | M3.BA.04, M3.BA.05, M3.BA.10, M7.CORP.01 |
| `M7.LEGAL.02` | Legal and Regulatory | Consumer protection assessment | CRITICAL | NOT_STARTED | M7.LEGAL.01, M3.BA.06 |
| `M7.LEGAL.03` | Legal and Regulatory | Customer terms and conditions | CRITICAL | NOT_STARTED | M7.LEGAL.01, M7.LEGAL.02 |
| `M7.LEGAL.04` | Legal and Regulatory | Privacy policy and notices | CRITICAL | NOT_STARTED | M7.LEGAL.01, M3.REQ.04 |
| `M7.LEGAL.05` | Legal and Regulatory | Cancellation and refund policy | CRITICAL | NOT_STARTED | M7.LEGAL.02, M7.LEGAL.03, M4.COMM.07 |
| `M7.LEGAL.06` | Legal and Regulatory | Supplier contract framework | HIGH | NOT_STARTED | M7.LEGAL.01, M6.SUPPLIER.01, M6.SUPPLIER.02 |
| `M7.LEGAL.07` | Legal and Regulatory | Liability and indemnity framework | HIGH | NOT_STARTED | M7.LEGAL.01, M7.LEGAL.02, M7.LEGAL.06 |
| `M7.LEGAL.08` | Legal and Regulatory | Intellectual property protection | MEDIUM | NOT_STARTED | M7.CORP.01, M3.BA.03 |
| `M7.LEGAL.09` | Legal and Regulatory | Data protection compliance | CRITICAL | NOT_STARTED | M7.LEGAL.04, M3.REQ.04, M4.IDENTITY.07 |
| `M7.LEGAL.10` | Legal and Regulatory | International jurisdiction assessment | HIGH | NOT_STARTED | M7.LEGAL.01, M7.LEGAL.09, M3.BA.10 |

### M8 — Website, UX and Customer Experience

- **Authority:** PROPOSED
- **Status:** NOT_STARTED
- **Task records:** 27 (0 approved; 27 proposed)
- **Description:** Deliver brand, accessible website, customer journeys, quote comparison, payment experience, notifications and customer support.

#### M8 Task Register

| Task ID | Workstream | Task | Priority | Status | Dependencies |
|---|---|---|---|---|---|
| `M8.BRAND.01` | Brand and Design System | Brand strategy and positioning | MEDIUM | NOT_STARTED | M3.BA.03, M3.BA.05 |
| `M8.BRAND.02` | Brand and Design System | Visual identity | MEDIUM | NOT_STARTED | M8.BRAND.01 |
| `M8.BRAND.03` | Brand and Design System | Design system | HIGH | NOT_STARTED | M8.BRAND.01, M8.BRAND.02, M3.REQ.04 |
| `M8.BRAND.04` | Brand and Design System | Reusable component library | HIGH | NOT_STARTED | M8.BRAND.03 |
| `M8.BRAND.05` | Brand and Design System | Accessibility standards | HIGH | NOT_STARTED | M3.REQ.04, M8.BRAND.03 |
| `M8.BRAND.06` | Brand and Design System | Responsive design | HIGH | NOT_STARTED | M8.BRAND.03, M8.BRAND.05 |
| `M8.JOURNEY.01` | Customer Journeys | Travel enquiry journey | CRITICAL | NOT_STARTED | M4.TRAVEL.01, M4.TRAVEL.06, M8.BRAND.03 |
| `M8.JOURNEY.02` | Customer Journeys | Customer onboarding | HIGH | NOT_STARTED | M4.IDENTITY.02, M4.IDENTITY.03, M8.JOURNEY.01 |
| `M8.JOURNEY.03` | Customer Journeys | Travel preference capture | HIGH | NOT_STARTED | M4.IDENTITY.05, M4.TRAVEL.04, M8.JOURNEY.02 |
| `M8.JOURNEY.04` | Customer Journeys | Quotation presentation | CRITICAL | NOT_STARTED | M4.QUOTE.08, M4.QUOTE.09, M8.BRAND.03 |
| `M8.JOURNEY.05` | Customer Journeys | Three-option comparison | HIGH | NOT_STARTED | M8.JOURNEY.04, M5.RECOMMEND.03, M5.RECOMMEND.04, M5.RECOMMEND.05 |
| `M8.JOURNEY.06` | Customer Journeys | Payment journey | CRITICAL | NOT_STARTED | M4.COMM.06, M7.LEGAL.03, M7.LEGAL.05 |
| `M8.JOURNEY.07` | Customer Journeys | Booking confirmation journey | CRITICAL | NOT_STARTED | M6.BOOKING.03, M4.COMM.05 |
| `M8.JOURNEY.08` | Customer Journeys | Customer dashboard | HIGH | NOT_STARTED | M4.IDENTITY.03, M4.ADMIN.01 |
| `M8.JOURNEY.09` | Customer Journeys | Itinerary and document access | HIGH | NOT_STARTED | M4.QUOTE.06, M8.JOURNEY.08 |
| `M8.SUPPORT.01` | Communications and Customer Support | Transactional email | HIGH | NOT_STARTED | M8.JOURNEY.01, M8.JOURNEY.07, M4.PLAT.04 |
| `M8.SUPPORT.02` | Communications and Customer Support | Customer notifications | HIGH | NOT_STARTED | M8.SUPPORT.01, M4.PLAT.04 |
| `M8.SUPPORT.03` | Communications and Customer Support | WhatsApp channel assessment | MEDIUM | NOT_STARTED | M3.BA.06, M7.LEGAL.04 |
| `M8.SUPPORT.04` | Communications and Customer Support | Customer support workflow | HIGH | NOT_STARTED | M3.BA.06, M7.LEGAL.02, M8.JOURNEY.07 |
| `M8.SUPPORT.05` | Communications and Customer Support | Complaints and escalation | HIGH | NOT_STARTED | M8.SUPPORT.04, M7.LEGAL.02 |
| `M8.SUPPORT.06` | Communications and Customer Support | Customer feedback | MEDIUM | NOT_STARTED | M8.JOURNEY.07, M8.SUPPORT.04 |
| `M8.WEBSITE.01` | Public Website | Website architecture | HIGH | NOT_STARTED | M8.BRAND.03, M4.PLAT.04, M3.REQ.02 |
| `M8.WEBSITE.02` | Public Website | Landing page | HIGH | NOT_STARTED | M8.WEBSITE.01, M8.BRAND.04 |
| `M8.WEBSITE.03` | Public Website | About and trust content | MEDIUM | NOT_STARTED | M8.WEBSITE.01, M3.BA.03 |
| `M8.WEBSITE.04` | Public Website | Services and process pages | HIGH | NOT_STARTED | M8.WEBSITE.01, M3.BA.05 |
| `M8.WEBSITE.05` | Public Website | Legal and policy pages | CRITICAL | NOT_STARTED | M7.LEGAL.03, M7.LEGAL.04, M7.LEGAL.05, M7.LEGAL.07 |
| `M8.WEBSITE.06` | Public Website | Search engine optimization | MEDIUM | NOT_STARTED | M8.WEBSITE.02, M8.WEBSITE.04 |

### M9 — Quality Engineering, Security and Validation

- **Authority:** PROPOSED
- **Status:** NOT_STARTED
- **Task records:** 42 (0 approved; 42 proposed)
- **Description:** Validate functional quality, security, privacy, performance, resilience, AI factuality, booking/payment failures, UAT and recovery.

#### M9 Task Register

| Task ID | Workstream | Task | Priority | Status | Dependencies |
|---|---|---|---|---|---|
| `M9.AITEST.01` | AI Quality and Safety Validation | AI evaluation datasets | HIGH | NOT_STARTED | M5.AIGOV.04, M5.AIGOV.03 |
| `M9.AITEST.02` | AI Quality and Safety Validation | Recommendation quality evaluation | HIGH | NOT_STARTED | M9.AITEST.01, M5.RECOMMEND.02 |
| `M9.AITEST.03` | AI Quality and Safety Validation | Hallucination evaluation | CRITICAL | NOT_STARTED | M9.AITEST.01, M5.AIGOV.05 |
| `M9.AITEST.04` | AI Quality and Safety Validation | Prompt injection testing | CRITICAL | NOT_STARTED | M5.AIGOV.12, M5.AIGOV.07 |
| `M9.AITEST.05` | AI Quality and Safety Validation | AI regression testing | HIGH | NOT_STARTED | M5.AIGOV.03, M9.AITEST.01 |
| `M9.AITEST.06` | AI Quality and Safety Validation | Pricing accuracy validation | CRITICAL | NOT_STARTED | M4.COMM.01, M5.AIGOV.06 |
| `M9.AITEST.07` | AI Quality and Safety Validation | Evidence verification testing | CRITICAL | NOT_STARTED | M5.RECOMMEND.07, M5.AIGOV.06 |
| `M9.AITEST.08` | AI Quality and Safety Validation | Human approval workflow testing | CRITICAL | NOT_STARTED | M5.AIGOV.08, M8.JOURNEY.06, M8.JOURNEY.07 |
| `M9.PERFORMANCE.01` | Performance and Resilience | Load testing | HIGH | NOT_STARTED | M9.TEST.01, M9.TEST.05, M4.PLAT.02 |
| `M9.PERFORMANCE.02` | Performance and Resilience | Stress testing | HIGH | NOT_STARTED | M9.PERFORMANCE.01 |
| `M9.PERFORMANCE.03` | Performance and Resilience | Capacity planning | HIGH | NOT_STARTED | M9.PERFORMANCE.01, M9.PERFORMANCE.02 |
| `M9.PERFORMANCE.04` | Performance and Resilience | Application resilience testing | HIGH | NOT_STARTED | M9.TEST.05, M9.TEST.09 |
| `M9.PERFORMANCE.05` | Performance and Resilience | Supplier failure testing | CRITICAL | NOT_STARTED | M6.INTEGRATION.11, M6.INTEGRATION.12, M9.TEST.07 |
| `M9.PERFORMANCE.06` | Performance and Resilience | Payment failure testing | CRITICAL | NOT_STARTED | M4.COMM.06, M9.TEST.05 |
| `M9.PERFORMANCE.07` | Performance and Resilience | Booking concurrency testing | CRITICAL | NOT_STARTED | M6.BOOKING.02, M9.TEST.05 |
| `M9.RESILIENCE.01` | Recovery and Incident Readiness | Backup restoration testing | CRITICAL | NOT_STARTED | M2.06, M4.PLAT.05, M10.PROD.08 |
| `M9.RESILIENCE.02` | Recovery and Incident Readiness | Disaster recovery testing | CRITICAL | NOT_STARTED | M9.RESILIENCE.01, M10.PROD.02, M10.PROD.08 |
| `M9.RESILIENCE.03` | Recovery and Incident Readiness | RTO and RPO validation | HIGH | NOT_STARTED | M9.RESILIENCE.01, M9.RESILIENCE.02 |
| `M9.RESILIENCE.04` | Recovery and Incident Readiness | Incident response exercises | HIGH | NOT_STARTED | M9.RESILIENCE.02, M10.PROD.12 |
| `M9.SECURITY.01` | Security and Privacy Validation | Threat modelling | CRITICAL | NOT_STARTED | M4.PLAT.01, M5.AIARCH.01, M7.LEGAL.01, M7.LEGAL.09 |
| `M9.SECURITY.02` | Security and Privacy Validation | Static application security testing | HIGH | NOT_STARTED | M9.SECURITY.01, M4.PLAT.02 |
| `M9.SECURITY.03` | Security and Privacy Validation | Dynamic application security testing | HIGH | NOT_STARTED | M9.SECURITY.01, M9.SECURITY.02 |
| `M9.SECURITY.04` | Security and Privacy Validation | Dependency vulnerability scanning | CRITICAL | NOT_STARTED | M2.14 |
| `M9.SECURITY.05` | Security and Privacy Validation | Container security scanning | HIGH | NOT_STARTED | M2.06, M9.SECURITY.01 |
| `M9.SECURITY.06` | Security and Privacy Validation | Secret scanning | CRITICAL | NOT_STARTED | M2.14, M9.SECURITY.01 |
| `M9.SECURITY.07` | Security and Privacy Validation | Penetration testing | CRITICAL | NOT_STARTED | M9.SECURITY.01, M9.SECURITY.02, M9.SECURITY.03, M9.SECURITY.08 |
| `M9.SECURITY.08` | Security and Privacy Validation | Access control testing | CRITICAL | NOT_STARTED | M4.IDENTITY.04, M4.ADMIN.05 |
| `M9.SECURITY.09` | Security and Privacy Validation | Privacy validation | CRITICAL | NOT_STARTED | M7.LEGAL.04, M7.LEGAL.09, M4.IDENTITY.07 |
| `M9.TEST.01` | Testing Strategy and Execution | Quality engineering strategy | CRITICAL | NOT_STARTED | M3.REQ.04, M3.REQ.07, M2.08 |
| `M9.TEST.02` | Testing Strategy and Execution | Test plan and test case catalogue | HIGH | NOT_STARTED | M9.TEST.01 |
| `M9.TEST.03` | Testing Strategy and Execution | Test data management | HIGH | NOT_STARTED | M9.TEST.02, M9.SECURITY.09 |
| `M9.TEST.04` | Testing Strategy and Execution | Unit testing | CRITICAL | NOT_STARTED | M9.TEST.01, M4.PLAT.02 |
| `M9.TEST.05` | Testing Strategy and Execution | Integration testing | CRITICAL | NOT_STARTED | M9.TEST.01, M4.PLAT.04, M6.INTEGRATION.01 |
| `M9.TEST.06` | Testing Strategy and Execution | API testing | HIGH | NOT_STARTED | M9.TEST.02, M4.PLAT.04 |
| `M9.TEST.07` | Testing Strategy and Execution | Supplier contract testing | HIGH | NOT_STARTED | M9.TEST.02, M6.INTEGRATION.01, M6.SUPPLIER.04 |
| `M9.TEST.08` | Testing Strategy and Execution | Frontend component testing | HIGH | NOT_STARTED | M9.TEST.01, M8.BRAND.04 |
| `M9.TEST.09` | Testing Strategy and Execution | End-to-end testing | CRITICAL | NOT_STARTED | M9.TEST.04, M9.TEST.05, M9.TEST.06, M9.TEST.08, M8.JOURNEY.01, M8.JOURNEY.06 |
| `M9.TEST.10` | Testing Strategy and Execution | Regression testing | HIGH | NOT_STARTED | M9.TEST.04, M9.TEST.05, M9.TEST.09 |
| `M9.TEST.11` | Testing Strategy and Execution | Database testing | HIGH | NOT_STARTED | M9.TEST.02, M4.PLAT.05 |
| `M9.TEST.12` | Testing Strategy and Execution | Cross-browser testing | MEDIUM | NOT_STARTED | M9.TEST.08, M8.BRAND.06 |
| `M9.TEST.13` | Testing Strategy and Execution | Accessibility testing | HIGH | NOT_STARTED | M9.TEST.08, M8.BRAND.05 |
| `M9.TEST.14` | Testing Strategy and Execution | User acceptance testing | CRITICAL | NOT_STARTED | M9.TEST.09, M7.LEGAL.03, M7.LEGAL.04, M7.FINANCE.01 |

### M10 — Production Readiness, Controlled Pilot and Launch

- **Authority:** PROPOSED
- **Status:** NOT_STARTED
- **Task records:** 27 (0 approved; 27 proposed)
- **Description:** Prepare secured production infrastructure, operational controls, supplier and payment readiness, controlled pilot, go/no-go and phased launch.

#### M10 Task Register

| Task ID | Workstream | Task | Priority | Status | Dependencies |
|---|---|---|---|---|---|
| `M10.LAUNCH.01` | Launch Preparation | Release candidate creation | HIGH | NOT_STARTED | M9.TEST.09, M9.TEST.10, M10.PROD.10 |
| `M10.LAUNCH.02` | Launch Preparation | Release acceptance testing | CRITICAL | NOT_STARTED | M10.LAUNCH.01, M9.TEST.14, M9.SECURITY.07 |
| `M10.LAUNCH.03` | Launch Preparation | Release approval | CRITICAL | NOT_STARTED | M10.LAUNCH.02, M10.PROD.11, M10.LAUNCH.05, M10.LAUNCH.06, M10.LAUNCH.07 |
| `M10.LAUNCH.04` | Launch Preparation | Rollback rehearsal | CRITICAL | NOT_STARTED | M10.LAUNCH.01, M10.PROD.12, M9.RESILIENCE.02 |
| `M10.LAUNCH.05` | Launch Preparation | Customer support readiness | HIGH | NOT_STARTED | M8.SUPPORT.04, M8.SUPPORT.05, M10.PROD.12 |
| `M10.LAUNCH.06` | Launch Preparation | Supplier readiness confirmation | CRITICAL | NOT_STARTED | M6.SUPPLIER.03, M6.SUPPLIER.04, M6.BOOKING.03 |
| `M10.LAUNCH.07` | Launch Preparation | Payment and reconciliation readiness | CRITICAL | NOT_STARTED | M7.FINANCE.06, M7.FINANCE.08, M4.COMM.06 |
| `M10.LAUNCH.08` | Launch Preparation | Launch communications | MEDIUM | NOT_STARTED | M8.WEBSITE.02, M8.WEBSITE.03, M8.WEBSITE.04, M10.LAUNCH.03 |
| `M10.PILOT.01` | Controlled Pilot and Launch | Internal pilot | HIGH | NOT_STARTED | M10.LAUNCH.01, M10.LAUNCH.02, M10.PROD.12 |
| `M10.PILOT.02` | Controlled Pilot and Launch | Controlled customer pilot | CRITICAL | NOT_STARTED | M10.PILOT.01, M10.LAUNCH.03, M10.LAUNCH.05, M10.LAUNCH.06, M10.LAUNCH.07 |
| `M10.PILOT.03` | Controlled Pilot and Launch | Pilot feedback and defect resolution | HIGH | NOT_STARTED | M10.PILOT.02 |
| `M10.PILOT.04` | Controlled Pilot and Launch | Pilot exit criteria | CRITICAL | NOT_STARTED | M10.PILOT.03, M10.LAUNCH.02 |
| `M10.PILOT.05` | Controlled Pilot and Launch | Go or no-go decision | CRITICAL | NOT_STARTED | M10.PILOT.04, M10.PROD.11 |
| `M10.PILOT.06` | Controlled Pilot and Launch | Initial production launch | CRITICAL | NOT_STARTED | M10.PILOT.05, M10.LAUNCH.03, M10.LAUNCH.04 |
| `M10.PILOT.07` | Controlled Pilot and Launch | Post-launch review | HIGH | NOT_STARTED | M10.PILOT.06 |
| `M10.PROD.01` | Production Infrastructure and Controls | Production architecture approval | CRITICAL | NOT_STARTED | M2.06, M2.07, M2.08, M4.PLAT.01, M7.LEGAL.01 |
| `M10.PROD.02` | Production Infrastructure and Controls | Production infrastructure provisioning | CRITICAL | NOT_STARTED | M10.PROD.01 |
| `M10.PROD.03` | Production Infrastructure and Controls | Domain and DNS configuration | HIGH | NOT_STARTED | M10.PROD.02 |
| `M10.PROD.04` | Production Infrastructure and Controls | TLS and transport security | CRITICAL | NOT_STARTED | M10.PROD.02, M10.PROD.03 |
| `M10.PROD.05` | Production Infrastructure and Controls | Production secrets provisioning | CRITICAL | NOT_STARTED | M10.PROD.01, M10.PROD.02, M2.14 |
| `M10.PROD.06` | Production Infrastructure and Controls | Production database readiness | CRITICAL | NOT_STARTED | M10.PROD.01, M10.PROD.02 |
| `M10.PROD.07` | Production Infrastructure and Controls | Database migration approval | CRITICAL | NOT_STARTED | M10.PROD.06, M2.15 |
| `M10.PROD.08` | Production Infrastructure and Controls | Production backup and recovery | CRITICAL | NOT_STARTED | M10.PROD.06, M10.PROD.07, M2.06 |
| `M10.PROD.09` | Production Infrastructure and Controls | Production monitoring and alerting | CRITICAL | NOT_STARTED | M10.PROD.02, M10.PROD.05 |
| `M10.PROD.10` | Production Infrastructure and Controls | Production security review | CRITICAL | NOT_STARTED | M10.PROD.05, M10.PROD.06, M9.SECURITY.01, M9.SECURITY.07 |
| `M10.PROD.11` | Production Infrastructure and Controls | Legal and compliance readiness | CRITICAL | NOT_STARTED | M7.LEGAL.01, M7.LEGAL.03, M7.LEGAL.04, M7.FINANCE.01, M7.FINANCE.02 |
| `M10.PROD.12` | Production Infrastructure and Controls | Operational runbooks | HIGH | NOT_STARTED | M10.PROD.02, M10.PROD.05, M10.PROD.08, M9.RESILIENCE.01 |

### M11 — Production Operations, Maintenance and Evolution

- **Authority:** PROPOSED
- **Status:** NOT_STARTED
- **Task records:** 42 (0 approved; 42 proposed)
- **Description:** Operate and improve the service through monitoring, incidents, maintenance, customer and supplier operations, analytics, continuity and lifecycle management.

#### M11 Task Register

| Task ID | Workstream | Task | Priority | Status | Dependencies |
|---|---|---|---|---|---|
| `M11.BUSOPS.01` | Customer, Booking and Supplier Operations | Customer support operations | HIGH | NOT_STARTED | M8.SUPPORT.04, M8.SUPPORT.05, M10.PILOT.06 |
| `M11.BUSOPS.02` | Customer, Booking and Supplier Operations | Booking operations | CRITICAL | NOT_STARTED | M6.BOOKING.01, M10.PILOT.06 |
| `M11.BUSOPS.03` | Customer, Booking and Supplier Operations | Supplier operations | HIGH | NOT_STARTED | M6.SUPPLIER.06, M10.PILOT.06 |
| `M11.BUSOPS.04` | Customer, Booking and Supplier Operations | Payment reconciliation operations | CRITICAL | NOT_STARTED | M7.FINANCE.06, M7.FINANCE.08, M10.PILOT.06 |
| `M11.BUSOPS.05` | Customer, Booking and Supplier Operations | Refund operations | CRITICAL | NOT_STARTED | M7.FINANCE.08, M7.LEGAL.05, M10.PILOT.06 |
| `M11.BUSOPS.06` | Customer, Booking and Supplier Operations | Fraud monitoring | CRITICAL | NOT_STARTED | M7.BUSINESSFIN.06, M10.PILOT.06 |
| `M11.BUSOPS.07` | Customer, Booking and Supplier Operations | Complaint operations | HIGH | NOT_STARTED | M8.SUPPORT.05, M10.PILOT.06 |
| `M11.CONTINUITY.01` | Continuity and Resilience | Backup monitoring | CRITICAL | NOT_STARTED | M10.PROD.08, M10.PROD.09, M10.PILOT.06 |
| `M11.CONTINUITY.02` | Continuity and Resilience | Disaster recovery reviews | HIGH | NOT_STARTED | M9.RESILIENCE.02, M11.CONTINUITY.01 |
| `M11.CONTINUITY.03` | Continuity and Resilience | Business continuity exercises | HIGH | NOT_STARTED | M11.CONTINUITY.02, M10.PROD.12 |
| `M11.CONTINUITY.04` | Continuity and Resilience | Supplier continuity planning | HIGH | NOT_STARTED | M6.SUPPLIER.06, M6.BOOKING.08 |
| `M11.CONTINUITY.05` | Continuity and Resilience | Security incident exercises | HIGH | NOT_STARTED | M9.SECURITY.07, M10.PROD.10, M11.OPS.05 |
| `M11.IMPROVE.01` | Product and AI Improvement | Product analytics | HIGH | NOT_STARTED | M11.OPS.01, M11.OPS.10 |
| `M11.IMPROVE.02` | Product and AI Improvement | Customer feedback analysis | MEDIUM | NOT_STARTED | M11.BUSOPS.01, M11.OPS.10 |
| `M11.IMPROVE.03` | Product and AI Improvement | Feature improvement cycle | HIGH | NOT_STARTED | M11.IMPROVE.01, M11.IMPROVE.02 |
| `M11.IMPROVE.04` | Product and AI Improvement | AI model and prompt lifecycle | CRITICAL | NOT_STARTED | M5.AIGOV.01, M5.AIGOV.02, M5.AIGOV.03, M11.OPS.05 |
| `M11.IMPROVE.05` | Product and AI Improvement | Conversion optimization | MEDIUM | NOT_STARTED | M11.IMPROVE.01, M11.IMPROVE.02, M3.BA.11 |
| `M11.IMPROVE.06` | Product and AI Improvement | Cost optimization | HIGH | NOT_STARTED | M11.IMPROVE.01, M11.OPS.10 |
| `M11.IMPROVE.07` | Product and AI Improvement | Capacity and scalability reviews | HIGH | NOT_STARTED | M11.OPS.08, M11.IMPROVE.01 |
| `M11.LIFECYCLE.01` | Platform Evolution and End of Life | Architecture evolution | MEDIUM | NOT_STARTED | M4.PLAT.01, M11.OPS.06, M11.IMPROVE.03 |
| `M11.LIFECYCLE.02` | Platform Evolution and End of Life | Platform upgrades | HIGH | NOT_STARTED | M11.MAINT.03, M11.MAINT.04 |
| `M11.LIFECYCLE.03` | Platform Evolution and End of Life | Data migration planning | HIGH | NOT_STARTED | M4.PLAT.05, M11.LIFECYCLE.01 |
| `M11.LIFECYCLE.04` | Platform Evolution and End of Life | Supplier termination process | HIGH | NOT_STARTED | M6.SUPPLIER.03, M6.BOOKING.08, M11.CONTINUITY.04 |
| `M11.LIFECYCLE.05` | Platform Evolution and End of Life | Data retention and secure deletion | CRITICAL | NOT_STARTED | M7.LEGAL.09, M4.IDENTITY.07, M11.LIFECYCLE.03 |
| `M11.LIFECYCLE.06` | Platform Evolution and End of Life | Service decommissioning | HIGH | NOT_STARTED | M11.LIFECYCLE.03, M11.LIFECYCLE.05, M11.CONTINUITY.02 |
| `M11.MAINT.01` | Maintenance and Technical Health | Operating system patching | HIGH | NOT_STARTED | M10.PROD.02, M11.OPS.05 |
| `M11.MAINT.02` | Maintenance and Technical Health | Application security maintenance | CRITICAL | NOT_STARTED | M10.PROD.10, M11.OPS.05 |
| `M11.MAINT.03` | Maintenance and Technical Health | Dependency upgrades | HIGH | NOT_STARTED | M2.14, M11.OPS.05 |
| `M11.MAINT.04` | Maintenance and Technical Health | Database and infrastructure maintenance | HIGH | NOT_STARTED | M10.PROD.06, M10.PROD.08, M11.OPS.05 |
| `M11.MAINT.05` | Maintenance and Technical Health | Certificate and credential rotation | CRITICAL | NOT_STARTED | M10.PROD.05, M10.PROD.04 |
| `M11.MAINT.06` | Maintenance and Technical Health | Technical debt remediation | MEDIUM | NOT_STARTED | M2.16, M11.OPS.06 |
| `M11.MAINT.07` | Maintenance and Technical Health | Performance optimization | MEDIUM | NOT_STARTED | M11.OPS.08, M11.IMPROVE.01 |
| `M11.OPS.01` | Service Operations | Production monitoring | CRITICAL | NOT_STARTED | M10.PROD.09, M10.PILOT.06 |
| `M11.OPS.02` | Service Operations | Centralized logging | HIGH | NOT_STARTED | M10.PROD.02, M10.PILOT.06 |
| `M11.OPS.03` | Service Operations | Distributed tracing | HIGH | NOT_STARTED | M11.OPS.02, M10.PILOT.06 |
| `M11.OPS.04` | Service Operations | Alert management | HIGH | NOT_STARTED | M11.OPS.01, M11.OPS.02 |
| `M11.OPS.05` | Service Operations | Incident management | CRITICAL | NOT_STARTED | M11.OPS.04, M10.PROD.12 |
| `M11.OPS.06` | Service Operations | Problem management | HIGH | NOT_STARTED | M11.OPS.05 |
| `M11.OPS.07` | Service Operations | Root cause analysis | HIGH | NOT_STARTED | M11.OPS.05, M11.OPS.06 |
| `M11.OPS.08` | Service Operations | Service level indicators | HIGH | NOT_STARTED | M11.OPS.01, M11.OPS.04 |
| `M11.OPS.09` | Service Operations | Service level objectives | HIGH | NOT_STARTED | M11.OPS.08, M11.OPS.01 |
| `M11.OPS.10` | Service Operations | Operational reporting | MEDIUM | NOT_STARTED | M11.OPS.01, M11.OPS.08, M11.BUSOPS.04 |

<!-- END GENERATED: future-roadmap -->
## 7. Change Control

- Update this tracker whenever a workstream changes status.
- Keep ADRs as the authoritative record of accepted architectural decisions.
- If this tracker conflicts with an accepted ADR, resolve the discrepancy explicitly rather than silently changing either record.
- New permanent environments, major infrastructure components or material architecture changes require documented review and approval.
