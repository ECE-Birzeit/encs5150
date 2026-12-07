---
title: "Spring Boot Part 2"
topics: "ORM, JPA and Hibernate, a MySQL database, @Entity classes, JpaRepository and query methods, data that survives a restart"
short: "Spring Boot 2"
manual: "/ENCS515-Manual-2025.pdf#page=118"
slides: "/slides/exp10-spring-data-jpa.pdf"
---
# Spring Boot Part 2

The Exp 9 server forgets everything when it stops: its students live in a list in memory. In this lab the students move into a **MySQL** database, so they are still there after a restart, and any other program that reads the database sees them too.

You don't write any SQL for it. **Spring Data JPA** maps the `Student` class to a table, and writes the queries for you from an interface with no code in it. The controller and its REST API stay exactly as in Exp 9, so Postman and the Exp 8 app work without changes.

## Objectives

- Explain what ORM, JPA, Hibernate and Spring Data JPA each do.
- Create a MySQL database, and connect a Spring Boot project to it in `application.properties`.
- Map a Java class to a table with `@Entity`, `@Id`, `@GeneratedValue` and `@Column`.
- Read and write rows through a `JpaRepository`, including a query method made from its name.
- Check that the data survives a restart, and look at it in MySQL Workbench.

## Background

### From objects to rows

A Java program keeps data in **objects**. A relational database keeps it in **tables** of rows and columns, and only understands SQL. Something has to translate between the two:

| Java | Database |
| --- | --- |
| The class `Student` | The table `students` |
| A field, such as `name` | A column, `name` |
| One `Student` object | One row |
| The field `id` | The primary key |

**ORM** (*object-relational mapping*) is that translation, done by a library instead of by hand. The names you will meet are layers on top of each other:

| Name | What it is |
| --- | --- |
| **JPA** (*Jakarta Persistence API*) | The standard: annotations such as `@Entity` and `@Id` that say how a class maps to a table. Only rules, no code. |
| **Hibernate** | The library that does the work: it reads the annotations, writes the SQL, and sends it to the database. |
| **JDBC driver** | Speaks the network protocol of one database. Here: `mysql-connector-j`. |
| **Spring Data JPA** | On top of all of it: you declare a **repository** interface, and Spring writes the class behind it. |

Because the SQL is written by Hibernate, moving to another database (PostgreSQL, SQL Server) changes the driver and `application.properties`, not your Java code.

### Entities

A class that maps to a table is an **entity**. Its annotations come from the package `jakarta.persistence`:

| Annotation | Put it on | Means |
| --- | --- | --- |
| `@Entity` | The class | This class is stored in a table |
| `@Table(name = "students")` | The class | The table's name. Without it, the table is named after the class. |
| `@Id` | A field | The primary key: unique, never `null` |
| `@GeneratedValue(strategy = GenerationType.IDENTITY)` | The `@Id` field | MySQL chooses the key, with `AUTO_INCREMENT` |
| `@Column(nullable = false, length = 50)` | A field | Rules for the column. Fields without it still become columns, with defaults. |
| `@Transient` | A field | Not stored at all |

Like Jackson in Exp 9, Hibernate needs a public **empty constructor** and getters and setters. The id is an **`Integer`**, not an `int`: a new student that is not saved yet has no id, and an `Integer` can say so with `null`.

### Repositories

A **repository** is the layer that talks to the database. With Spring Data JPA it is only an interface:

```java
public interface StudentRepository extends JpaRepository<Student, Integer> {
}
```

The two types are the entity and the type of its id. When the server starts, Spring sees the interface, creates a class that implements it, and makes it a bean, so the service can ask for it in its constructor as in Exp 9. That class already has these methods:

| Method | SQL it sends | Returns |
| --- | --- | --- |
| `findAll()` | `SELECT * FROM students` | `List<Student>` |
| `findById(3)` | `SELECT ... WHERE id = 3` | `Optional<Student>` |
| `save(student)` | `INSERT` if its id is `null`, `UPDATE` if not | The saved student, with its id |
| `existsById(3)` | `SELECT COUNT ...` | `boolean` |
| `deleteById(3)` | `DELETE ... WHERE id = 3` | |
| `count()` | `SELECT COUNT(*)` | `long` |

