# M1 workstation and infrastructure review

**Review date:** 6 December 2026
**Scope:** Read-only workstation checks plus the user-approved Restic backup and a temporary-file restore test.
**M1 status:** All seven M1 tasks remain `COMPLETE`; this review adds current evidence and records future follow-ups without changing task status.

## Verified during review

- Ubuntu 26.04.1 LTS is running. Python 3.14.4, uv 0.13.12, Git 2.53.0, Node.js 26.14.0, npm 11.21.3, pnpm 12.25.1, Docker 29.10.1, Docker Compose 5.8.1 and Restic 0.18.1 are available.
- The system root volume and `/srv/voyentra` are mounted from LUKS-backed devices.
- The Docker daemon is reachable by the project user.
- UFW and unattended-upgrades services are enabled and active. UFW defaults are inbound `DROP`, outbound `ACCEPT`, and forwarding `DROP`. Reading the live UFW rule listing requires root, so custom active rules were not independently enumerated in this review.
- The WD external drive is mounted at `/run/media/voyentra/My External HD`; its Restic repository is readable, and the configured password file has mode `0600`.
- The approved backup script completed successfully on 6 December 2026. The latest snapshot is `f5c3342f` (2026-12-06 01:47 IST) and includes `/srv/voyentra/projects`.
- `restic check --no-lock` checked all three snapshots and reported no errors.
- `README.md` from the latest snapshot was restored into a temporary directory; its SHA-256 matched the live file. The temporary restore directory was removed automatically after verification.

## Deferred for future implementation

- No scheduled Restic timer was present. Add backup scheduling/monitoring under the existing proposed task `M11.CONTINUITY.01` when that milestone is authorized.
- The restore check covered one representative project file, not a full disaster-recovery rehearsal. Use the existing proposed task `M9.RESILIENCE.01` for broader restoration testing.
- The configured backup policy retains daily, weekly and monthly snapshots. Keep reviewing the policy as backup volume grows.
- Custom live UFW rules were not enumerated because the status command requires root. Recheck them during a future privileged security review if the deployment rules change.

This review does not store secrets, backup contents or user files in the evidence document.
