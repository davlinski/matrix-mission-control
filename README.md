# Kilroy's Angels Mission Control

A full-stack starter for **Mission Control**: a Postgres-backed operations console for managing agent identities, souls, skills, machines, heartbeats, skill injections, and activity logs.

## Stack

- **Frontend:** React + Vite + TypeScript
- **Styling:** Tailwind CSS
- **Backend:** FastAPI + SQLAlchemy 2.x + Alembic-ready structure
- **Database:** Postgres 16
- **Daemon:** Python heartbeat/command polling starter
- **CLI:** Python `mc` companion starter
- **Local orchestration:** Docker Compose

## Quick start

```bash
cp .env.example .env
docker compose up --build
```

Then open:

- Web UI: http://localhost:5173
- API docs: http://localhost:8000/docs
- Postgres: localhost:5432, database `mission_control`

The API seeds sample agents, machines, skills, identities, statuses, injections, and activity on startup when the database is empty.

## Useful commands

```bash
# Run everything
docker compose up --build

# Reset database volume
docker compose down -v

# API only logs
docker compose logs -f api

# Web only logs
docker compose logs -f web
```

## Project layout

```text
apps/
  web/      React/Vite Mission Control UI
  api/      FastAPI service backed by Postgres
daemon/     mc-agent heartbeat/command loop starter
cli/        mc CLI starter
scripts/    helper scripts
```

## What works now

- Mission Control dashboard
- Agent roster
- Agent detail/chamber page
- Skills library
- Injection queue
- Machines page
- Activity log
- Postgres schema
- API endpoints
- Seed data
- Basic daemon starter
- Basic CLI starter

## Backend entities

- Machines
- Agents
- AgentStatus
- Skills
- SkillInstallations
- SkillInjections
- IdentityFiles
- IdentityCommits
- ActivityLog
- Missions
- KnowledgePacks

## Notes

This starter intentionally replaces Airtable with Postgres from day one. The schema keeps the Airtable concepts but normalizes machines, live status, missions, and knowledge packs so Mission Control can grow beyond AIM.

## Fast demo deploy

This package now includes a one-service production deployment path:

```txt
Dockerfile.prod  # builds React and serves it from FastAPI
render.yaml      # Render Blueprint: web service + managed Postgres
DEPLOY.md        # deployment notes
```

For the fastest public demo, push this folder to GitHub and create a Render Blueprint from the repo.
