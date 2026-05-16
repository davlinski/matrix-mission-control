import argparse
import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()
API_BASE = os.getenv("API_BASE_URL", "http://localhost:8000")


def roster() -> None:
    res = requests.get(f"{API_BASE}/api/agents", timeout=10)
    res.raise_for_status()
    for agent in res.json():
        status = (agent.get("status") or {}).get("status", "unknown")
        machine = (agent.get("machine") or {}).get("name", "no machine")
        print(f"{agent['emoji']} {agent['agent_id']:<10} {status:<10} {agent['role']:<18} {machine}")


def inject(skill_id: str, agent_id: str) -> None:
    res = requests.post(f"{API_BASE}/api/injections", json={"target_agent_id": agent_id, "skill_id": skill_id, "operator": "Kilroy", "dry_run": True}, timeout=10)
    res.raise_for_status()
    data = res.json()
    print(f"queued dry-run injection #{data['id']}: {skill_id} -> {agent_id}")
    print(data.get("dry_run_output") or "")


def main() -> int:
    parser = argparse.ArgumentParser(prog="mc")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("roster")
    inject_parser = sub.add_parser("inject")
    inject_parser.add_argument("skill_id")
    inject_parser.add_argument("agent_id")
    args = parser.parse_args()

    if args.cmd == "roster":
        roster()
    elif args.cmd == "inject":
        inject(args.skill_id, args.agent_id)
    return 0


if __name__ == "__main__":
    sys.exit(main())
