# Docker Development Workflow

## Services
- Web: Next.js at http://127.0.0.1:3000
- API: FastAPI at http://127.0.0.1:8000
- Database: PostgreSQL 18 on the internal backend network

## Initial setup
1. Copy `.env.example` to `.env`.
2. Replace the placeholder password with a secure random password.
3. Run `chmod 600 .env`.
4. Start with `docker compose up -d --build`.

## Daily commands
- Start: `docker compose up -d`
- Rebuild: `docker compose up -d --build`
- Status: `docker compose ps`
- Logs: `docker compose logs -f`
- API logs: `docker compose logs -f api`
- Web logs: `docker compose logs -f web`
- Database logs: `docker compose logs -f db`
- API health: `curl http://127.0.0.1:8000/health`
- Stop: `docker compose down`

## Persistence
PostgreSQL data is stored in the `postgres_data` named volume. Frontend dependencies and build cache also use named volumes. `docker compose down` preserves these volumes.

**Never use `docker compose down -v` for routine shutdown.** It deletes named volumes, including the local database.

## Database access
The API connects to PostgreSQL through the hostname `db` on port 5432 over the Compose backend network. The database port is not published to the host.

Access PostgreSQL with `docker compose exec db sh`, then run `psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"` inside the container.

## Security
- Never commit `.env` or real credentials.
- Keep `.env` permissions restricted with `chmod 600 .env`.
- Use `.env.example` only as a placeholder template.
- Keep development ports bound to localhost.
- This local Compose stack is the Development environment only.
- Production uses separate infrastructure, database, credentials, secrets and storage.
- Never place Production credentials or real customer data in this local environment.
- CI testing uses isolated, disposable resources; it is not a third permanent environment.

## Troubleshooting
- Inspect containers: `docker compose ps`
- Inspect recent API logs: `docker compose logs --tail=100 api`
- Validate Compose without printing resolved secrets: `docker compose config --quiet`
- Rebuild API: `docker compose build api`
- Rebuild web: `docker compose build web`

## Scope
This Compose configuration is exclusively for the permanent Development environment, not Production. Production requires separately managed infrastructure, hardened images, isolated configuration and secrets, database backups, monitoring, deployment controls and rollback procedures. Automated CI tests use disposable resources and do not constitute a permanent QA or staging environment.

## Container security and network isolation

The Development Compose stack follows least-privilege principles:

| Service | Runtime identity | Network |
|---|---|---|
| Web | `node` (UID 1000) | `frontend` |
| API | `appuser` (UID 10001) | `backend` |
| Database | `postgres` | `backend` |

The PostgreSQL image's default `docker exec` identity may report root. Verify the actual PostgreSQL server process with:

`docker compose exec db ps -eo pid,ppid,user,comm`

The database server must run as the `postgres` user.

Network boundaries:
- The database and API communicate over the Compose backend network.
- The frontend and backend are separate Compose networks; neither is configured with Docker's `internal: true` option. This provides service-network separation, not an outbound-network or internet-egress restriction.
- The frontend is attached only to the frontend network.
- The database port is not published to the host.
- Web and API ports are bound to host loopback addresses.
- Do not connect the frontend directly to PostgreSQL.
- Do not weaken network separation merely to enable future frontend/API integration.

Frontend-to-API communication has not yet been implemented. Its design must explicitly account for browser access, server-side requests, authentication, authorization and network boundaries. Select the integration approach when implementing that feature.

## Source bind mounts and file permissions

The API development service bind-mounts `./apps/api` into `/app/apps/api`.

A bind mount replaces the corresponding files copied into the image. Host filesystem permissions therefore affect the non-root API user inside the container.

Python source files must be readable by the container's `appuser`. A typical source-file permission is `644`; directories must have appropriate execute/traverse permissions.

If Uvicorn reload fails with `PermissionError`:
1. Inspect the affected host paths and permissions using `namei -l` and `stat`.
2. Correct only the affected source-file permissions.
3. Restart the API container.
4. Verify container health and the `/health` endpoint.

Never apply broad permission changes to `.env`, credentials, private keys or other sensitive files.

## Health checks

The current `/health` endpoint is a lightweight liveness check. It confirms that the API responds; it does not verify database availability.

The architecture requires separate health and readiness endpoints. Implement readiness checks when essential dependencies, including PostgreSQL, are integrated into application startup and request handling.

After API changes or restarts, verify:

- `docker compose ps`
- `curl --max-time 5 http://127.0.0.1:8000/health`
- `docker compose logs --tail=100 api`

A successful health response should return HTTP 200.

## Production isolation requirements

The local Compose stack is not a Production deployment template.

Production implementation must provide:
- Separate infrastructure and deployment resources.
- Separate database and persistent storage.
- Production-only credentials and managed secrets.
- Restricted service identities and least-privilege permissions.
- Explicit ingress and private service-network boundaries.
- TLS for external communication.
- Controlled database migrations and tested backup restoration.
- Monitoring, audit logging, deployment approvals and rollback procedures.
- No dependency on the developer workstation.
- No Production secrets or customer data in Development or CI.

Production infrastructure must be designed and reviewed before deployment. Do not provision paid infrastructure as part of local Development isolation work.
