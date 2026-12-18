# InfraGuard Week 1: Two Services in Containers

Two small services, each in its own Docker container, talking to each other over a Docker network.

## Diagram

```
Browser --> web (port 8080) --> quotes-api (port 5000)
            [ Docker network: infraguard ]
```

- **quotes-api**: returns a random quote as JSON. Endpoints: `/quote` (optional `?category=motivation` or `devops`) and `/health`.
- **web**: shows the quote on a page. It reads the API address from the `QUOTES_URL` environment variable.

## Step 1: Check Docker works

```
docker run hello-world
```

![Hello world](screenshots/01-hello-world.jpeg)

## Step 2: Create the project files

Each service has its own folder with `app.py`, `requirements.txt` and a `Dockerfile`.

![Project files](screenshots/02-project-files.jpeg)

## Step 3: Build both images

```
docker build -t quotes-api ./quotes-api
docker build -t web ./web
docker images
```

![Images built](screenshots/images-built.jpeg)

## Step 4: Create the Docker network

Containers on a user-defined network can find each other by name.

```
docker network create infraguard
docker network ls
```

![Network created](screenshots/network-created.jpeg)

## Step 5: Run both containers

```
docker run -d --name quotes-api --network infraguard quotes-api
docker run -d --name web --network infraguard -p 8080:8080 -e QUOTES_URL=http://quotes-api:5000/quote web
docker ps
```

![Containers running](screenshots/containers-running.jpeg)

## Step 6: Open the web page

Open http://localhost:8080. The quote comes from the quotes-api container.

![Quote page](screenshots/quote-page.jpeg)


## Step 7: Test the category filter

Choosing "devops" in the dropdown shows only devops quotes. The address ends with `?category=devops`.

![Category filter](screenshots/category-filter.jpeg)

![Health check](screenshots/health-check.jpeg)

## Step 8: Check the API logs

```
docker logs quotes-api
```

![API logs](screenshots/api-logs.jpeg)

## Step 9: Confirm the API URL is an environment variable

```
docker inspect web --format '{{.Config.Env}}'
```

![Environment variable](screenshots/env-variable.jpeg)
