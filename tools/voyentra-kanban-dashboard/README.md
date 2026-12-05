# Voyentra Master Kanban Dashboard

Run locally:

    python3 server.py

Open:

    http://127.0.0.1:8765

The dashboard reads:
- docs/kanban/milestones.json
- docs/kanban/tasks.json
- docs/kanban/legacy-dashboard-mapping.json

It displays all repository records and is intentionally read-only.
Approved task statuses remain governed by docs/PROJECT_KANBAN.md.
The server binds only to 127.0.0.1.

## Desktop launch on Ubuntu

Search the Applications menu for **Voyentra Master Kanban**, or open the desktop
shortcut with the same name. The launcher starts the local server when needed
and opens the dashboard in the default browser. It reuses an already-running
Voyentra dashboard and writes startup logs under
`~/.local/state/voyentra-kanban/`.

The desktop shortcut runs `scripts/launch_kanban_dashboard.py`. Keep the
repository at `/srv/voyentra/projects/voyentra` or update the launcher's command
after moving it.
