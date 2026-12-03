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
The API connects to PostgreSQL through the internal hostname `db` on port 5432. The database port is not published to the host.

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
