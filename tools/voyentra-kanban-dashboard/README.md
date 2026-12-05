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
