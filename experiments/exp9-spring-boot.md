---
title: "Spring Boot Part 1"
topics: "Spring Initializr, controllers, services and models, @GetMapping to @DeleteMapping, status codes with ResponseEntity, Postman"
short: "Spring Boot 1"
manual: "/ENCS515-Manual-2025.pdf#page=102"
slides: "/slides/exp9-spring-boot.pdf"
---
# Spring Boot Part 1

In Exp 8 you wrote the app side of a REST API: the app sent `GET` and `POST` requests, and someone else's server answered. In this lab you write the **server**.

You build it with **Spring Boot**, the most used Java framework for web servers. It runs on your laptop and keeps a list of students in memory. It answers every REST request from Exp 8 and more: list the students, get one, add one, change one and delete one, each with the right status code. You test it from a browser and from **Postman**, and at the end the Exp 8 app gets its students from your server instead of from this site.

## Objectives

- Create a Spring Boot project with Spring Initializr, and run it in IntelliJ IDEA.
- Split a server into a **model**, a **service** and a **controller**, and let Spring connect them with dependency injection.
- Map `GET`, `POST`, `PUT` and `DELETE` requests to Java methods with `@GetMapping`, `@PostMapping`, `@PutMapping` and `@DeleteMapping`.
- Read a path variable and a JSON body, and answer with the right status code using `ResponseEntity`.
- Test every request with Postman, and call the server from the Android emulator.

## Background

### What Spring Boot does for you

A web server has to do a lot before your code runs: listen on a port, read the HTTP request, find the method that should handle it, turn the JSON body into a Java object, and turn your answer back into JSON. **Spring** is a Java framework that does all of this, and **Spring MVC** is the part of it that handles web requests.

On its own, Spring needs a lot of configuration. **Spring Boot** sets it up for you with sensible defaults, and it comes with a web server, **Tomcat**, built in. So the whole server is one Java program: you run its `main` method, and it starts listening on port `8080`.

### Three layers

The server is split into three kinds of classes, each in its own package:

| Layer | Package | Its job | In this lab |
| --- | --- | --- | --- |
| **Model** | `models` | Describes the data: one class per kind of resource | `Student`, with `id`, `name` and `age` |
| **Service** | `services` | Keeps the data and the rules for changing it | `StudentService`, a list of students in memory |
| **Controller** | `controllers` | Maps each URL and HTTP method to a Java method, and picks the status code | `StudentController`, for `/students` |

A request goes **controller → service → model** and the answer comes back the same way. The controller stays thin: it reads the request, calls the service, and turns the result into a response. The service doesn't know about HTTP at all. In [Exp 10](./exp10-spring-data-jpa) you replace the list inside the service with a real database, and the controller doesn't change.

### Annotations tell Spring what a class is

Spring finds your classes by their **annotations**, the words starting with `@`. When the server starts, it scans your package and creates one object of each annotated class:

| Annotation | Put it on | Means |
| --- | --- | --- |
| `@SpringBootApplication` | The class with `main` | Start here, and scan this package and the packages under it |
| `@Service` | A service class | Create one of these and share it |
| `@RestController` | A controller class | Its methods handle requests, and what they return is sent as the response body |
| `@RequestMapping("/students")` | A controller class | Every URL in this class starts with `/students` |
| `@GetMapping`, `@PostMapping`, `@PutMapping`, `@DeleteMapping` | A method | This method handles that HTTP method, at the class's URL plus the one given here |
| `@PathVariable` | A parameter | Take this value from the URL, as in `/students/{id}` |
| `@RequestBody` | A parameter | Build this object from the JSON in the request body |

The objects Spring creates are called **beans**. There is only **one** `StudentService` bean, and every request uses it, so all requests see the same list of students.

### Dependency injection

The controller needs the service. It doesn't create one with `new StudentService()`: that would make a second, separate list. Instead it asks for one in its constructor:

```java
public StudentController(StudentService service) {
    this.service = service;
}
```

When Spring creates the controller, it sees that the constructor needs a `StudentService`, and passes in the bean it already made. This is called **dependency injection**: a class says what it needs, and the framework gives it. If there is no such bean, for example because `@Service` is missing, the server refuses to start and says so.

### JSON in and out

You never write JSON yourself on the server. Spring Boot includes **Jackson**, a library that converts between Java objects and JSON:

