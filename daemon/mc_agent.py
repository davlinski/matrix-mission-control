import os
import socket
import time
from uuid import uuid4

import psutil
import requests
from dotenv import load_dotenv

load_dotenv()

API_BASE = os.getenv("API_BASE_URL", "http://localhost:8000")
AGENT_ID = os.getenv("MC_AGENT_ID", "stella")
DAEMON_VERSION = "0.1.0"
SESSION_ID = str(uuid4())


def heartbeat() -> None:
    payload = {
        "agent_id": AGENT_ID,
        "status": "running",
        "current_task": f"Daemon online on {socket.gethostname()}",
        "pid": os.getpid(),
        "cpu_pct": psutil.cpu_percent(interval=0.2),
        "mem_mb": round(psutil.Process(os.getpid()).memory_info().rss / 1024 / 1024, 2),
        "runtime_state": "active",
        "session_id": SESSION_ID,
        "daemon_version": DAEMON_VERSION,
    }
    requests.post(f"{API_BASE}/api/status", json=payload, timeout=10).raise_for_status()


if __name__ == "__main__":
    print(f"mc-agent starting for {AGENT_ID}; API={API_BASE}")
    while True:
        try:
            heartbeat()
            print("heartbeat posted")
        except Exception as exc:
            print(f"heartbeat failed: {exc}")
        time.sleep(30)
