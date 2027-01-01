# Week 3: Nginx Gateway, Health Checks, and Graceful Errors

This week I put an Nginx reverse proxy in front of the InfraGuard services, so the whole app is reachable through one port. I also made the system keep working when a service goes down.

## Architecture

```
Browser → http://localhost:8080 → nginx
                                    ├── /      → web
                                    └── /api/  → quotes-api → db
```

- **nginx** is the only service that publishes a port (`8080`).
- **web**, **quotes-api**, and **db** are reachable only inside Docker.
- **nginx** and **web** are on the `frontend` network. **quotes-api** is on both `frontend` and `backend`. **db** and **adminer** are on `backend` only.

## What changed

- Added an `nginx` service with `nginx/nginx.conf`. `/` goes to `web`, and `/api/` goes to `quotes-api` with the `/api` prefix stripped.
- Removed the `ports:` mappings from `web`, `quotes-api`, `db`, and `adminer`.
- Added `restart: unless-stopped` to all app services.
- Added health checks to `web` and `quotes-api`. The API has a `/health` route that returns `{"status": "ok"}`.
- The web page calls `/api/quote` through the gateway. If the request fails or times out after 3 seconds, it shows "Quotes are unavailable right now. Please try again in a moment."
- The API returns JSON errors: `400` for empty input and `500` for database failures.

## How to run

```bash
docker compose up -d --build
```

Open `http://localhost:8080`.

## How to test

| Check | Command | Expected |
|---|---|---|
| Page through the gateway | `curl -i http://localhost:8080/` | `200 OK`, HTML |
| API through the gateway | `curl -i http://localhost:8080/api/quote` | `200 OK`, JSON quote |
| API not reachable directly | `curl http://localhost:5000` | Connection refused |
| Invalid input | `curl -s -X POST http://localhost:8080/api/quote -H "Content-Type: application/json" -d '{"text": ""}' -w "\nHTTP status: %{http_code}\n"` | `{"error":"text is required"}`, `HTTP status: 400` |
| API down | `docker compose stop quotes-api`, then reload the page | Friendly message, no error page |
| Recovery | `docker compose start quotes-api` | Quote returns again |

## Screenshots

**1. Normal use through one port**
![Normal use](screenshots/week3/01-normal-use.png)

**2. Invalid input returns JSON 400**
![Invalid input](screenshots/week3/02-invalid-input.png)

**3. API stopped, friendly message shown**
![API stopped](screenshots/week3/03-api-stopped.png)

**4. Recovery after restarting the API**
![Recovery](screenshots/week3/04-recovery.png)

#