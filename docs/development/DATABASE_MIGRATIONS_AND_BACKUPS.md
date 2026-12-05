# Database Migrations and Backups

**Status:** Initial workflow documented; application migrations and verified database backups remain pending
**Reviewed:** 6 December 2026
**Owner:** Project Owner / Principal Technology Architect

## Current state

- The repository declares SQLAlchemy, Alembic, and PostgreSQL dependencies.
- The API currently contains configuration and a health endpoint only. There is no Alembic configuration, revision history, database model, or persistence integration yet.
- The local Development Compose stack uses PostgreSQL 18 and stores its data in the named volume `postgres_data`. The volume is persistent across `docker compose down`; it is not an independent backup.
- The public Cloudflare Pages site is static. It has no production database or customer records.
- Do not inspect, alter, or repurpose the user's existing external backup folders as part of this task.

## Migration workflow

When the first database-backed feature is approved:

1. Define the schema and data ownership in the feature design. Add the Alembic configuration and migration directory beside the API code, using the database URL from the server-side environment rather than a committed value.
2. Generate a named revision, then review the generated operations manually. Keep schema changes in versioned migration files; do not create or alter production schema during application startup.
3. For each migration, test upgrade from the previous revision on an isolated disposable database. Test downgrade only where it is safe and meaningful; for irreversible data changes, document a forward-recovery plan instead.
4. Make large or destructive changes additive where practical: add nullable/new structures, deploy compatible code, backfill in a controlled job, then remove obsolete structures in a later reviewed change.
5. CI may validate migrations against disposable test databases. It must never connect to Production or use Production secrets/data.
6. Production migration execution requires a reviewed release, an approved maintenance/deployment procedure, a known recovery point, and explicit go/no-go approval. Record the applied revision and outcome without recording credentials or customer data.

## Backup and restore workflow

Before a Production database is provisioned, its owner must approve measurable recovery point and recovery time objectives, retention, encryption, access, and storage location. Do not buy a database or backup service as part of this documentation task.

For an approved database service:

- Prefer provider-managed encrypted backups when they satisfy the approved recovery objectives. Otherwise use a documented PostgreSQL logical or physical backup method appropriate to that service and version.
- Keep backups independent of the live database and application credentials. Restrict who can read, restore, or delete them; encrypt them in transit and at rest.
- Record backup completion, scope, retention, and restore-point metadata, never credentials or customer contents, in operational records.
- Schedule and alert on backup failures. A successful backup job is not proof of recoverability.
- Restore a representative backup into an isolated, access-restricted target on a defined schedule. Verify schema revision and application-level integrity before treating the restore as successful. Never test by overwriting Production.
- Take or verify a recoverable point before a destructive migration. Define forward recovery as well as any safe downgrade path.

For local Development, the Compose volume supports persistence only. A disposable local database can be recreated from migrations and non-sensitive seed data. Do not copy Production data to Development. Any local dump containing real or sensitive information is out of scope and must not be placed in Git or the project's backup folders.

## Recovery decision

Application rollback and database recovery are separate operations. Reverting application code does not reverse a schema migration. The release owner must choose among a safe migration downgrade, forward-fix, or restore before execution, considering data loss and compatibility. Record the decision and the exact migration revision in the release/change record.

## Completion boundary

M2.10 remains `IN_PROGRESS`. Completion requires a real migration configuration and reviewed revision workflow, automated validation against disposable databases, an approved Production backup/retention design when Production storage exists, and a representative restore rehearsal with recorded evidence. This document establishes the no-cost policy foundation only; no database, backup schedule, or external storage was created or modified.
