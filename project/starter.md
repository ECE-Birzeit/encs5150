---
title: Starter Repository
document: "/project/ENCS5150-Project-Brief.docx"
documentLabel: "Project brief (Word)"
description: "Get your team's copy of the project template, run the Android app, the Spring Boot server and MySQL, and check that they are connected."
---

# Starter Repository

Every team starts the [course project](./) from the same template repository. It already holds an Android project, a Spring Boot project and a MySQL database in Docker, connected to each other. Don't create these yourselves: you get your copy of the template, run it, and build the project inside it.

::: tip No course-provided server
The Spring Boot server in the template is yours: your team writes its REST endpoints and runs it on your own laptop with Docker. Nobody runs a server for the course.
:::

## What's in it

```text
.
├── app/                     Android app (Android Studio)
│   └── src/main/java/edu/birzeit/encs5150/lostfound/
│       ├── MainActivity.java      the Check connection screen
│       ├── data/db/  data/api/  data/sync/
│       ├── model/
│       ├── ui/auth/  ui/home/  ui/reports/  ui/claims/
│       ├── ui/notifications/  ui/profile/  ui/admin/
│       └── util/
├── server/api/              Spring Boot server (IntelliJ IDEA)
│   └── src/main/java/edu/birzeit/encs5150/lostfound/api/
│       ├── LostfoundApiApplication.java
│       └── HealthController.java  GET /api/health
├── docker-compose.yml       starts MySQL and the server
└── README.md
```

| Part | Runs in | Talks to |
|:--|:--|:--|
| Android app | the emulator | the server, at `http://10.0.2.2:8080` |
| Spring Boot server | a Docker container | MySQL, inside Docker |
| MySQL 8.4 | a Docker container | |

There is no project code in it yet: only the package folders and one health check that proves the three parts reach each other. Everything else is yours to write.

## Step 1: Install Docker Desktop

