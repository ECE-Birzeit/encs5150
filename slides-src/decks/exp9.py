TITLE = "Spring Boot Part 1"
LAYERS = '''<div style="display:grid; grid-template-columns:1fr 100px 1fr 100px 1fr; gap:12px; align-items:center">
<div class="node node-blue" style="font-size:26px">Controller<br><span style="font-size:20px">StudentController</span></div>
<p class="small" style="text-align:center">calls</p>
<div class="node node-green" style="font-size:26px">Service<br><span style="font-size:20px">StudentService</span></div>
<p class="small" style="text-align:center">keeps</p>
<div class="node node-green" style="font-size:26px">Model<br><span style="font-size:20px">Student</span></div>
<p class="small">URL + method in, status code + JSON out</p><div></div>
<p class="small">The list of students and the rules for changing it</p><div></div>
<p class="small">id, name, age</p>
</div>'''

SLIDES = [
 {'id': 'cover', 'kind': 'cover', 'eyebrow': 'ENCS5150 · EXP 9', 'title': 'Spring Boot Part 1',
  'lead': 'Write the server side: a Spring Boot REST API that lists, adds, changes and deletes students, tested with Postman and called from the Exp 8 app.'},
 {'id': 'app', 'eyebrow': 'THE LAB SERVER', 'title': 'One resource, five requests', 'body': [
  ('table', ['Request', 'Does', 'Answers'], [
    ['<code>GET /students</code>', 'List every student', '<code>200</code> and a JSON array'],
    ['<code>GET /students/3</code>', 'Get one student', '<code>200</code>, or <code>404</code> if there is none'],
    ['<code>POST /students</code>', 'Add a student from the JSON body', '<code>201</code> with its new id, or <code>400</code>'],
    ['<code>PUT /students/3</code>', 'Change its name and age', '<code>200</code>, <code>400</code> or <code>404</code>'],
    ['<code>DELETE /students/3</code>', 'Delete it', '<code>204</code>, or <code>404</code>']], {'widths': [30, 36], 'size': 26}),
  ('body', 'It runs on your laptop at <code>http://localhost:8080</code> and keeps the students in memory. The emulator reaches it at <code>10.0.2.2</code>.', {'bottom': True})]},
 {'id': 'boot', 'eyebrow': '01 · SPRING BOOT', 'title': 'A web server in one Java program', 'body': [
  ('cards', [
    {'tag': 'SPRING MVC', 'color': 'blue', 'title': 'Handles the requests', 'body': 'Reads the HTTP request, finds your method, turns JSON into objects and back.'},
    {'tag': 'SPRING BOOT', 'color': 'green', 'title': 'Sets it all up', 'body': 'Sensible defaults, and a built-in Tomcat web server. Run <code>main</code> and it listens on port 8080.'},
    {'tag': 'JACKSON', 'color': 'orange', 'title': 'Writes the JSON', 'body': 'Getters become fields on the way out; the empty constructor and setters build objects on the way in.'}]),
  ('code', '@SpringBootApplication\npublic class Exp9Application {\n    public static void main(String[] args) {\n        SpringApplication.run(Exp9Application.class, args);\n    }\n}', {'size': 22, 'style': 'margin-top:auto'})]},
 {'id': 'layers', 'eyebrow': '02 · THREE LAYERS', 'title': 'Controller, service, model', 'body': [
  ('raw', LAYERS),
  ('body', 'The controller stays thin: read the request, call the service, choose the response. The service knows nothing about HTTP, so in Exp 10 its list becomes a database and the controller doesn\'t change.', {'bottom': True})]},
 {'id': 'annotations', 'eyebrow': '03 · ANNOTATIONS', 'title': 'Annotations tell Spring what a class is', 'body': [
  ('table', ['Annotation', 'Means'], [
    ['<code>@Service</code>', 'Create one of these and share it: a <b>bean</b>'],
    ['<code>@RestController</code>', 'Methods handle requests; what they return is the response body'],
    ['<code>@RequestMapping("/students")</code>', 'Every URL in this class starts with <code>/students</code>'],
    ['<code>@GetMapping</code> · <code>@PostMapping</code> · <code>@PutMapping</code> · <code>@DeleteMapping</code>', 'This method handles that HTTP method'],
    ['<code>@PathVariable</code>', 'Take the value from the URL: <code>/students/{id}</code>'],
    ['<code>@RequestBody</code>', 'Build the object from the JSON body']], {'widths': [52], 'size': 24})]},
 {'id': 'di', 'eyebrow': '04 · DEPENDENCY INJECTION', 'title': 'Ask for the service, don\'t create it', 'body': [
  ('split', [('code', '''@RestController
@RequestMapping("/students")
public class StudentController {

    private final StudentService service;

    public StudentController(StudentService service) {
        this.service = service;
    }
}''', {'size': 22})], [
    ('pts', ['Spring sees the constructor needs a <code>StudentService</code> and passes in the one bean it made.',
             '<code>new StudentService()</code> would make a second, separate list.',
             'No bean (no <code>@Service</code>)? The server refuses to start, and says which bean is missing.'])], {'w': 900})]},
 {'id': 'service', 'eyebrow': '05 · THE SERVICE', 'title': 'A list in memory, shared by every request', 'body': [
  ('split', [('code', '''@Service
public class StudentService {
    private final List<Student> students = new ArrayList<>();
    private int nextId = 1;

    public synchronized Student add(Student student) {
        student.setId(nextId++);
        students.add(student);
        return student;
    }

    public synchronized Optional<Student> findById(int id) {
        return students.stream()
                .filter(s -> s.getId() == id).findFirst();
    }
}''', {'size': 20})], [
    ('pts', ['The <b>server</b> chooses the id, whatever the client sent.',
             '<code>Optional</code>: the student, or empty. Empty becomes <code>404</code>.',
             '<code>synchronized</code>: requests run on many threads at once; they take turns with the list.',
             'Stop the server and every change is gone. Exp 10 adds a database.'])], {'w': 960})]},
 {'id': 'controller', 'eyebrow': '06 · THE CONTROLLER', 'title': 'Choose the status code with ResponseEntity', 'body': [
  ('split', [('code', '''@GetMapping("/{id}")
public ResponseEntity<Student> getOne(@PathVariable int id) {
    return ResponseEntity.of(service.findById(id));
}

@PostMapping
public ResponseEntity<Student> add(@RequestBody Student student) {
    if (!isValid(student)) {
        return ResponseEntity.badRequest().build();
    }
    Student saved = service.add(student);
    return ResponseEntity.created(
            URI.create("/students/" + saved.getId())).body(saved);
}''', {'size': 20})], [
    ('table', ['Built with', 'Answer'], [
      ['<code>ResponseEntity.of(optional)</code>', '<code>200</code> or <code>404</code>'],
      ['<code>created(uri).body(saved)</code>', '<code>201</code> + <code>Location</code>'],
      ['<code>badRequest().build()</code>', '<code>400</code>'],
      ['<code>noContent().build()</code>', '<code>204</code>']], {'widths': [62], 'size': 22})], {'w': 1000})]},
 {'id': 'postman', 'eyebrow': '07 · RUN AND CHECK', 'title': 'Every method, in Postman', 'body': [
  ('table', ['Send', 'Body', 'Answer'], [
    ['<code>GET /students</code>', '', '<code>200</code>, six students'],
    ['<code>POST /students</code>', '<code>{"name": "Lina", "age": 20}</code>', '<code>201</code>, <code>"id": 7</code>, <code>Location: /students/7</code>'],
    ['<code>PUT /students/7</code>', '<code>{"name": "Lina", "age": 21}</code>', '<code>200</code>, now 21'],
    ['<code>DELETE /students/7</code>', '', '<code>204</code>, then <code>404</code> the second time'],
    ['<code>POST</code> with an empty name', '<code>{"name": "", "age": 20}</code>', '<code>400</code>'],
    ['<code>POST</code> with Body left at <b>Text</b>', '', '<code>415 Unsupported Media Type</code>'],
    ['<code>GET /students/abc</code>', '', '<code>400</code>: <code>abc</code> isn\'t an <code>int</code>']], {'widths': [30, 34], 'size': 22}),
  ('small', 'Body → raw → JSON. After every code change, Rerun: the server only sees the code it started with.', {'bottom': True})]},
 {'id': 'android', 'eyebrow': '08 · FROM THE EXP 8 APP', 'title': 'Point the app at your laptop', 'body': [
  ('cards', [
    {'tag': 'MAINACTIVITY', 'color': 'green', 'title': 'New addresses', 'blocks': [('code', 'STUDENTS_URL    = "http://10.0.2.2:8080/students"\nADD_STUDENT_URL = "http://10.0.2.2:8080/students"', {'lang': 'text', 'size': 19})],
     'body': 'In the emulator, <code>localhost</code> is the emulator. <code>10.0.2.2</code> is your laptop.'},
    {'tag': 'NETWORK SECURITY CONFIG', 'color': 'blue', 'title': 'Plain HTTP, one address', 'blocks': [('code', '<domain-config\n    cleartextTrafficPermitted="true">\n    <domain>10.0.2.2</domain>\n</domain-config>', {'lang': 'xml', 'size': 19})],
     'body': 'Your server has no HTTPS. Allow cleartext for <code>10.0.2.2</code> only, as in Exp 8.'}]),
  ('body', 'Android 17 and later: also add the <code>ACCESS_LOCAL_NETWORK</code> permission, then allow <b>Nearby devices</b> in the app\'s settings. Without it, every request times out.', {'bottom': True})]},
 {'id': 'manual', 'eyebrow': '09 · DIFFERENCES FROM THE MANUAL', 'title': 'What the guide changes', 'body': [
  ('table', ['Manual', 'This guide', 'Why'], [
    ['Users: name, user name, email', 'Students: id, name, age', 'The Exp 8 app can call it'],
    ['<code>PUT</code> and <code>DELETE</code> left as comments', 'All four methods, plus <code>GET /{id}</code>', 'The manual\'s don\'t compile'],
    ['Returns <code>true</code>, always <code>200</code>', '<code>ResponseEntity</code>: 201, 204, 400, 404', 'The code says what happened'],
    ['<code>@RequestMapping</code> with no method', '<code>@GetMapping</code> and friends', 'It accepted every method'],
    ['<code>@Autowired</code> field', 'Constructor injection', 'A <code>final</code> field; Spring\'s advice'],
    ['A plain <code>ArrayList</code>', '<code>synchronized</code> methods', 'Requests run on many threads'],
    ['<code>import java.awt.List</code>', '<code>java.util.List</code>', 'A UI widget, not a list']], {'widths': [32, 34], 'size': 22})]},
 {'id': 'problems', 'eyebrow': '10 · COMMON PROBLEMS', 'title': "If it doesn't work", 'body': [
  ('table', ['Symptom', 'Cause and fix'], [
    ['No green play button, red code', 'Open the folder with <code>pom.xml</code> inside; set a JDK 21.'],
    ['<code>Port 8080 was already in use</code>', 'It is already running. Stop it, or set <code>server.port=8081</code>.'],
    ['<code>required a bean of type … StudentService</code>', '<code>@Service</code> is missing, or the class is outside the package.'],
    ['A change has no effect', 'Rerun the server.'],
    ['<code>415 Unsupported Media Type</code>', 'Postman Body → raw → <b>JSON</b>.'],
    ['The app can\'t connect', '<code>10.0.2.2</code>, not <code>localhost</code>; is the server running?'],
    ['<code>Cleartext HTTP traffic … not permitted</code>', 'Add <code>network_security_config.xml</code>.']], {'widths': [44], 'size': 23})]},
 {'id': 'takeaways', 'kind': 'takeaways', 'items': [
   'Spring Boot is a whole web server in one Java program: run main, it listens on 8080.',
   'Controller, service, model: annotations tell Spring which is which, and it wires them together.',
   'Mapping annotations connect a URL and an HTTP method to a Java method; Jackson does the JSON.',
   'Answer with the status code that means what happened, using ResponseEntity.']},
]
