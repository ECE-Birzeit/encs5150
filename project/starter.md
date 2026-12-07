---
title: Build the Starter Project
description: "Step by step: the Android app, the Spring Boot server and MySQL in Docker, connected through a health check."
---

# Build the Starter Project

The [course project](./) starts from a repository with three parts already connected: an Android app, a Spring Boot server and a MySQL database. This page builds that repository from nothing, one step at a time, so you know what every file in it does.

If your TA gave you a Classmoji link, your team's repository already holds all of this. Read the page anyway: the last steps run and test it.

## Objectives

- Lay out one repository that holds an Android project and a Spring Boot project side by side.
- Run MySQL and the Spring Boot server in Docker with one command.
- Write a health endpoint that checks the server and the database.
- Call it from the app and read the result.

## What you build

```text
campus-lost-found/
├── app/                     Android project (Android Studio)
├── server/api/              Spring Boot project (IntelliJ IDEA)
├── docker-compose.yml       starts MySQL and the server
└── README.md
```

| Part | Runs in | Talks to |
|:--|:--|:--|
| Android app | the emulator | the server, at `http://10.0.2.2:8080` |
| Spring Boot server | a Docker container | MySQL, at `mysql:3306` inside Docker |
| MySQL 8.4 | a Docker container | nothing |

