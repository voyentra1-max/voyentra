
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from datetime import datetime, timezone
import json

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
STATIC = ROOT / "static"

def load(relative):
    with (REPO / relative).open(encoding="utf-8") as f:
        return json.load(f)

def get_board():
    milestones = load("docs/kanban/milestones.json")
    tasks = load("docs/kanban/tasks.json")
    legacy = load("docs/kanban/legacy-dashboard-mapping.json")

    records = tasks["tasks"]

    return {
        "project": "Voyentra",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "milestones": milestones["milestones"],
        "tasks": records,
        "legacy": legacy["records"],
        "counts": {
            "milestones": len(milestones["milestones"]),
            "tasks": len(records),
            "approved": sum(t["authority"] == "APPROVED" for t in records),
            "proposed": sum(t["authority"] == "PROPOSED" for t in records),
            "legacy": len(legacy["records"])
        }
    }

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC), **kwargs)

    def do_GET(self):
        if self.path == "/api/board":
            try:
                payload = json.dumps(
                    get_board(), ensure_ascii=False
                ).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Cache-Control", "no-store")
                self.send_header("X-Content-Type-Options", "nosniff")
                self.end_headers()
                self.wfile.write(payload)
            except Exception as exc:
                self.send_error(500, str(exc))
            return

        if self.path == "/":
            self.path = "/index.html"

        return super().do_GET()

    def do_PUT(self):
        self.send_error(405, "Dashboard is read-only")

    def do_POST(self):
        self.send_error(405, "Dashboard is read-only")

    def do_DELETE(self):
        self.send_error(405, "Dashboard is read-only")

if __name__ == "__main__":
    print("Voyentra Master Kanban")
    print("http://127.0.0.1:8765")
    print("Read-only repository connection")
    print("Press Ctrl+C to stop")
    ThreadingHTTPServer(
        ("127.0.0.1", 8765), Handler
    ).serve_forever()
