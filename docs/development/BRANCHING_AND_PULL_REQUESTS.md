# Voyentra Branching and Pull Request Policy

**Status:** Approved engineering policy
**Owner:** Principal Technology Architect
**Applies to:** All Voyentra source code, configuration, infrastructure and documentation changes.

## 1. Purpose

This document defines how changes are developed, reviewed, tested and merged into the Voyentra repository.

The objectives are to:
- Protect the stability of the main branch.
- Maintain a traceable development history.
- Ensure changes are tested before integration.
- Support a small initial engineering team and future contributors.
- Establish consistent collaboration practices as Voyentra scales.

## 2. Protected Development Principles

1. `main` is the authoritative integration branch.
2. All routine development takes place on short-lived branches.
3. Changes are integrated through pull requests.
4. Automated quality checks must pass before merging.
5. Squash merging is the only permitted merge strategy.
6. Merged branches are automatically deleted.
7. Secrets, credentials and personal data must never be committed.
8. Every meaningful change must be traceable to its purpose.

## 3. Branch Naming Convention

All development branches must use the following prefixes:

| Branch type | Prefix | Example |
|---|---|---|
| New feature | `feat/` | `feat/trip-request-api` |
| Bug fix | `fix/` | `fix/quotation-rounding` |
| Documentation | `docs/` | `docs/api-guidelines` |
| Maintenance | `chore/` | `chore/update-dependencies` |
| Refactoring | `refactor/` | `refactor/supplier-adapters` |
| Security | `security/` | `security/session-hardening` |
| Performance | `perf/` | `perf/search-optimization` |

Rules:
- Use lowercase letters.
- Separate words with hyphens.
- Keep branch names short and descriptive.
- Do not use spaces.
- Do not commit routine development directly to `main`.

## 4. Branch Lifecycle

1. Start from the latest `main`.
2. Create a short-lived branch using the appropriate prefix.
3. Implement one logically related change.
4. Run relevant local quality checks.
5. Commit changes using conventional commit messages.
6. Push the branch to GitHub.
7. Open a pull request targeting `main`.
8. Review the changes and automated checks.
9. Merge using squash merge after all required checks pass.
10. Delete the merged branch.

Branches should remain focused and should not accumulate unrelated changes.

## 5. Pull Request Requirements

Every pull request must include:

- A clear, descriptive title.
- The reason for the change.
- A summary of the implementation.
- Relevant testing performed.
- Any configuration, migration or deployment implications.
- Screenshots or recordings for meaningful UI changes, where applicable.
- Known limitations or follow-up work.

Pull requests must:
1. Target `main`.
2. Contain a focused, logically related set of changes.
3. Pass all applicable automated checks.
4. Have no unresolved merge conflicts.
5. Be reviewed for security, correctness and maintainability.
6. Include documentation updates where necessary.

## 6. Review and Approval Policy

### Initial single-developer phase

- The repository currently has one primary developer.
- A mandatory second-person approval is not required.
- The author must review their own changes before merging.
- Automated CI checks will provide the initial objective quality gate.
- High-risk changes involving authentication, payments, bookings, customer data or security require additional scrutiny.

### Future team phase

When additional developers join:
- Require at least one independent approval for routine pull requests.
- Require relevant code-owner approval for designated sensitive areas.
- Prevent authors from approving their own pull requests.
- Reassess approval requirements as the engineering team grows.

## 7. Merge Strategy

Voyentra uses squash merging exclusively.

Repository configuration:
- Squash merging: Enabled.
- Merge commits: Disabled.
- Rebase merging: Disabled.
- Automatic deletion of merged branches: Enabled.

Rules:
- Use a descriptive pull-request title.
- Squash commits into one commit when merging.
- Use Conventional Commits for the resulting commit message.
- Keep the `main` history linear and readable.

## 8. Automated Quality Gates

The following checks are required before a pull request can be merged:

### Backend
- Dependency lockfile validation.
- Pytest.
- Ruff linting.
- Ruff formatting verification.
- Mypy strict type checking.

### Frontend
- Biome linting.
- TypeScript type checking.
- Next.js production build.

### Future checks
As the platform develops, CI must also include:
- Unit and integration test coverage.
- Database migration validation.
- Security and dependency vulnerability scanning.
- End-to-end tests.
- Container image validation.

A check must not be marked as passed unless it has actually executed successfully.

## 9. Branch Protection

Branch protection was enabled for `main` on 6 December 2026 after the CI workflow passed on a pull request.

Active protections:
- Require pull requests before merging.
- Require the `Backend Quality Checks` and `Frontend Quality Checks` status checks to pass.
- Require branches to be up to date before merging.
- Block force pushes, including for administrators.
- Block branch deletion.
- Do not require a second-person approval during the single-developer phase.

The active configuration was verified through the GitHub repository API. Reassess approval requirements and code-owner rules when additional developers join.

## 10. Emergency Changes

Emergency fixes must still preserve traceability and testing.

- Create a `fix/` or `security/` branch.
- Keep the change narrowly scoped.
- Run all relevant available checks.
- Open a pull request against `main`.
- Document any checks that could not be completed.
- Complete deferred validation immediately after the emergency change.

Direct commits to `main` are not the normal emergency procedure.

## 11. Policy Ownership and Changes

The Principal Technology Architect owns this policy.

Changes to branching conventions, merge strategy or repository protections must be documented and reviewed.

This policy must be revisited when:
- Additional developers join.
- CI/CD requirements change.
- Production deployment begins.
- Repository ownership moves to the Voyentra organization.

## 12. Related Documents

- `README.md`
- `docs/architecture/VOYENTRA_ARCHITECTURE.md`
- `docs/architecture/adr/0002-modular-monolith-and-domain-boundaries.md`
- `docs/development/ENGINEERING_STANDARDS.md`
