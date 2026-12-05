# Dependency and Security Updates

**Status:** Initial operating policy
**Owner:** Principal Technology Architect

## Coverage

Dependabot is configured to check the repository weekly for updates to:

- Python dependencies managed by uv and recorded in `uv.lock`.
- The pnpm workspace and its `pnpm-lock.yaml` lockfile.
- Dockerfiles, Docker Compose images, and GitHub Actions used by the repository.

Minor and patch updates are grouped by ecosystem to keep routine review manageable. Major updates remain separate so their migration impact is visible. Dependabot security updates are enabled separately from scheduled version updates; security fixes are not held to the weekly schedule.

## Review and merge controls

- Dependency pull requests target `main` and must pass the existing backend and frontend required checks.
- Review the advisory or release notes, compatibility impact, lockfile changes, and resulting CI checks before merging.
- Do not enable automatic merging for dependency updates. A passing build does not replace review of a major upgrade or security fix.
- Keep package manager lockfiles committed and use the pinned tool versions from the repository when resolving updates.
- For container image updates, verify the image publisher and release notes. Keep production configuration and secrets outside the repository.
- Prioritize security fixes according to the affected component, exposure, and available mitigation; document any accepted delay and its reason.

## Security alert operation

GitHub dependency alerts and Dependabot security updates are enabled for this public repository. Review new alerts, determine whether the affected dependency is used in the deployed product, and track remediation through a pull request or a documented disposition. Security updates remain subject to branch protection and the normal required checks.

## Completion evidence

M2.14 can be marked complete after the configuration is merged, GitHub reports dependency alerts and security updates enabled, and the update workflow is verified from the repository settings and an actual Dependabot run or pull request. The configuration and current settings evidence are retained with the Kanban task.
