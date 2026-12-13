---
title: Course Project
document: "/project/ENCS5150-Project-Brief.pdf"
documentLabel: "Project brief (PDF)"
description: "Campus Lost & Found: the ENCS5150 course project, its requirements, marks, starter repository and how it is graded."
---

# Course Project: Campus Lost & Found

Every semester students lose ID cards, keys, wallets, USB drives and phones on campus, and other students find them with no way to reach the owner. In the course project you build **Campus Lost & Found**, an Android app where students report lost and found items, search them, claim what is theirs, and follow the recovery, while an administrator reviews reports and claims.

The project uses everything from the labs: Activities and layouts (Exp 1–2), Intents (Exp 3), SQLite (Exp 4), animation (Exp 5), SharedPreferences (Exp 6), Fragments (Exp 7), REST (Exp 8) and Spring Boot with MySQL (Exp 9–10).

| | |
|:--|:--|
| Team | two students |
| Duration | four weeks |
| Marks | 100 for the team, scaled by each member's discussion score out of 15 (see [Final mark](#final-mark)) |
| Weight | 40% of the course grade, unless your instructor announces otherwise |
| Deadline | **Tuesday, 5 January 2027, 23:59**: your last push to the team repository |
| Language | Java with XML layouts; minimum SDK 24, target SDK 37 |
| Server | your team's own Spring Boot server with MySQL, from the starter. **There is no course-provided server.** |

::: info The project brief
The full specification of every module is in the [project brief (PDF)](/project/ENCS5150-Project-Brief.pdf){target="_blank"}. This page summarizes it and adds the clarifications below.
:::

::: warning Clarifications to the project brief
These apply on top of the brief. Where the two differ, this page is the one that counts.

