# Voyentra — Master Project Kanban

- **Document status:** Active project tracker
- **Owner:** Project Owner / Principal Technology Architect
- **Last updated:** 3 December 2026
- **Authority:** This document is the single source of truth for milestone and workstream status.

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

| Milestone | Scope | Status |
|---|---|---|
| M1 | Workstation and Infrastructure | Complete |
| M2 | Codebase and Release Management | In Progress |
| M3 | Application Foundation and Core Platform | Not Started |
| M4+ | Subsequent product and operational milestones | To be defined after prior milestone handover |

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
| M2.06 | Environment separation | In Progress | Two-environment policy and backend/frontend configuration complete; Development isolation validated and operational controls documented. Production infrastructure, deployment and runtime isolation remain pending. |
| M2.07 | CI/CD pipeline | In Progress | Initial GitHub Actions quality-check workflow operational; controlled Production deployment remains pending. |
| M2.08 | Automated testing | In Progress | Initial API health integration test exists; broader test coverage remains pending. |
| M2.09 | Secrets management | Not Started | Establish secure Development and Production secret handling. |
| M2.10 | Database migrations and backups | Not Started | Establish migration workflow, backup policy and tested restoration procedures. |
| M2.11 | Versioning and release management | Not Started | Define versioning, release artifacts, release notes and traceability. |
| M2.12 | Rollback procedures | Not Started | Define and verify application and database recovery/rollback procedures. |
| M2.13 | Monitoring and alerts | Not Started | Define health monitoring, logs, metrics, alerting and incident visibility. |
| M2.14 | Dependency and security updates | Not Started | Establish dependency review, vulnerability handling and update automation. |
| M2.15 | AI configuration versioning | Not Started | Establish versioning and traceability for prompts, models and tool configurations. |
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

## 6. Future Milestones

M3 and subsequent milestones will be defined in detail only after M2 is completed and its technical handover is reviewed.

No application-domain implementation should be treated as started merely because the repository or infrastructure foundation exists.

## 7. Change Control

- Update this tracker whenever a workstream changes status.
- Keep ADRs as the authoritative record of accepted architectural decisions.
- If this tracker conflicts with an accepted ADR, resolve the discrepancy explicitly rather than silently changing either record.
- New permanent environments, major infrastructure components or material architecture changes require documented review and approval.