- **Out:** when a controller method returns a `Student` or a `List<Student>`, Jackson calls its **getters** and writes one JSON field per getter: `getName()` becomes `"name"`. It writes them in alphabetical order, so a student comes out as `{"age":21,"id":1,"name":"Ahmad"}`. The order of fields doesn't matter in JSON.
- **In:** for a `@RequestBody Student`, Jackson calls the **empty constructor**, then a **setter** for each field in the JSON: `"age": 21` calls `setAge(21)`. A field the JSON leaves out keeps its default: `null` for a `String`, `0` for an `int`.

So the model class needs a public empty constructor and a getter and setter for each field. That is the only reason they are there.

::: warning Don't add a constructor with parameters
If `Student` also had a constructor such as `Student(int id, String name, int age)`, Jackson would use that one instead. A `POST` has no `id`, so Jackson would have to pass `null` as an `int`, and every `POST` would fail with `400 Bad Request` and `Cannot map 'null' into type 'int'` in the Run panel.
:::

### Status codes with `ResponseEntity`

If a controller method returns a `Student`, the status code is always `200 OK`. To choose the code, return a **`ResponseEntity`**, which holds the code, the headers and the body:

| Request | Answer | Built with |
| --- | --- | --- |
| `GET /students/3` and student 3 exists | `200 OK` with the student | `ResponseEntity.of(optional)` |
| `GET /students/42` and there is no student 42 | `404 Not Found` | `ResponseEntity.of(optional)` again: an empty `Optional` gives `404` |
| `POST /students` with a valid student | `201 Created` with the new student, and a `Location` header with its address | `ResponseEntity.created(uri).body(saved)` |
| `POST` or `PUT` with an empty name or an age of 0 | `400 Bad Request` | `ResponseEntity.badRequest().build()` |
| `DELETE /students/3` | `204 No Content`: it worked, and there is nothing to send back | `ResponseEntity.noContent().build()` |

These are the same codes the Exp 8 app checks with `isSuccessful()`.

## Step 1: Install IntelliJ IDEA and a JDK

Android Studio can't run a Spring Boot server, so this lab uses **IntelliJ IDEA**, from the same company. Android Studio is built on it, so its menus will look familiar.