You need Android Studio and IntelliJ IDEA from the labs (see the [Setup Guide](/setup/) and [Exp 9](/experiments/exp9-spring-boot)), and [Docker Desktop](https://www.docker.com/products/docker-desktop/){target="_blank"}. On Windows, Docker Desktop asks to turn on **WSL 2**: allow it and restart. You don't need MySQL installed: Docker runs it.

## Step 1: Create the Android project

Create a project as in the [Setup Guide](/setup/#_3-create-a-lab-project), with these values:

| Field | Value |
|:--|:--|
| Template | **Empty Views Activity** |
| Name | `Campus Lost & Found` |
| Package name | `edu.birzeit.encs5150.lostfound` |
| Save location | a new, empty folder, for example `campus-lost-found` |
| Language | **Java** |
| Minimum SDK | **API 24** |

The folder you chose is the **repository root**: Android Studio puts `app/`, `settings.gradle.kts` and `gradlew` directly inside it. Everything else on this page goes in the same folder.

## Step 2: Add the package folders

The project grows to dozens of classes, so give each kind its own package now. In the **Project** panel, right-click the package `edu.birzeit.encs5150.lostfound` → **New → Package**, and create each of these:

| Package | Holds |
|:--|:--|
| `data.db` | the `SQLiteOpenHelper` and one DAO class per table |
| `data.api` | the REST calls and the JSON parsing |
| `data.sync` | the offline queue and **Sync Now** |
| `model` | plain Java classes: `User`, `Report`, `Claim`, ... |
| `ui.auth`, `ui.home`, `ui.reports`, `ui.claims`, `ui.notifications`, `ui.profile`, `ui.admin` | the screens, one package per feature |
| `util` | helpers with no screen: validation, hashing, the matching score |

Git doesn't store empty folders. Until a package has a class, put an empty file named `.gitkeep` in its folder, or the package disappears when your partner clones the repository.

## Step 3: Create the Spring Boot project

Open [start.spring.io](https://start.spring.io){target="_blank"} and fill in the form as in [Exp 9](/experiments/exp9-spring-boot#step-2-create-the-project-with-spring-initializr), with these values:

| Field | Value |
|:--|:--|
| Project | **Maven** |
| Language | **Java** |
| Spring Boot | the newest version **without** `SNAPSHOT` or `M` |
| Group | `edu.birzeit.encs5150` |
| Artifact | `lostfound-api` |
| Package name | `edu.birzeit.encs5150.lostfound.api` |
| Packaging | **Jar** |
| Java | **21** |
| Dependencies | **Spring Web**, **Spring Data JPA**, **MySQL Driver** |

Click **Generate** and extract the zip. Inside the repository root, make a folder `server`, and move the extracted project into it, renamed to `api`, so that `pom.xml` sits at `server/api/pom.xml`.

Delete the generated test, `server/api/src/test/.../LostfoundApiApplicationTests.java`. It starts the whole server, which fails whenever MySQL isn't running, and then the Docker build in Step 6 fails with it.

## Step 4: Point the server at MySQL

Open `server/api/src/main/resources/application.properties` and replace its contents with:

<<< @/snippets/project/application.properties{properties}

These are the same settings as in [Exp 10](/experiments/exp10-spring-data-jpa), with two differences:

- The database, user and password are the ones Docker creates in Step 6, not your own MySQL's.
- `connection-timeout` makes the server give up on MySQL after 3 seconds instead of 30, so the health check in the next step answers quickly when the database is down.

## Step 5: The health endpoint

Open `server/api` in IntelliJ. In the package `edu.birzeit.encs5150.lostfound.api`, create a class `HealthController` and replace its contents with:

<<< @/snippets/project/HealthController.java{java}

`GET /api/health` answers in two parts:

- If anything answers at all, the server is running, so `"server"` is always `UP`.
- `SELECT 1` is the smallest query MySQL can run. If it works, the server can reach the database: `200 OK` with `"database":"UP"`. If it throws, `503 Service Unavailable` with `"database":"DOWN"`.

`JdbcTemplate` runs plain SQL. Spring Data JPA brings it with it, and Spring passes it to the constructor as in [Exp 9](/experiments/exp9-spring-boot).

## Step 6: Run MySQL and the server in Docker

Docker runs each program in a **container**: a small, isolated Linux system with only that program in it. A container starts from an **image**, and the image is built from a recipe called a `Dockerfile`.

**The server's image.** Create `server/api/Dockerfile` (no extension) with:

<<< @/snippets/project/Dockerfile{dockerfile}

The first half builds the jar with Maven, the same way IntelliJ does. The second half copies only the jar into a smaller image that has Java and nothing else, and runs it.

**Both containers together.** Create `docker-compose.yml` in the **repository root** with:

<<< @/snippets/project/docker-compose.yml{yaml}

| Line | What it does |
|:--|:--|
| `image: mysql:8.4` | downloads MySQL 8.4; no installer needed |
| `MYSQL_DATABASE`, `MYSQL_USER`, `MYSQL_PASSWORD` | create the database and user on the first start |
| `ports: "3306:3306"` | makes MySQL reachable from your laptop, for Workbench or IntelliJ |
| `volumes: mysql-data` | keeps the data when the container stops |
| `healthcheck` | Docker asks MySQL every 5 seconds whether it's ready |
| `build: ./server/api` | builds the server from the `Dockerfile` in Step 6 |
| `depends_on ... service_healthy` | starts the server only once MySQL is ready |
| `SPRING_DATASOURCE_URL` | overrides the URL from Step 4: inside Docker, MySQL is the service name `mysql`, not `localhost` |

Start Docker Desktop, open a terminal in the repository root, and run:

```sh
docker compose up -d --build
```

The first run downloads MySQL and Maven and builds the server: a few minutes. Then open [http://localhost:8080/api/health](http://localhost:8080/api/health){target="_blank"}:

```json
{"server":"UP","database":"UP"}
```

| Command | What it does |
|:--|:--|
| `docker compose up -d --build` | start both, rebuilding the server from your latest code |
| `docker compose ps` | list the running containers |
| `docker compose logs -f api` | follow the server's log; <kbd>Ctrl</kbd>+<kbd>C</kbd> stops following |
| `docker compose stop mysql` | stop only MySQL (try it, then refresh the health page) |
| `docker compose down` | stop both; the data stays |
| `docker compose down -v` | stop both and delete the data |

::: tip Working on the server
Rebuilding the image after every change is slow. While you write server code, run `docker compose stop api`, then run `LostfoundApiApplication` from IntelliJ as in Exp 9. MySQL keeps running in Docker, and IntelliJ's copy reaches it at `localhost:3306`, the URL from Step 4.
:::

## Step 7: Check the connection from the app

**Permissions.** Open `app/src/main/AndroidManifest.xml`. Above `<application`, add:

```xml
<uses-permission android:name="android.permission.INTERNET" />
<uses-permission android:name="android.permission.ACCESS_LOCAL_NETWORK" />
```

and inside the `<application` tag, add the attribute:

```xml
android:usesCleartextTraffic="true"
```

`INTERNET` allows network access at all. Android 17 also blocks connections to computers on your own network, which includes your laptop as the emulator sees it, until the user allows **Nearby devices**: that is `ACCESS_LOCAL_NETWORK`. `usesCleartextTraffic` allows plain `http://`, since the server on your laptop has no HTTPS.

**The layout.** Replace `app/src/main/res/layout/activity_main.xml` with:

<<< @/snippets/project/activity_main.xml{xml}

**The code.** Replace `MainActivity.java` with:

<<< @/snippets/project/MainActivity.java{java}

The request runs on a background thread from an `ExecutorService`, and the result comes back to the screen through a `Handler`, the same pattern as [Exp 8](/experiments/exp8-rest-api). `getErrorStream()` reads the body of a `503` too, so the app shows `"database":"DOWN"` instead of only an error code.

## Step 8: Test all three parts

Run the app on the emulator and tap **Check connection**. Allow **Nearby devices** when Android asks. Then break each part on purpose:

| Do this | The app shows |
|:--|:--|
| nothing; everything runs | `HTTP 200` and `{"server":"UP","database":"UP"}` |
| `docker compose stop mysql` | `HTTP 503` and `{"server":"UP","database":"DOWN"}`, after about 3 seconds |
| `docker compose stop api` | `Server: unreachable (ConnectException)` |

Run `docker compose start mysql api` to bring both back.

## Step 9: Put it in Git

In the repository root, check that `.gitignore` keeps build output out of Git. Android Studio's file already covers the app. Add the server's:

```text
server/api/target/
```

Then commit and push:

```sh
git init -b main
git add .
git commit -m "Starter: Android app, Spring Boot server, MySQL in Docker, health check"
```

Create an empty repository on GitHub, then follow the commands GitHub shows under **push an existing repository**. From here on, each member commits their own work from their own account.

## Troubleshooting

| Problem | Fix |
|:--|:--|
| `Cannot connect to the Docker daemon` | Docker Desktop isn't running. Start it and wait until it says it's running. |
| `port is already allocated` for 3306 | Your MySQL from Exp 10 is running. Stop it (Windows: **Services → MySQL80 → Stop**), or change the compose line to `"3307:3306"` and use port 3307 on your laptop. |
| `port is already allocated` for 8080 | The server is also running in IntelliJ. Stop one of the two. |
| The browser shows the health page, the app says `unreachable` | **Nearby devices** isn't allowed. Open **Settings → Apps → Campus Lost & Found → Permissions** and allow it. |
| The Docker build fails in `mvn package` with a test error | The generated test is still there. Delete it (Step 3). |
| `"database":"DOWN"` right after the first start | MySQL needs a few seconds the first time. Wait and refresh. |
| It works on the emulator, not on a real phone | `10.0.2.2` exists only in the emulator. Use your laptop's Wi-Fi IP address in `HEALTH_URL`, with the phone on the same network. |