You can add your own queries by **naming** a method in the interface. Spring reads the name and builds the query:

| Method name | Query |
| --- | --- |
| `findByAge(int age)` | `WHERE age = ?` |
| `findByAgeGreaterThan(int age)` | `WHERE age > ?` |
| `findByNameContainingIgnoreCase(String text)` | `WHERE UPPER(name) LIKE UPPER('%text%')` |
| `findByNameAndAge(String name, int age)` | `WHERE name = ? AND age = ?` |

A typo in the name, such as `findByNmae`, stops the server from starting, and the error says which property it could not find.

### The layers, now with a database

| Layer | Class | Changed since Exp 9? |
| --- | --- | --- |
| Model | `Student` | Gets the JPA annotations |
| **Repository** | `StudentRepository` | New: the only class that touches the database |
| Service | `StudentService` | Its list becomes calls to the repository |
| Controller | `StudentController` | The same, plus a search endpoint |

## Step 1: Install MySQL

The lab PCs already have MySQL. On your own laptop:

1. Download **MySQL Community Server**, the newest **LTS** version, from [dev.mysql.com/downloads/mysql](https://dev.mysql.com/downloads/mysql/){target="_blank"}. On Windows choose the **MSI Installer**. Click **No thanks, just start my download**: no Oracle account is needed.
2. Install it with the defaults. When it asks for a **root password**, choose one and write it down: you need it in Step 3. Keep **Start the MySQL Server at System Startup** ticked, and the port at `3306`.
3. Download and install **MySQL Workbench** from [dev.mysql.com/downloads/workbench](https://dev.mysql.com/downloads/workbench/){target="_blank"}, also with the defaults.

## Step 2: Create the database

1. Open MySQL Workbench and click the **Local instance** tile under *MySQL Connections*. Type the root password.
2. In the query tab, type and run (the lightning-bolt button, or <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>Enter</kbd>):

   ```sql
   CREATE DATABASE encs5150;
   ```

3. Click the refresh arrows next to **Schemas** on the left. `encs5150` appears, still empty. You don't create the table: Hibernate creates it the first time the server runs.

## Step 3: Create the project

Open [start.spring.io](https://start.spring.io){target="_blank"} and fill in the form as in [Exp 9](./exp9-spring-boot#step-2-create-the-project-with-spring-initializr), with the artifact and name `exp10`. Under **Add Dependencies**, add all three of these:

| Dependency | Brings in |
| --- | --- |
| **Spring Web** | Spring MVC, Tomcat and Jackson, as in Exp 9 |
| **Spring Data JPA** | JPA, Hibernate and Spring Data |
| **MySQL Driver** | `mysql-connector-j`, the JDBC driver |

Click **Generate**, extract the zip, and open the `exp10` folder in IntelliJ as in [Exp 9 → Step 3](./exp9-spring-boot#step-3-open-and-run-it). Don't run it yet: without the settings from the next step it stops with `Failed to configure a DataSource`.

Open `src/main/resources/application.properties` and replace its contents with the following. Put your own root password in the `password` line.

<<< @/snippets/exp10/application.properties{properties}

| Property | Means |
| --- | --- |
| `spring.datasource.url` | A JDBC address: MySQL, on this computer, port 3306, database `encs5150` |
| `spring.datasource.username`, `password` | The MySQL user to log in as |
| `spring.jpa.hibernate.ddl-auto=update` | At startup, create any missing table or column from the entities. It never deletes data. |
| `spring.jpa.show-sql=true` | Print each SQL statement, so you can see what Hibernate does |
| `spring.jpa.open-in-view=false` | Release the database connection as soon as the controller returns. Spring warns at startup if this is not set. |

::: warning Your password is in this file
`application.properties` is part of the project. If you put the project on GitHub, the password goes with it. For this lab it is only your local MySQL, but don't reuse a password you use anywhere else.
:::

## Step 4: The entity

Make the packages `controllers`, `models`, `repositories` and `services` under `edu.birzeit.encs5150.exp10`, as in Exp 9. In `models`, create `Student`:

<<< @/snippets/exp10/Student.java{java}

The same three fields as in Exp 9, with the annotations from [Entities](#entities). `name` may not be `null`, and holds at most 50 characters.

## Step 5: The repository

In `repositories`, create an **interface** (**New → Java Class**, then choose **Interface** in the list) named `StudentRepository`:

<<< @/snippets/exp10/StudentRepository.java{java}

That is the whole data layer: the [built-in methods](#repositories), plus one query method that finds students whose name contains some text, in any case.

## Step 6: The service

In `services`, create `StudentService`:

<<< @/snippets/exp10/StudentService.java{java}

It has the same methods as in Exp 9, and the controller calls them the same way. Inside, each one is now a repository call:

1. **The constructor** asks for the `StudentRepository`. Spring passes in the class it created for the interface.
2. **`add`** sets the id to `null` first, so `save` always inserts a new row and MySQL picks the id. Without that line, a client could send `"id": 3` and overwrite Sara.
3. **`update`** finds the student, changes the name and age, and saves it. The student has an id, so `save` sends an `UPDATE`.
4. **`delete`** checks that the student exists first, so the controller can answer `404`.
5. **No `synchronized`.** Two requests at once are now two separate database connections, and MySQL keeps them apart.

In the same package, create `StudentSeeder`. It puts the six students from Exp 9 into the table the first time the server runs:

<<< @/snippets/exp10/StudentSeeder.java{java}

A **`CommandLineRunner`** bean runs once, right after the server has started. Because the seeder checks `count()` first, it only adds the six students to an empty table. On later runs it does nothing, and every change you made is kept.

## Step 7: The controller

In `controllers`, create `StudentController`:

<<< @/snippets/exp10/StudentController.java{java}

It is the Exp 9 controller with the new package names, and one new method:

- **`search`** maps `GET /students/search?name=sa`. **`@RequestParam`** takes `name` from the query string, after the `?`. It is declared before `/{id}` in the file, but the order doesn't matter: Spring prefers the address without a variable.
- **`isValid`** also refuses names longer than 50 characters. The column can't hold them, and MySQL would refuse the `INSERT` with a `500` error.

## Run and check

Run `Exp10Application`. Among the log lines in the Run panel, Hibernate prints the table it created:

```text
Hibernate: create table students (id integer not null auto_increment, age integer not null, name varchar(50) not null, primary key (id)) engine=InnoDB
Started Exp10Application in 1.8 seconds
```

Then six `insert into students` lines from the seeder. In Workbench, right-click `encs5150` → **Refresh All**, open **Tables → students**, and click the small table icon next to it: the six rows are there.

Send the same requests as in Exp 9 from Postman:

| Method | URL | Body | Answer |
| --- | --- | --- | --- |
| `GET` | `http://localhost:8080/students` | | `200 OK`, the six students |
| `POST` | `http://localhost:8080/students` | `{"name": "Lina", "age": 20}` | `201 Created`, Lina with `"id": 7` |
| `PUT` | `http://localhost:8080/students/7` | `{"name": "Lina", "age": 21}` | `200 OK`, Lina now 21 |
| `GET` | `http://localhost:8080/students/search?name=SA` | | `200 OK`, Sara: the search ignores case |
| `POST` | `http://localhost:8080/students` | `{"id": 3, "name": "Hani", "age": 24}` | `201 Created` with `"id": 8`. Sara is untouched. |

Now the part Exp 9 could not do:

| Do this | What happens | Why |
| --- | --- | --- |
| Stop the server, run it again, and `GET /students` | Lina and Hani are still there | The rows are in MySQL, not in the server's memory |
| Look at the Run panel after the restart | `create table` and the inserts are gone; only a `select count(*)` | The table exists, and the seeder found it full |
| `DELETE /students/7`, then `POST` another student | The new student gets `id` 9, not 7 | MySQL's `AUTO_INCREMENT` never reuses an id |
| In Workbench, run `UPDATE students SET age = 30 WHERE id = 1;` then `GET /students/1` | Ahmad is 30 | The server reads the table on every request: it sees changes from any program |
| In Workbench, run `INSERT INTO students (name) VALUES (NULL);` | `Error Code: 1048. Column 'name' cannot be null` | `@Column(nullable = false)` became a rule in the table itself |
| Watch the Run panel while you send any request | One `Hibernate: select ...` line per request | `show-sql` prints what each repository call sends |

Then break the code, one change at a time, and undo each one afterwards:

| Do this | What happens | Why |
| --- | --- | --- |
| Put a wrong password in `application.properties` and rerun | The server stops: `Access denied for user 'root'@'localhost'` | MySQL refused the login |
| Rename the method to `findByNmaeContainingIgnoreCase` (in the repository and the service) and rerun | The server doesn't start: `No property 'nmae' found for type 'Student'` | Spring checks every query method's name at startup |
| Remove `@Entity` from `Student` and rerun | The server doesn't start: `Not a managed type: class ...Student` | Without it, JPA doesn't know `Student` is stored in a table |
| Add a field `private String email;` with a getter and setter, and rerun | Hibernate prints `alter table students add column email varchar(255)`; every student now has `"email": null` | `ddl-auto=update` adds the missing column, and keeps the rows |

## Use it from the Exp 8 app

The REST API is the same as in Exp 9, so nothing changes in the app. Run the server and follow [Exp 9 → Use it from the Exp 8 app](./exp9-spring-boot#use-it-from-the-exp-8-app). **Add Student** now really saves: stop the server, run it again, and **Get Data** still lists the students you added from the phone.

## Differences from the manual

The manual's code is written for an older Spring Boot and Hibernate, and some of it no longer compiles. Here is what changed and why.

### 1. `jakarta.persistence`, not `javax.persistence`

The manual imports `javax.persistence.Entity` and the rest. Since Spring Boot 3, JPA is **Jakarta** Persistence, and its package is `jakarta.persistence`. With the manual's imports, nothing compiles.

### 2. The same students and the full REST API

The manual's entity is a `User` with an id and a user name, and its controller has only `GET /users` and `POST /users`, returning the text `"success"`. This guide keeps the **students** and the complete controller from Exp 9, with its status codes, so Exp 9 and Exp 10 differ only in where the data lives. `PUT`, `DELETE` and a search are in, and the Exp 8 app still works.

### 3. `application.properties`

::: code-group

```properties [Manual]
server.port=8081
spring.datasource.url=jdbc:mysql://localhost:3306/MyDB?useSSL=false
spring.datasource.username=databaseName
spring.datasource.password=databasePass spring.jpa.hibernate.ddl-auto=update
spring.jpa.hibernate.naming-strategy=org.hibernate.cfg.ImprovedNamingStrategy
spring.jpa.properties.hibernate.dialect=org.hibernate.dialect.MySQL5Dialect
```

```properties [This guide]
spring.datasource.url=jdbc:mysql://localhost:3306/encs5150
spring.datasource.username=root
spring.datasource.password=your-mysql-password
spring.jpa.hibernate.ddl-auto=update
spring.jpa.show-sql=true
spring.jpa.open-in-view=false
```

:::

| Manual | This guide | Why |
| --- | --- | --- |
| `ddl-auto=update` on the password's line | On its own line | On one line, the password becomes `databasePass spring.jpa...`, and the tables are never created |
| `naming-strategy=...ImprovedNamingStrategy` | Removed | The class was removed in Hibernate 5. The property is ignored, and the default already gives `snake_case` names. |
| `dialect=...MySQL5Dialect` | Removed | Hibernate 6 finds the dialect from the database by itself, and `MySQL5Dialect` no longer exists |
| `useSSL=false` | Removed | The driver handles a local server without it |
| `server.port=8081` | Port `8080` | The same port as Exp 9, so the Exp 8 app needs no change |
| A database `MyDB`, user `databaseName` | Database `encs5150`, user `root` | Names that say what they are |

The manual also says that `ddl-auto` "recreate[s] the database on each run". That is `create`. `update` keeps the data, which is why the manual uses it.

### 4. The id

::: code-group

```java [Manual]
@Id
@GeneratedValue(strategy = GenerationType.AUTO)
@Column(name="user_id")
private Integer id=null;
```

```java [This guide]
@Id
@GeneratedValue(strategy = GenerationType.IDENTITY)
private Integer id;
```

:::

With `AUTO`, Hibernate 6 on MySQL makes a second table, `users_seq`, to hand out ids. `IDENTITY` uses MySQL's own `AUTO_INCREMENT` column, which is simpler and what you see in Workbench. `= null` is the default for an `Integer` field, so it is left out.

### 5. The service decides the id, and reports what happened

The manual's `addUser` calls `save` with whatever the client sent, so a `POST` with an existing id **updates** that row instead of adding one. This guide's `add` sets the id to `null` first. Its methods also return the student or an `Optional`, not the text `"success"`, so the controller can answer `201`, `404` or `400`.

### 6. Constructor injection, and a seeder

As in Exp 9, the repository and the service are passed in through the constructor instead of `@Autowired` fields. The manual starts with an empty table; this guide adds `StudentSeeder`, so `GET /students` gives the same six students as in Exp 8 and Exp 9 from the first run.

### 7. Relationships are background, not a step

The manual ends with one-to-one, one-to-many, join-table and many-to-many mappings, as "extra things you may do". Some of its code doesn't work as written: the `cars` list has the type `List<Account>`, and the many-to-many `mappedBy = "user"` names a field that doesn't exist (it should be `"courses"`). They are summarised in [Things to try](#things-to-try), where you can add one to this project.

## Common problems

| Symptom | Cause and fix |
| --- | --- |
| `Failed to configure a DataSource: 'url' attribute is not specified` | `application.properties` has no `spring.datasource.url`, or the file was saved somewhere else. It belongs in `src/main/resources`. |
| `Access denied for user 'root'@'localhost'` | Wrong user name or password in `application.properties`. Try logging in with them in Workbench. |
| `Unknown database 'encs5150'` | The database doesn't exist yet. Run `CREATE DATABASE encs5150;` in Workbench ([Step 2](#step-2-create-the-database)). |
| `Communications link failure` | MySQL isn't running, or is on another port. On Windows, open **Services**, find **MySQL**, and click **Start**. |
| `Not a managed type: class ...Student` | `@Entity` is missing, or `Student` is outside `edu.birzeit.encs5150.exp10` and the packages below it. |
| `No property '...' found for type 'Student'` | A query method's name has a typo, or names a field that doesn't exist. The part after `findBy` must match a field name. |
| `Cannot resolve symbol 'persistence'` on the `jakarta` imports | **Spring Data JPA** was not added in Initializr. Add `spring-boot-starter-data-jpa` to `pom.xml`, then **Reload All Maven Projects**. |
| Every `POST` answers `400` with `Cannot map 'null' into type 'int'` | `Student` has a constructor with parameters. Keep only the empty one, as in Exp 9. |
| `500 Internal Server Error` on a `POST` | The database refused the row: look for `SQL Error` in the Run panel. Usually a name longer than the column. |
| The six students appear twice | The `if (repository.count() > 0)` check is missing from the seeder. Delete the extra rows in Workbench, or run `TRUNCATE TABLE students;` to start again from id 1. |
| The table in Workbench is empty, but `GET /students` shows students | Workbench shows a snapshot. Click the refresh button above the results grid. |
| `Port 8080 was already in use` | The Exp 9 server is still running. Stop it: both use port 8080. |

## Things to try

- Add `GET /students/older-than/{age}` with a query method `findByAgeGreaterThan`, and `GET /students?sorted=true` with `repository.findAll(Sort.by("name"))`.
- Return `409 Conflict` when a `POST` has a name that is already in the table: add `boolean existsByNameIgnoreCase(String name)` to the repository.
- Add a second entity, `Course`, with an id and a title, and its own repository, service and controller at `/courses`.
- Link them: many students in one course. Add `@ManyToOne private Course course;` to `Student`, and see the `course_id` foreign-key column Hibernate adds to `students`. Then give `Course` a `@OneToMany(mappedBy = "course") List<Student> students` and ask `GET /courses`. Jackson goes round in a circle, course to student to course, until the request fails: add `@JsonIgnore` to one side to stop it.
- Set `ddl-auto=create` for one run and watch what happens to your data. Then set it back to `update`.
- Use **PostgreSQL** instead of MySQL: change the driver in `pom.xml` and the three `spring.datasource` lines. Not one Java file changes.
