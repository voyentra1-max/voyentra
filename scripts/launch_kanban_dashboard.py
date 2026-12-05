#!/usr/bin/env python3
"""Start Voyentra's local read-only Kanban dashboard and open it in a browser."""

from __future__ import annotations

import fcntl
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

REPO = Path(__file__).resolve().parents[1]
SERVER = REPO / "tools/voyentra-kanban-dashboard/server.py"
URL = "http://127.0.0.1:8765"
BOARD_URL = f"{URL}/api/board"
STATE = Path(os.environ.get("XDG_STATE_HOME", Path.home() / ".local/state"))
STATE_DIR = STATE / "voyentra-kanban"


def dashboard_is_running() -> bool:
    try:
        with urlopen(BOARD_URL, timeout=1) as response:
            board = json.loads(response.read())
        return board.get("project") == "Voyentra" and isinstance(board.get("tasks"), list)
    except OSError, URLError, json.JSONDecodeError, TimeoutError:
        return False


def show_error(message: str) -> None:
    subprocess.run(
        ["zenity", "--error", "--title=Voyentra Kanban", f"--text={message}"],
        check=False,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def main() -> int:
    if not SERVER.is_file():
        show_error(f"Dashboard server was not found:\n{SERVER}")
        return 1

    STATE_DIR.mkdir(mode=0o700, parents=True, exist_ok=True)
    os.chmod(STATE_DIR, 0o700)
    lock_path = STATE_DIR / "launcher.lock"
    log_path = STATE_DIR / "server.log"

    with lock_path.open("a", encoding="utf-8") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not dashboard_is_running():
            with log_path.open("a", encoding="utf-8") as log:
                process = subprocess.Popen(
                    [sys.executable, str(SERVER)],
                    cwd=REPO,
                    stdin=subprocess.DEVNULL,
                    stdout=log,
                    stderr=subprocess.STDOUT,
                    start_new_session=True,
                    close_fds=True,
                )

            deadline = time.monotonic() + 12
            while time.monotonic() < deadline:
                if dashboard_is_running():
                    break
                if process.poll() is not None:
                    break
                time.sleep(0.25)
            else:
                process = None

            if not dashboard_is_running():
                details = ""
                if log_path.exists():
                    log_lines = log_path.read_text(encoding="utf-8", errors="replace").splitlines(
                        True
                    )[-12:]
                    details = "\n\nRecent server log:\n" + "".join(log_lines)
                show_error(
                    "The Kanban dashboard did not start. Check that port 8765 is available."
                    f"\n\nLog: {log_path}{details}"
                )
                return 1

    try:
        subprocess.Popen(
            ["xdg-open", URL],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
            close_fds=True,
        )
    except OSError as error:
        show_error(
            f"The dashboard is running at {URL}, but the browser could not be opened:\n{error}"
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
