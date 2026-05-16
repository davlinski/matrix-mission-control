# Deploy Mission Control Fast

## Fastest demo path: Render Blueprint

This repo includes `render.yaml` and `Dockerfile.prod` so the whole app can deploy as:

- one Dockerized FastAPI web service
- one managed Postgres database
- React/Vite built into static files and served by FastAPI

That avoids CORS and split-service environment wiring for the demo.

### Steps

1. Push this folder to a GitHub repo.
2. In Render, choose **New → Blueprint**.
3. Select the repo.
4. Render will detect `render.yaml`.
5. Apply the blueprint.
6. Open the generated `mission-control` web service URL.

The app seeds itself on first boot.

## Local production-style run

```bash
docker build -f Dockerfile.prod -t mission-control .
docker run --rm -p 8000:8000 \
  -e DATABASE_URL="postgresql+psycopg://mission:mission@host.docker.internal:5432/mission_control" \
  mission-control
```

Then open:

```txt
http://localhost:8000
```

## Local dev run

```bash
cp .env.example .env
docker compose up --build
```

Then open:

```txt
http://localhost:5173
```

## Later long-term options

Once the demo proves useful, split into a more production-shaped setup:

- Frontend: Vercel, Cloudflare Pages, or Render Static Site
- API: Render, Fly.io, Railway, or your own VPS
- Database: managed Postgres
- Daemons: local machines only, calling the public API over Tailscale/VPN or authenticated HTTPS