You already have Android Studio and IntelliJ IDEA from the labs. You also need [Docker Desktop](https://www.docker.com/products/docker-desktop/){target="_blank"}, which runs MySQL and the server for you, so you don't install MySQL yourself.

- **Windows:** the installer asks to turn on **WSL 2**. Allow it and restart.
- **macOS:** pick the download for your chip (Apple silicon or Intel).
- **Linux:** Docker Engine with the Compose plugin works too.

Open Docker Desktop and wait until it says it's running.

## Get up to speed before you have a team

You don't have to wait for your team's repository to get everything running. The template is public, so you can clone it now and practise with it:

```sh
git clone https://github.com/BZU-ENCS5150-S5/encs5150-lost-found-template.git
```

In that copy, follow [Step 3](#step-3-start-mysql-and-the-server) and [Step 4](#step-4-run-the-app) until the app shows `"database":"UP"`, then read through the code. By the time your team's repository exists, your laptop is set up and you know where things go.

::: danger Practice only
Don't write project code in this copy. You can't push to it, and its history is separate from your team's repository, so nothing you commit here can be moved across. Once your team's repository exists, run `docker compose down` in this folder, delete the folder, and clone your team's repository instead.
:::

## Step 2: Get your team's repository

Your team's repository comes from [Classmoji](https://app.classmoji.io){target="_blank"}, the site the course uses for project repositories and grades. You need a GitHub account; make one with any email if you don't have one.

### Join the classroom

Each member does this once.

1. Open the class invite link: [app.classmoji.io/join/zrUeMxEYf2rOGu3n](https://app.classmoji.io/join/zrUeMxEYf2rOGu3n){target="_blank"}.
2. Click **Sign in to join** and sign in with GitHub.
3. The first time, Classmoji asks for your **Birzeit email** and emails you a 6-digit code: type it in within a few minutes. Then fill in your name and student ID.
4. Back on the invite page, click **Join class**.
5. Classmoji sends you to GitHub to accept the course's organization, **BZU-ENCS5150-S5**. Accept it, then go back to Classmoji. Until you accept, your membership shows as **Pending** and you can't open your team's repository.

If the link says it's no longer active, ask your TA for the current one.

### Form your team

Agree on your partner first. Teams are two students. **Only one** of you creates the team; the other joins it.

1. In the classroom, open **Repositories**. The project shows **No team yet** with a **Join a team** link. Click it.
2. **Member A:** under **Create a Team**, click **Create New Team**, type a team name and click **Create**. Classmoji creates the team and, a moment later, your team's private repository, copied from the template.
3. **Member B:** open the same page. Under **Join a Team**, find Member A's team and click **Join**.
4. Both of you now see the team under **Your Team**, and the repository is listed under **Repositories**.

::: warning Team names and deadline
- The team name becomes part of the repository's name, so keep it short and plain, for example `team-ahmad-sara`. Don't use your student IDs.
- If you join the wrong team, click **Leave Team** and join the right one.
- Teams close at the **formation deadline** shown on the page. After that you can't create, join or leave a team: ask your TA.
:::

### Clone your team's repository

Each member clones **the team's** repository. Its link is under **Repositories** in Classmoji. In Android Studio: **File → New → Project from Version Control**, paste the repository's URL, and choose a folder. Or in a terminal:

```sh
git clone <your team's repository URL>
```

Clone your team's repository, never the template itself: only your team's repository is graded. There's no submit button: whatever you push to it before the deadline is your submission.

## Step 3: Start MySQL and the server

Open a terminal in the repository folder (in Android Studio: the **Terminal** tab at the bottom) and run:

```sh
docker compose up -d --build
```

The first run downloads MySQL and builds the server, which takes a few minutes. Later runs take seconds. Then open [http://localhost:8080/api/health](http://localhost:8080/api/health){target="_blank"} in a browser:

```json
{"server":"UP","database":"UP"}
```

| Command | What it does |
|:--|:--|
| `docker compose up -d --build` | start both, rebuilding the server from your latest code |
| `docker compose ps` | list the running containers |
| `docker compose logs -f api` | follow the server's log; <kbd>Ctrl</kbd>+<kbd>C</kbd> stops following |
| `docker compose down` | stop both; the database keeps its data |
| `docker compose down -v` | stop both and delete the database's data |

## Step 4: Run the app

1. In Android Studio, open the repository folder itself (the one with `settings.gradle.kts`), if it isn't open already. Wait for the Gradle sync to finish.
2. Run the app on the emulator.
3. Tap **Check connection**. The first time, Android asks to allow **Nearby devices**: allow it. Android 17 blocks connections to your laptop without it.

| The app shows | Meaning |
|:--|:--|
| `HTTP 200` and `"database":"UP"` | app, server and database are all connected |
| `HTTP 503` and `"database":"DOWN"` | the server runs, but can't reach MySQL |
| `Server: unreachable` | the server isn't running, or the app can't reach it |

Try it: run `docker compose stop mysql`, tap again, then `docker compose start mysql`.

## Step 5: Work in it

### Android code

Put each class in the package for its kind of work. In the final discussion your TA looks for your code in these places:

| Package | Holds |
|:--|:--|
| `data.db` | the `SQLiteOpenHelper` and one DAO class per table |
| `data.api` | the REST calls and the JSON parsing |
| `data.sync` | the offline queue and **Sync Now** |
| `model` | plain Java classes: `User`, `Report`, `Claim`, ... |
| `ui.<feature>` | the screens, one package per feature |
| `util` | helpers with no screen: validation, hashing, the matching score |

Each empty package holds a `.gitkeep` file, because Git doesn't store empty folders. Delete it once the package has a class. `MainActivity` and its **Check connection** button are there to start from: replace them with your welcome screen when you get to it, and keep the request code as an example of a REST call on a background thread.

### Server code

Your endpoints go next to `HealthController` in `server/api`. You have two ways to run the server:

- **In Docker:** run `docker compose up -d --build` again after every change. Slow, but it's how your TA will run it.
- **In IntelliJ, while you write code:** open the `server/api` folder in IntelliJ, run `docker compose stop api` to free port 8080, then run `LostfoundApiApplication` as in [Exp 9](/experiments/exp9-spring-boot). MySQL keeps running in Docker, and IntelliJ's copy reaches it at `localhost:3306`.

To look inside the database, connect MySQL Workbench or IntelliJ's **Database** panel to `localhost`, port `3306`, database `lostfound`, user `lostfound`, password `lostfound`.

### Commit as you go

- Each member commits from their own GitHub account, in small commits with clear messages.
- Pull before you start working, and push when you finish, so you and your partner don't drift apart.
- Never force-push or rewrite pushed history. GitHub records when every push arrives, and that history is how your progress is seen.

## How the health check works

You don't need to change these files, but you should be able to explain them.

**The endpoint**, `server/api/.../HealthController.java`:

<<< @/snippets/project/HealthController.java{java}

If anything answers, the server is running, so `"server"` is always `UP`. `SELECT 1` is the smallest query MySQL can run: if it works, the server reaches the database and answers `200`; if it throws, it answers `503` with `"database":"DOWN"`.

**The containers**, `docker-compose.yml`:

<<< @/snippets/project/docker-compose.yml{yaml}

| Line | What it does |
|:--|:--|
| `image: mysql:8.4` | downloads and runs MySQL 8.4 |
| `MYSQL_DATABASE`, `MYSQL_USER`, `MYSQL_PASSWORD` | create the database and its user on the first start |
| `ports: "3306:3306"` | lets your laptop reach MySQL, for Workbench or IntelliJ |
| `volumes: mysql-data` | keeps the data when the container stops |
| `healthcheck` | Docker checks every 5 seconds whether MySQL is ready |
| `build: ./server/api` | builds the server with `server/api/Dockerfile` |
| `depends_on ... service_healthy` | starts the server only once MySQL is ready |
| `SPRING_DATASOURCE_URL` | inside Docker, MySQL is reached by its service name `mysql`, not `localhost` |

**The app's request**, in `MainActivity.java`:

<<< @/snippets/project/MainActivity.java{java}

The request runs on a background thread from an `ExecutorService` and comes back to the screen through a `Handler`, as in [Exp 8](/experiments/exp8-rest-api). `getErrorStream()` reads the body of a `503` too, so the app can show `"database":"DOWN"`. The manifest adds the `INTERNET` and `ACCESS_LOCAL_NETWORK` permissions, and `usesCleartextTraffic` to allow plain `http://` to your laptop.

## Troubleshooting

| Problem | Fix |
|:--|:--|
| `docker: command not found`, or `Cannot connect to the Docker daemon` | Docker Desktop isn't installed or isn't running. Start it and wait. |
| `port is already allocated` for 3306 | Your MySQL from Exp 10 is running. Stop it (Windows: **Services → MySQL80 → Stop**). |
| `port is already allocated` for 8080 | The server is also running in IntelliJ. Stop one of the two. |
| The browser shows the health page, the app says `unreachable` | **Nearby devices** isn't allowed. Open **Settings → Apps → Campus Lost & Found → Permissions** and allow it. |
| Android Studio says the Gradle plugin needs a newer version | Update Android Studio to the newest stable version. |
| `"database":"DOWN"` right after the first start | MySQL needs a few seconds the first time. Wait and refresh. |
| It works on the emulator, not on a real phone | `10.0.2.2` exists only in the emulator. Put your laptop's Wi-Fi IP address in `HEALTH_URL`, with the phone on the same network. |
