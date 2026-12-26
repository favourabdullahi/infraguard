# Week 2: Running the App with Docker Compose

In Week 1, I started each part of the app with a separate command. In Week 2, I set it up so one command starts everything, and the quotes are saved so they don't disappear when the app stops.

 What the app has

- A database that stores the quotes
- An API that gives a random quote and saves new ones
- A web page that shows a quote and has a form to add your own
- Adminer that lets you look at the database in your browser

## How to start it

```bash
cp .env.example .env
docker compose up --build -d
```

Then open the web page on port 8080.

## What I did

1. I wrote one file, `docker-compose.yml`, that lists all the parts of the app.
2. I moved the database password into a `.env` file, so it isn't shared on GitHub.
3. I connected the API to the database and made it wait until the database was ready.
4. I added a form to the web page so new quotes can be saved.
5. I tested the app in the browser and with curl.
6. I stopped the app and started it again. The quotes were still there.
7. I added Adminer so I could look at the database in my browser.

## Screenshots

### 1. Starting the app with one command
![Starting the app](screenshots/week2/01-compose-up.png)

One command started the database, API, and web page.

### 2. The web page showing a quote
![Web page](screenshots/week2/02-web-page.png)

Each time the page loads, it picks a random quote.

### 3. Adding a new quote
![Adding a quote](screenshots/week2/03-add-quote.png)

I typed a quote into the form, and it was saved.

### 4. Quotes after restarting
![After restarting](screenshots/week2/04-restart.png)

I stopped the app and started it again. The quotes were still there.

### 5. Quotes in the database
![Database](screenshots/week2/05-psql.png)

This shows every quote saved in the database.

### 6. Testing the API
![API test](screenshots/week2/06-api-curl.png)

This shows the API sending back a quote.

### 7. Browsing the database with Adminer
![Adminer](screenshots/week2/07-adminer.png)

Adminer shows the same quotes in a web page.

## Problems I ran into

- **The API wouldn't start.** It was missing a file it needed. I added it and rebuilt.
- **The web page wouldn't load.** Some of its files were empty or in the wrong place. I fixed them.
- **My password file was uploaded to GitHub.** I removed it and added it to the list of files Git should ignore.

## What I learned

- Starting several parts of an app with one command saves time.
- Saved data stays put when the app stops, as long as I don't delete it on purpose.
- Passwords should stay out of shared code.