1. Download **IntelliJ IDEA** from [jetbrains.com/idea/download](https://www.jetbrains.com/idea/download/){target="_blank"} and install it with the default options. The free version is enough for this lab. With a university email you can also get the paid features free from [JetBrains for students](https://www.jetbrains.com/academy/student-pack/){target="_blank"}.
2. Download **Postman** from [postman.com/downloads](https://www.postman.com/downloads/){target="_blank"} and install it. You can skip creating an account: look for **Continue without an account** or **Skip** on the first screen.

You don't need to install Java now: in Step 3, IntelliJ downloads the JDK the project needs.

## Step 2: Create the project with Spring Initializr

Open [start.spring.io](https://start.spring.io){target="_blank"} in a browser and fill in the form:

| Field | Value |
| --- | --- |
| Project | **Maven** |
| Language | **Java** |
| Spring Boot | The newest version **without** `SNAPSHOT` or `M` in its name |
| Group | `edu.birzeit.encs5150` |
| Artifact | `exp9` |
| Name | `exp9` |
| Package name | `edu.birzeit.encs5150.exp9` (filled in for you) |
| Packaging | **Jar** |
| Java | **21** |

Then click **Add Dependencies** (top right), type `web`, and choose **Spring Web**. It shows up under *Dependencies* on the right.

Click **Generate**. A file `exp9.zip` downloads. Extract it somewhere easy to find, such as your lab folder. You get a folder `exp9` with a file `pom.xml` inside. On Windows, **Extract All** puts it inside a second folder of the same name, `exp9\exp9\pom.xml`: the inner `exp9` is the project.

::: tip What is Maven?
**Maven** is a build tool for Java, like Gradle is for Android. `pom.xml` lists the libraries the project needs, and Maven downloads them. *Spring Web* added one line to it, `spring-boot-starter-webmvc`, which brings in Spring MVC, Tomcat and Jackson. The project also comes with `mvnw`, a small script that downloads Maven itself, so you don't install it.
:::

## Step 3: Open and run it

1. In IntelliJ, choose **Open** on the Welcome screen (or **File → Open**) and choose the **`exp9` folder that has `pom.xml` directly inside it** (on Windows, usually the inner one). Not the folder above it, and not the zip.
2. If asked, click **Trust Project**.
3. Wait while IntelliJ downloads the libraries. The progress bar is at the bottom right. The first time takes a few minutes.
4. If a yellow bar says that no JDK is set up, open **File → Project Structure → Project → SDK → Download JDK**, choose version **21** and any vendor (for example *Eclipse Temurin*), and click **Download**.

In the **Project** panel on the left, open `src/main/java/edu.birzeit.encs5150.exp9/Exp9Application.java`. This is the whole program so far:

```java
@SpringBootApplication
public class Exp9Application {

    public static void main(String[] args) {
        SpringApplication.run(Exp9Application.class, args);
    }
}
```

Click the green play button next to `public class Exp9Application` and choose **Run 'Exp9Application'**. The **Run** panel at the bottom fills with log lines, ending with:

```text
Tomcat started on port 8080 (http) with context path '/'
Started Exp9Application in 1.4 seconds
```

The server is now running, and keeps running until you stop it. On Windows, the first run may open a **Windows Security** window asking whether Java may use the network. Either answer is fine for this lab: the browser, Postman and the emulator all connect from your own computer, which the firewall doesn't block. Only a real phone needs **Allow**. Open [http://localhost:8080](http://localhost:8080){target="_blank"} in a browser. You get a **Whitelabel Error Page** with status `404`. That is correct: the server answered, but there is nothing at that address yet.

::: warning After every change, run it again
The server only sees your code as it was when it started. After you change a file, click the **Rerun** button in the Run panel (or press <kbd>Ctrl</kbd>+<kbd>F5</kbd>, <kbd>⌘</kbd>+<kbd>R</kbd> on macOS). To stop it, click the red square.
:::

## Step 4: A first endpoint

1. Right-click the package `edu.birzeit.encs5150.exp9` → **New → Package**. IntelliJ fills in `edu.birzeit.encs5150.exp9.`: add `controllers` to the end and press <kbd>Enter</kbd>. Make two more the same way, `models` and `services`.
2. Right-click the `controllers` package → **New → Java Class**, name it `HelloController`, and replace its contents with:

<<< @/snippets/exp9/HelloController.java{java}

Rerun the server and open [http://localhost:8080/hello](http://localhost:8080/hello){target="_blank"}. The browser shows `Hello from Spring Boot`.

`@RestController` made Spring create this class, and `@GetMapping("/hello")` connected the method to `GET /hello`. The method returns a `String`, so that text is the whole response. Opening an address in a browser always sends a `GET`.

## Step 5: The `Student` model

In the `models` package, create a class `Student` and replace its contents with:

<<< @/snippets/exp9/Student.java{java}

It has the same three fields as a student in Exp 8: `id`, `name` and `age`, so the Exp 8 app can read it without changes. The fields are `private`, and Jackson reaches them through the getters and setters. It has only the empty constructor, for the reason in [JSON in and out](#json-in-and-out).

## Step 6: The service

In the `services` package, create a class `StudentService` and replace its contents with:

<<< @/snippets/exp9/StudentService.java{java}

1. **`@Service`** makes Spring create one `StudentService` when the server starts. Its constructor adds the same six students as [`/api/students.json`](/api/students.json){target="_blank"}, the file the Exp 8 app downloads. The small helper `student` makes each one with the empty constructor and the setters.
2. **`add`** gives each new student the next id, whatever id the client sent. Ids are never reused, even after a delete.
3. **`findById`** returns an **`Optional`**: a box that holds the student, or is empty when there is no student with that id. The controller turns an empty one into `404`.
4. **`update`** changes the name and age of the student with that id, but never the id.
5. **`delete`** returns whether a student was removed.
6. **`findAll`** returns a copy of the list, so the caller can't change the real one by accident.
7. Every method is **`synchronized`**. Tomcat handles each request on its own thread, so two requests can run at the same time, and an `ArrayList` breaks if two threads change it at once. `synchronized` makes them take turns.

The list lives in memory only. When you stop the server, every change is lost, and the next run starts again with the same six students. [Exp 10](./exp10-spring-data-jpa) fixes this with a database.

## Step 7: The controller

In the `controllers` package, create a class `StudentController` and replace its contents with:

<<< @/snippets/exp9/StudentController.java{java}

1. **`@RequestMapping("/students")`** on the class puts every method under `/students`. `@GetMapping` with no address is `GET /students`, and `@GetMapping("/{id}")` is `GET /students/3`.
2. **The constructor** asks for the `StudentService`, as in [Dependency injection](#dependency-injection).
3. **`getAll`** returns a `List<Student>`, and Jackson writes it as a JSON array, status `200`.
4. **`getOne`** reads `{id}` from the URL with **`@PathVariable`**. `ResponseEntity.of` answers `200` with the student, or `404` if the `Optional` is empty.
5. **`add`** builds a `Student` from the JSON body with **`@RequestBody`**. It refuses an empty name or a missing age with `400`. Otherwise it saves the student and answers `201 Created`, with the saved student (now with its id) in the body, and its address in the `Location` header.
6. **`update`** takes both: the id from the URL, and the new name and age from the body.
7. **`delete`** answers `204 No Content` if it removed a student, and `404` if there was none.

You can delete `HelloController` now, or keep it: the two controllers don't affect each other.

## Run and check

Rerun the server. Open [http://localhost:8080/students](http://localhost:8080/students){target="_blank"} in a browser: you see the six students as a JSON array. Then [http://localhost:8080/students/3](http://localhost:8080/students/3){target="_blank"} shows only Sara.

A browser can only send `GET`. For the other methods, use **Postman**:

1. Open Postman and click **+** to open a new request tab.
2. Choose the method in the drop-down on the left (`GET` at first) and type the URL next to it.
3. For a `POST` or `PUT`, open the **Body** tab, choose **raw**, then choose **JSON** in the drop-down at the end of that row (it says *Text* at first), and type the JSON.
4. Click **Send**. The status code is at the top right of the answer, and the body is below it. The **Headers** tab of the answer shows headers such as `Location`.

Send these in order:

| Method | URL | Body | Answer |
| --- | --- | --- | --- |
| `GET` | `http://localhost:8080/students` | | `200 OK`, the six students |
| `POST` | `http://localhost:8080/students` | `{"name": "Lina", "age": 20}` | `201 Created`, Lina with `"id": 7`, and `Location: /students/7` in the headers |
| `GET` | `http://localhost:8080/students/7` | | `200 OK`, Lina |
| `PUT` | `http://localhost:8080/students/7` | `{"name": "Lina", "age": 21}` | `200 OK`, Lina now 21 |
| `DELETE` | `http://localhost:8080/students/7` | | `204 No Content`, and no body |
| `DELETE` | `http://localhost:8080/students/7` | | `404 Not Found`: she is already gone |
| `GET` | `http://localhost:8080/students` | | `200 OK`, the six students again |

Now send requests that are wrong on purpose:

| Do this | Answer | Why |
| --- | --- | --- |
| `GET http://localhost:8080/students/42` | `404 Not Found` | There is no student 42, so the `Optional` is empty |
| `POST` with `{"name": "", "age": 20}` | `400 Bad Request` | `isValid` refuses an empty name |
| `POST` with `{"name": "Lina"}` | `400 Bad Request` | `age` is missing, so it stays `0`, and `isValid` refuses it |
| `POST` with the body type left at **Text** instead of **JSON** | `415 Unsupported Media Type` | Postman sends `Content-Type: text/plain`, and the server only reads JSON |
| `GET http://localhost:8080/students/abc` | `400 Bad Request` | `abc` can't become the `int id` |
| `GET http://localhost:8080/student` | `404 Not Found` | No method is mapped to `/student` |
| `PATCH http://localhost:8080/students/1` | `405 Method Not Allowed` | `/students/{id}` exists, but has no `PATCH` method |
| Stop the server, start it again, then `GET /students` | The six students | Every change was in memory only |

Then break the code, one change at a time, and undo each one afterwards:

| Do this | What happens | Why |
| --- | --- | --- |
| Remove `@Service` from `StudentService` and rerun | The server doesn't start: `Parameter 0 of constructor in StudentController required a bean of type 'StudentService' that could not be found` | Spring never created a `StudentService`, so it has nothing to give the controller |
| In `Student`, right-click `getAge` → **Refactor → Rename** (<kbd>Shift</kbd>+<kbd>F6</kbd>), call it `getYears`, rerun, and `GET /students` | `{"id":1,"name":"Ahmad","years":21}`, and a `POST` with `"age"` still works | Jackson writes one field per getter, named after the getter. It reads with the setters, and `setAge` didn't change |
| Start the server a second time while it is already running | `Port 8080 was already in use` | Only one program can listen on a port. Stop the first one |

## Use it from the Exp 8 app

The Exp 8 app sends the same requests your server answers: `GET` for a list of students with `id`, `name` and `age`, and `POST` with a name and an age. So it only needs new addresses.

Inside the emulator, `localhost` is the emulator itself. The emulator reaches your laptop at the special address **`10.0.2.2`** instead.

1. Keep the server running in IntelliJ.
2. Open the `Exp8Rest` project in Android Studio. In `MainActivity`, change the two URLs:

   ```java
   private static final String STUDENTS_URL = "http://10.0.2.2:8080/students";
   private static final String ADD_STUDENT_URL = "http://10.0.2.2:8080/students";
   ```

3. Your server uses plain `http://`, which Android blocks by default. Add `res/xml/network_security_config.xml` and the `networkSecurityConfig` line in the manifest, as in [Exp 8 → HTTPS, and a narrow exception for your own server](./exp8-rest-api#_6-https-and-a-narrow-exception-for-your-own-server).
4. Since Android 17, an app also needs the user's permission to reach your own network, which includes `10.0.2.2`. Without it the connection is silently dropped, and after 10 seconds the app says "The server took too long to answer". Add this line below the `INTERNET` permission in the manifest:

   ```xml
   <uses-permission android:name="android.permission.ACCESS_LOCAL_NETWORK" />
   ```

5. Run the app once. Then, on the emulator, open **Settings → Apps → Exp8Rest → Permissions → Nearby devices** and choose **Allow**. You only do this once per install. On an emulator with Android 16 or older, skip steps 4 and 5.
6. Go back to the app.

- **Get Data** lists the six students, now from your laptop.
- **Add Student** shows `The server answered 201 with:` and the new student, with `"id": 7`. Press it again and the next one gets `8`. Unlike JSONPlaceholder, your server really saves them: press **Get Data** and they are in the list, and `GET /students` in Postman shows them too.
- **Add Student** with age `0` shows "The server answered 400".
- Stop the server in IntelliJ and press **Get Data**: the app shows a network error, because nothing is listening on port `8080`.

## Differences from the manual

The manual's code is written for an older Spring Boot, and leaves out half of the REST methods. Here is what changed and why.

### 1. Students, so the Exp 8 app can use the server

The manual's server keeps **users**, with a name, a user name and an email. This guide keeps **students**, with an id, a name and an age: the same resource the Exp 8 app already reads and sends. So you can test your server with a real app, not only with Postman.

### 2. All four methods, written out

The manual writes `GET` and `POST`, and leaves `PUT` and `DELETE` as empty methods with a comment, so they don't compile. This guide writes all of them, plus `GET /students/{id}` to read a single student.

### 3. The right status codes

::: code-group

```java [Manual]
@RequestMapping(method=RequestMethod.POST, value="/users")
public boolean addUser(@RequestBody User user) {
    return service.addUserToUserList(user);
}
```

```java [This guide]
@PostMapping
public ResponseEntity<Student> add(@RequestBody Student student) {
    if (!isValid(student)) {
        return ResponseEntity.badRequest().build();
    }
    Student saved = service.add(student);
    return ResponseEntity.created(URI.create("/students/" + saved.getId())).body(saved);
}
```

:::

The manual's methods return `true` or `false` in the body, with status `200` either way. So a client has to read the body to find out whether it worked, and a failed delete still says `200 OK`. This guide answers with the code that means what happened, as in [Status codes with `ResponseEntity`](#status-codes-with-responseentity), and a `POST` returns the created student, so the client learns its id.

### 4. `@GetMapping` and friends

The manual's first mapping is `@RequestMapping("/users")` with no method. That accepts **every** HTTP method: as the manual itself notes, a `POST` gets the same list as a `GET`, and so would a `DELETE`. For the others it writes `@RequestMapping(method = RequestMethod.POST, value = "/users")`. `@GetMapping`, `@PostMapping`, `@PutMapping` and `@DeleteMapping` mean exactly that, and are shorter. `@RequestMapping` is still used on the class, for the part of the URL all its methods share.

### 5. Constructor injection instead of `@Autowired`

::: code-group

```java [Manual]
@Autowired
UserService service;
```

```java [This guide]
private final StudentService service;

public StudentController(StudentService service) {
    this.service = service;
}
```

:::

Both work. Spring recommends the constructor: the field can be `final`, so it can't be changed later, and you can see from the constructor what the class needs. With one constructor, Spring uses it without any annotation.

### 6. The server chooses the id

The manual has no id, and identifies users by their user name in `PUT` and `DELETE`. Two users can have the same user name, and nothing stops it. This guide gives every student a number that the server chooses, so each address `/students/{id}` means exactly one student.

### 7. Safe with many requests at once

The manual says that services are shared between requests and that this "requires using thread safe operations", but its `ArrayList` isn't. This guide's service methods are `synchronized`, as in [Step 6](#step-6-the-service).

### 8. Smaller changes

| Manual | This guide | Why |
| --- | --- | --- |
| Spring Boot 3.3.5, Java 17 | The newest Spring Boot, Java 21 | Current versions. Spring Boot 4 calls the *Spring Web* starter `spring-boot-starter-webmvc`. |
| `import java.awt.List;` in the controller | `java.util.List` | `java.awt.List` is a list *widget* from Java's old desktop UI library. It is unused in the manual's code, but it hides `java.util.List`. |
| Returns `ArrayList<User>` | Returns `List<Student>` | A caller only needs to know it is a list. |
| The `"/users"` method returns `"hello"`, then the manual opens `localhost:8080/hello` | A separate `HelloController` at `/hello` | The manual's address gives a `404`. |
| Changes the port to `8081`, then opens `localhost:8080` | Keeps `8080` | See [Common problems](#common-problems) for changing the port. |
| `com.example.demo` | `edu.birzeit.encs5150.exp9` | The same naming as the Android labs. |
| `super();` and `// TODO Auto-generated constructor stub` | Removed | Left over from an IDE template. They do nothing. |
| The Postman Chrome extension | The Postman app | The extension was discontinued. |

## Common problems

| Symptom | Cause and fix |
| --- | --- |
| No green play button next to `main`, or the code is full of red | IntelliJ opened the wrong folder, or has no JDK. Open the folder with `pom.xml` directly inside, and set a JDK as in Step 3. If it still fails, open the **Maven** panel on the right and click **Reload All Maven Projects**. |
| `Port 8080 was already in use` | The server is already running, maybe in another IntelliJ window. Stop it with the red square. To see what is using it on Windows, run `netstat -ano | findstr :8080` in a terminal: the last number is the program's PID, which you can find in Task Manager's **Details** tab. If something else uses the port, add `server.port=8081` to `src/main/resources/application.properties` and use `8081` in every URL. |
| The server doesn't start, with `Unable to establish loopback connection` | Antivirus software or a locked-down temporary folder is blocking Java. Pause the antivirus or add an exception for the project folder, or use another computer. |
| `required a bean of type '…StudentService' that could not be found` | `@Service` is missing, or `StudentService` is not in a package under `edu.birzeit.encs5150.exp9`. Spring only scans that package and the ones below it. |
| `404` for `/students` while `/hello` works | `StudentController` is outside the scanned packages, or the server wasn't rerun after you added it. |
| A change you made has no effect | The server is still running your old code. Click **Rerun**. |
| `415 Unsupported Media Type` | The body is sent as text. In Postman, set **Body → raw → JSON**, so it sends `Content-Type: application/json`. |
| Every `POST` and `PUT` answers `400`, and the Run panel says `Cannot map 'null' into type 'int'` | `Student` has a constructor with parameters, so Jackson uses it instead of the setters. Remove it, and keep only the empty constructor. |
| `400 Bad Request` on a `POST` that looks right | The JSON is invalid (a missing quote or comma), a field name is wrong, or the age is missing. Field names are case-sensitive: `"Name"` is not `"name"`. |
| The app says "The server took too long to answer", but Postman works | The app doesn't have the local network permission, so Android 17 drops its connections to `10.0.2.2`. Add `ACCESS_LOCAL_NETWORK` to the manifest and allow **Nearby devices** in the app's settings, as in [Use it from the Exp 8 app](#use-it-from-the-exp-8-app). |
| The app says "No internet connection" or the request times out | The app uses `localhost` instead of `10.0.2.2`, the port is wrong, or the server isn't running. On a real phone `10.0.2.2` doesn't work: use your laptop's IP address on the same Wi-Fi, add it to `network_security_config.xml`, and allow Java through the firewall. |
| `Cleartext HTTP traffic to 10.0.2.2 not permitted` | `network_security_config.xml` is missing, or the manifest doesn't point to it. |

## Things to try

- Add `GET /students/search?name=Sa` that returns every student whose name contains the text. Read it with `@RequestParam String name`.
- Return a `409 Conflict` when a `POST` has the same name and age as a student that already exists.
- Add a **Delete** button to the Exp 8 app that sends `DELETE http://10.0.2.2:8080/students/{id}`, and check that the student is gone from `GET /students`.
- Add a second resource, `Course`, with its own model, service and controller at `/courses`.
- In Postman, open **Headers** in the answer to a `POST` and find `Location`. Then send a `GET` to that address.
