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

## Running it

```bash
docker compose up -d --build
```

Open `http://localhost:8080`. The page and the quote both load through the gateway.

![Normal use through one port](screenshots/week3/01-normal-use.png)

## What changed

- Added an `nginx` service with `nginx/nginx.conf`. `/` goes to `web`, and `/api/` goes to `quotes-api` with the `/api` prefix stripped.
- Removed the `ports:` mappings from `web`, `quotes-api`, `db`, and `adminer`.
- Added `restart: unless-stopped` to all app services.
- Added health checks to `web` and `quotes-api`. The API has a `/health` route that returns `{"status": "ok"}`.
- The web page calls `/api/quote` through the gateway. If the request fails or times out after 3 seconds, it shows "Quotes are unavailable right now. Please try again in a moment."
- The API returns JSON errors: `400` for empty input and `500` for database failures.

## Failure handling

### API down

When `quotes-api` is stopped, the page shows a friendly message instead of an error page.

```bash
docker compose stop quotes-api
```

![API stopped, friendly message shown](screenshots/week3/03-api-stopped.png)

### Invalid input

The API rejects an empty quote with a JSON `400` error.

```bash
curl -s -X POST http://localhost:8080/api/quote \
  -H "Content-Type: application/json" \
  -d '{"text": ""}' \
  -w "\nHTTP status: %{http_code}\n"
```

![Invalid input returns JSON 400](screenshots/week3/02-invalid-input.png)

### Recovery

Starting the API again brings the quotes back without restarting the rest of the stack.

```bash
docker compose start quotes-api
```

![Recovery after restarting the API](screenshots/week3/04-recovery.png)

## How to test

| Check | Command | Expected |
|---|---|---|
| Page through the gateway | `curl -i http://localhost:8080/` | `200 OK`, HTML |
| API through the gateway | `curl -i http://localhost:8080/api/quote` | `200 OK`, JSON quote |
| API not reachable directly | `curl http://localhost:5000` | Connection refused |
| Invalid input | `curl -s -X POST http://localhost:8080/api/quote -H "Content-Type: application/json" -d '{"text": ""}' -w "\nHTTP status: %{http_code}\n"` | `{"error":"text is required"}`, `HTTP status: 400` |
| API down | `docker compose stop quotes-api`, then reload the page | Friendly message, no error page |
| Recovery | `docker compose start quotes-api` | Quote returns again |

