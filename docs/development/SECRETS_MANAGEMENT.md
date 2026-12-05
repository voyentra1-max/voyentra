# Secrets Management

**Status:** Initial policy documented; production secret stores and service-specific controls remain to be configured
**Reviewed:** 6 December 2026
**Owner:** Project Owner / Principal Technology Architect

## Scope

Secrets include passwords, API keys, access tokens, private keys, signing keys, database credentials, and any value that grants access or must remain confidential. This policy applies to Development, CI, preview deployments, and Production. Secrets are never stored in Git, Kanban records, screenshots, logs, issue text, prompts, or release artifacts.

## Current deployment boundary

The public Cloudflare Pages project serves a static informational page. It has no API, database, booking or payment workflow, and needs no credentials. `SKIP_DEPENDENCY_INSTALL=1` is a build control, not a secret. Do not add backend or supplier credentials to the Pages project; static build variables can be exposed in generated browser files.

The local repository has a `.env` file with filesystem mode `600`. It is ignored by Git and is not tracked. Its contents were not read as part of this review. `.env.example` is a placeholder template and must never contain real values.

## Required handling

### Development workstation

- Use Development-only credentials and disposable local data. Never copy Production credentials into local `.env` files.
- Keep `.env` files, private keys, credential directories, and generated secret files out of source control. Preserve restrictive file permissions; the local `.env` currently uses mode `600`.
- Share only variable names and safe placeholder values in `.env.example`.
- Do not print secret values in shell output, application logs, screenshots, error reports, or support messages.

### GitHub Actions and repository automation

- A workflow receives only the minimum credential it needs, only for the step that uses it.
- CI and pull-request workflows must never receive Production secrets, Production database access, or live customer data.
- Store a future automation credential in GitHub Actions secrets (or an environment secret when deployment approval gates are required); never place the value in workflow YAML or repository variables that are readable by build output.
- Review repository and app permissions before adding deployment credentials. Prefer short-lived, narrowly scoped credentials over persistent broad tokens.

### Cloudflare and public frontend builds

- The current static Pages project requires no secret values. Its configured build variable is non-secret.
- Never use a `NEXT_PUBLIC_*` variable or another client-visible setting for a secret. Treat every value included in a static export as public, even if it was supplied only during the build.
- When a server-side service is approved, place its credentials in that service's server-side secret store, scoped to the correct environment. Do not add a paid service solely to store secrets before a server-side feature exists.

### Production service credentials

- Create separate Development and Production credentials for each service. Do not reuse passwords, API keys, signing keys, or database users between environments.
- Grant least privilege, restrict access to named maintainers or service identities, and document the owner, purpose, environment, and rotation/revocation procedure without recording the secret value.
- Rotate credentials when ownership changes, access is no longer needed, a provider requires rotation, or exposure is suspected. Revoke compromised values promptly; replacing or deleting a file does not remove a secret from Git history or copies.
- Keep backups of credentials only where the selected provider supports an explicitly approved recovery method. Do not create an unencrypted credential backup on the workstation or external drive.

## Suspected exposure

1. Revoke or rotate the exposed credential at its provider; do not wait for a Git cleanup.
2. Determine which environment, service, repository, workflow, logs, or users could have received it.
3. Remove the value from active files and follow the repository history-remediation process if it entered Git. History rewriting alone is not remediation.
4. Check provider access logs where available, restore the minimum required access, and record the incident without copying the value into the report.
5. Notify the project owner promptly. Preserve evidence that contains no secret values.

## Readiness and completion boundary

Current checks found `.env` ignored and untracked with mode `600`; the public static Pages project needs no secrets. No credential values were read, added, rotated, or sent to a provider during this work.

M2.09 remains `IN_PROGRESS`. Before completion, select the server-side secret store when a server-side service is approved, configure environment separation and access controls, verify CI isolation, and document rotation/revocation and recovery using the actual provider workflow. Do not provision or pay for a secret-management service until an approved feature needs one.