1. **There is no course-provided server.** Your team writes its own REST endpoints in the starter's Spring Boot server (`server/api/`) and runs it on your own laptop with Docker.
2. **The administrator login is fixed.** The brief says your instructor gives it to you separately. Instead, every app ships with `admin@lostfound.test` and password `Admin#5150` ([details](#the-two-roles)).
3. **There are two databases.** The app keeps its own data in SQLite on the phone, which is what works offline. Your server keeps its data in MySQL in Docker ([details](#database)).
4. **Weight:** the project is 40% of the course grade, unless your instructor announces otherwise.
:::

## The two roles

| Role | What they do |
|:--|:--|
| **Student** | register and log in; report lost or found items; browse, search and save reports; submit claims; follow their reports and claims; get notifications; edit their profile |
| **Administrator** | approve or reject reports; review claims; update statuses; manage categories and campus locations; deactivate accounts; see statistics |

Your app must ship with this administrator account, created automatically on first run and stored hashed like every password. Students can't register as administrators.

| Email | Password |
|:--|:--|
| `admin@lostfound.test` | `Admin#5150` |

Your TA logs in with it to test the administrator screens. It's a test account for this project only.

## Requirements and marks

| # | Module | Marks |
|:--|:--|:--|
| 1 | Welcome, introduction and connectivity | 4 |
| 2 | Registration, login and account security | 10 |
| 3 | Student dashboard and navigation | 5 |
| 4 | Create and manage lost and found reports | 12 |
| 5 | Browse, search, filter and item details | 10 |
| 6 | Smart matching of lost and found reports | 8 |
| 7 | Favorites and saved searches | 5 |
| 8 | Claims and item recovery | 10 |
| 9 | Notifications and activity history | 5 |
| 10 | Profile, contact and campus information | 4 |
| 11 | Administrator dashboard and management | 12 |
| 12 | Database design and integrity | 5 |
| 13 | REST API, offline mode and synchronization | 5 |
| 14 | UI quality, code organization and error handling | 5 |
| | **Total** | **100** |

### 1. Welcome and connectivity

- A welcome screen with the app name, a logo and a short animation, then an introduction screen with **Connect** and **Continue Offline**.
- **Connect** makes a real REST request, for example for the categories or the campus locations, and shows whether it worked. A failed connection must not crash the app or block offline use.
- A small connection or sync indicator on the main screens.

### 2. Registration, login and security

- Separate login and registration screens. Registration asks for the university email, first and last name, student number, college or department, phone, password and password confirmation.
- Validate every field: required fields, email format, student number format, password strength, matching passwords.
- Email and student number are unique. A duplicate gets a clear message.
- Users are stored in SQLite, and passwords are stored **hashed**, never as plain text.
- **Remember Me** saves the email in SharedPreferences, and never the password.
- After logout, **Back** must not reopen a logged-in screen.
- A student can't open administrator screens.

### 3. Dashboard and navigation

- A navigation drawer or bottom navigation.
- Summary cards for the student's active lost reports, found reports and pending claims, and shortcuts to **Report Lost**, **Report Found**, **Browse** and **My Activity**.
- Recent or recently updated reports. The dashboard refreshes after each change.

### 4. Lost and found reports

- Two actions: **Report a Lost Item** and **Report a Found Item**. Fields: title, category, description, date, approximate time (optional), campus location and contact preference.
- An optional photo picked from the device. A report without a photo is still accepted.
- For sensitive items (ID cards, wallets, keys), warn the user not to write private numbers or addresses in the public description.
- Each report has a unique ID, its owner, a creation time, a type and a status.
- Owners can edit or withdraw their own report while its status allows it, and nobody can change someone else's report.

### 5. Browse, search and details

- A RecyclerView of cards showing the type, title, category, date, location, status and a thumbnail.
- Fragments for the list and the details screen, or for another screen pair you can justify.
- Search by title and description; filter by lost or found, category, location and status; sort by newest or oldest.
- The details screen shows the permitted information and actions such as **Save** and **Submit Claim**. Never show a user's phone or email in the public list.

### 6. Smart matching

- When a student opens a lost report, show found reports that might match, labelled **Possible Match**, with a note that the user must check them.
- Score matches with at least two fields, for example category, keywords in the title or description, and location. Write the rules yourselves: no external AI service.
- Be ready to explain the rules and show how changing a field changes the matches.

### 7. Favorites and saved searches

- Add and remove favorites, stored locally per user, with no duplicates.
- Save a search (for example category + location + type) and reopen it to see the latest matching reports.

### 8. Claims and recovery

- A student can claim a **found** report made by someone else, with an explanation and a private detail that proves ownership and is never shown publicly.
- No claims on your own report, and only one active claim per student per report.
- Claim statuses: **Pending**, **Under Review**, **Approved**, **Rejected**, **Closed**. The administrator changes them, and the claimant sees them in **My Claims**.
- Approving a claim resolves or closes the report and stops new claims on it. The claimant sees a recovery confirmation.

### 9. Notifications and history

- An in-app Notifications screen, with read and unread states, stored in SQLite per user.
- An activity history of important actions: report created, status changed, claim submitted.
- Android notifications where the device allows them.

### 10. Profile and contact

- View and edit the profile (name, phone, department). A profile photo is optional.
- **Contact Us** with Intents: the dialer, a map at Birzeit University, and an email to a fixed address.
- A Campus Locations screen listing the locations used in forms and filters.

### 11. Administrator

- A separate dashboard and menu, with statistics: total reports, pending reports, open claims, resolved items, registered users.
- View, search and filter all reports; open a report before changing its status to approved, rejected or resolved.
- Review claims and record each decision, keeping the report's status consistent.
- Add, edit and deactivate categories and campus locations.
- Deactivate a user account without losing their reports and claims.
- Record administrator actions in an audit table.
- Ship the pre-created administrator account [above](#the-two-roles).

## Database

The project has two databases. The app keeps its own data in **SQLite** on the phone, which is what lets it work offline. Your Spring Boot server keeps its data in **MySQL** in Docker, and the app syncs with it over REST.

Design your own SQLite schema, as long as it covers at least these tables:

| Table | Minimum columns |
|:--|:--|
| User | id, email, first and last name, student number, department, phone, password hash, role, account status |
| Report | id, user, type, title, category, description, item date, location, image path (optional), status, created and updated times |
| Category | id, name, active |
| CampusLocation | id, name, area description, active |
| Claim | id, report, claimant, explanation, private detail, status, submitted time, decision note |
| Favorite | id, user, report, created time |
| SavedSearch | id, user, report type, category, location, keyword |
| Notification | id, user, message, created time, read |
| ActivityLog | id, user, action type, related record, date, details |
| SyncQueue (recommended) | id, record type, record id, operation, created time, sync status |

Use primary and foreign keys. Decide how you prevent duplicates, and how you deactivate or close records without breaking their history. Hand in an ER diagram, and be ready to explain the relationships and at least two of your SQL queries.

## REST and offline mode

- Your team builds its own REST endpoints in the starter's Spring Boot server (`server/api/`), backed by MySQL, as in [Exp 9](/experiments/exp9-spring-boot) and [Exp 10](/experiments/exp10-spring-data-jpa). Nobody provides a server for you.
- Get categories or locations from the server, and send report or claim data to it. Show at least one `GET` and one `POST`, `PUT` or `DELETE`.
- Network calls never run on the main thread (see [Exp 8](/experiments/exp8-rest-api)).
- With no network, new reports are saved locally and marked **Pending Sync**, and the user can see that.
- A **Sync Now** action sends pending records when the connection is back.
- Server errors, invalid answers, duplicate submissions and timeouts never crash the app. Your TA may switch the network off during the demo.

## Interface

- One visual theme, readable text, clear icons, and no overcrowded screens.
- Empty states, loading indicators, confirmation dialogs and error messages.
- At least two meaningful animations, for example the welcome screen and a favorite or claim confirmation.
- Scrolling and different screen sizes work without hiding important controls.
- Sample data is realistic but made up: no real students' information.

## Starter repository

Every team starts from the same template repository, which you get through **Classmoji**. It already holds the Android project, a Spring Boot project and MySQL in Docker, connected through a health check. Don't create these yourselves: [Starter Repository](./starter) shows how to get your team's copy, run it, and work in it.

## Show your work with Git

Your repository's history is how your progress over the four weeks is seen, so build the project in small commits from the first week, not in one push at the end.

- Each member commits and pushes from their **own** GitHub account. The history shows who wrote what.
- Commit small and often: one feature or fix per commit, with a message that says what changed.
- Never force-push or rewrite history you have already pushed.
- GitHub records when every push arrives, and you can't change that record.

### Suggested pace

| Week | Build |
|:--|:--|
| 1 | starter running; screen flow and ER diagram; welcome, registration, login and roles |
| 2 | reports with photos; SQLite; list, details, search and filters |
| 3 | claims; admin review; notifications; Spring Boot endpoints and REST requests; offline records and sync |
| 4 | favorites, saved searches, smart matching; statistics; UI polish; testing and report |

## Submission

There is no submit button: your last push before the deadline is your submission. By then your team repository must contain:

1. The complete project: the Android app and your Spring Boot server.
2. An APK that installs and runs.
3. A short report: overview, screenshots, screen-flow diagram, ER diagram, one REST request and response, test cases, and who did what.
4. A source declaration listing any external code, libraries or tutorials you used, and what you changed.

Both members attend the final discussion.

## Final discussion

Each student gets an unseen change to make to the team's app, for example:

- add a category and make it appear in both the form and the filter
- include the campus location in a search query
- add a validation rule to the claim form
- add a matching condition to the smart matching score
- show a message when a network request fails

You make the change, run the app, and explain the code.

| Criterion | Marks |
|:--|:--|
| Explains the selected code and its purpose | 3 |
| Understands the related database and data flow | 3 |
| Understands the related Android component or REST behavior | 2 |
| Completes the live change | 5 |
| Tests the change and explains the result | 2 |
| **Total** | **15** |

## Final mark

Your project mark is the team mark scaled by your own discussion score:

**Your mark = Team mark × (Discussion score ÷ 15)**

| Team mark | Discussion score | Your mark |
|:--|:--|:--|
| 90 | 15 / 15 | 90 |
| 90 | 12 / 15 | 72 |
| 90 | 6 / 15 | 36 |

The two members of a team can get different marks for the same app, so each of you must be able to explain and change any part of it.

## Academic integrity

- Write your own code. Copied projects, another team's work and AI-generated code, layouts, SQL or documentation are not allowed.
- You may read the Android documentation and the course material. Declare any snippet or tutorial you adapt, with its source.
- Both members must understand every major part of the app, even if you split the work.

## Testing scenarios

Your TA may test your app like this:

1. Register two students, and check that a duplicate email or student number is refused.
2. Log in as a student, and check that administrator screens can't be opened.
3. Create a lost and a found report with different categories and locations.
4. Search by a keyword with more than one filter.
5. Check that one student can't edit another student's report.
6. Submit a claim, and check that a second active claim on the same report is refused.
7. Log in as the administrator, review the claim and change its status.
8. Check that the report status and the claimant's notification change together.
9. Switch off the network, create a report, and check it's saved and marked **Pending Sync**.
10. Switch the network back on and sync.
11. Log out, and check that **Back** doesn't reopen a protected screen.

## Optional extensions

Teams that finish early may add one or more of these for bonus consideration, with the instructor's approval: a QR code per report, a campus map view, a simple local image-similarity experiment, CSV export of a user's reports, admin charts, an Arabic interface, dark mode, or automatic archiving of old unresolved reports.
