TITLE = "Spring Boot Part 2"
LAYERS = '''<div style="display:grid; grid-template-columns:1fr 70px 1fr 70px 1fr 70px 1fr; gap:10px; align-items:center">
<div class="node node-blue" style="font-size:24px">Controller<br><span style="font-size:18px">StudentController</span></div>
<p class="small" style="text-align:center">calls</p>
<div class="node node-green" style="font-size:24px">Service<br><span style="font-size:18px">StudentService</span></div>
<p class="small" style="text-align:center">calls</p>
<div class="node node-orange" style="font-size:24px">Repository<br><span style="font-size:18px">StudentRepository</span></div>
<p class="small" style="text-align:center">SQL</p>
<div class="node node-green" style="font-size:24px">MySQL<br><span style="font-size:18px">table students</span></div>
<p class="small">Unchanged since Exp 9</p><div></div>
<p class="small">Its list becomes repository calls</p><div></div>
<p class="small">New: an interface, no code</p><div></div>
<p class="small">Survives a restart</p>
</div>'''

SLIDES = [
 {'id': 'cover', 'kind': 'cover', 'eyebrow': 'ENCS5150 · EXP 10', 'title': 'Spring Boot Part 2',
  'lead': 'Move the Exp 9 students into a MySQL database with Spring Data JPA, without writing SQL, and keep the same REST API.'},
 {'id': 'problem', 'eyebrow': 'THE PROBLEM', 'title': 'Exp 9 forgets everything', 'body': [
  ('cards', [
    {'tag': 'EXP 9', 'color': 'orange', 'title': 'A list in memory', 'body': 'Stop the server and every student you added is gone. No other program can see the data.'},
    {'tag': 'EXP 10', 'color': 'green', 'title': 'A table in MySQL', 'body': 'The rows stay after a restart, and Workbench, or any other program, reads the same data.'}]),
  ('body', 'The controller and the URLs stay the same, so Postman and the Exp 8 app work without changes.', {'bottom': True})]},
 {'id': 'orm', 'eyebrow': '01 · ORM', 'title': 'Objects in Java, rows in a table', 'body': [
  ('table', ['Name', 'What it is'], [
    ['<b>JPA</b>', 'The standard: annotations such as <code>@Entity</code> and <code>@Id</code>. Rules only.'],
    ['<b>Hibernate</b>', 'Does the work: reads the annotations, writes and sends the SQL'],
    ['<b>JDBC driver</b>', 'Speaks one database\'s protocol: <code>mysql-connector-j</code>'],
    ['<b>Spring Data JPA</b>', 'You declare a repository interface; Spring writes the class']], {'widths': [30], 'size': 26}),
  ('body', 'Class → table, field → column, object → row, <code>id</code> → primary key.', {'bottom': True})]},
 {'id': 'setup', 'eyebrow': '02 · SETUP', 'title': 'A database and three dependencies', 'body': [
  ('split', [('code', 'CREATE DATABASE encs5150;', {'lang': 'sql', 'size': 24}),
             ('pts', ['Initializr: <b>Spring Web</b>, <b>Spring Data JPA</b>, <b>MySQL Driver</b>.',
                      'You never create the table: Hibernate does, on the first run.'])], [
    ('code', '''spring.datasource.url=jdbc:mysql://localhost:3306/encs5150
spring.datasource.username=root
spring.datasource.password=your-mysql-password
spring.jpa.hibernate.ddl-auto=update
spring.jpa.show-sql=true
spring.jpa.open-in-view=false''', {'lang': 'text', 'size': 19})], {'w': 760})]},
 {'id': 'entity', 'eyebrow': '03 · THE ENTITY', 'title': 'Annotations map the class to a table', 'body': [
  ('split', [('code', '''@Entity
@Table(name = "students")
public class Student {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;

    @Column(nullable = false, length = 50)
    private String name;

    private int age;
    // empty constructor, getters, setters
}''', {'size': 20})], [
    ('pts', ['<code>jakarta.persistence</code>, not the manual\'s <code>javax</code>.',
             '<code>IDENTITY</code>: MySQL\'s <code>AUTO_INCREMENT</code> picks the id.',
             '<code>Integer</code>, so an unsaved student can have <code>null</code> as its id.',
             '<code>nullable = false</code> becomes <code>NOT NULL</code> in the table itself.'])], {'w': 960})]},
 {'id': 'repository', 'eyebrow': '04 · THE REPOSITORY', 'title': 'An interface, and Spring writes the rest', 'body': [
  ('code', '''public interface StudentRepository extends JpaRepository<Student, Integer> {
    List<Student> findByNameContainingIgnoreCase(String text);
}''', {'size': 22}),
  ('table', ['Call', 'SQL'], [
    ['<code>findAll()</code> · <code>findById(3)</code>', '<code>SELECT</code>'],
    ['<code>save(s)</code>', '<code>INSERT</code> if the id is <code>null</code>, else <code>UPDATE</code>'],
    ['<code>deleteById(3)</code> · <code>existsById(3)</code> · <code>count()</code>', '<code>DELETE</code> · <code>SELECT COUNT</code>'],
    ['<code>findByNameContainingIgnoreCase("sa")</code>', '<code>WHERE UPPER(name) LIKE \'%SA%\'</code>, from the name']], {'widths': [52], 'size': 22})]},
 {'id': 'layers', 'eyebrow': '05 · FOUR LAYERS', 'title': 'Only the service changes', 'body': [
  ('raw', LAYERS),
  ('body', 'The service sets the id to <code>null</code> before <code>save</code>, so a <code>POST</code> always adds a row and never overwrites one. A <code>CommandLineRunner</code> seeds the six students into an empty table.', {'bottom': True})]},
 {'id': 'check', 'eyebrow': '06 · RUN AND CHECK', 'title': 'What Exp 9 could not do', 'body': [
  ('table', ['Do this', 'What happens'], [
    ['First run', '<code>create table students (...)</code>, six inserts'],
    ['<code>POST</code> Lina, stop, run again, <code>GET</code>', 'Lina is still there'],
    ['<code>DELETE /students/7</code>, then <code>POST</code>', 'The new id is 8 or more: ids are never reused'],
    ['<code>UPDATE students SET age = 30 ...</code> in Workbench', '<code>GET</code> shows it: the server reads the table'],
    ['<code>GET /students/search?name=SA</code>', 'Sara: the search ignores case'],
    ['Add a field <code>email</code>, rerun', '<code>alter table students add column email</code>']], {'widths': [50], 'size': 23})]},
 {'id': 'manual', 'eyebrow': '07 · DIFFERENCES FROM THE MANUAL', 'title': 'What the guide changes', 'body': [
  ('table', ['Manual', 'This guide', 'Why'], [
    ['<code>javax.persistence</code>', '<code>jakarta.persistence</code>', 'Spring Boot 3 and later'],
    ['<code>ddl-auto</code> on the password line', 'Its own line', 'Otherwise it is part of the password'],
    ['<code>MySQL5Dialect</code>, naming strategy', 'Removed', 'Gone from Hibernate 6; detected for you'],
    ['<code>GenerationType.AUTO</code>', '<code>IDENTITY</code>', 'No extra <code>_seq</code> table'],
    ['<code>GET</code> and <code>POST</code>, returns <code>"success"</code>', 'The full Exp 9 controller', 'Status codes; the app still works'],
    ['<code>save</code> with the client\'s id', 'id set to <code>null</code> first', 'A <code>POST</code> could overwrite a row']], {'widths': [34, 30], 'size': 22})]},
 {'id': 'problems', 'eyebrow': '08 · COMMON PROBLEMS', 'title': "If it doesn't work", 'body': [
  ('table', ['Message', 'Fix'], [
    ['<code>Access denied for user \'root\'</code>', 'The password in <code>application.properties</code>'],
    ['<code>Unknown database \'encs5150\'</code>', '<code>CREATE DATABASE encs5150;</code> in Workbench'],
    ['<code>Communications link failure</code>', 'MySQL isn\'t running: start it in Services'],
    ['<code>Not a managed type</code>', '<code>@Entity</code> is missing, or the class is outside the package'],
    ['<code>No property \'nmae\' found</code>', 'A typo in a query method\'s name'],
    ['<code>Port 8080 was already in use</code>', 'The Exp 9 server is still running']], {'widths': [48], 'size': 23})]},
 {'id': 'takeaways', 'kind': 'takeaways', 'items': [
   'JPA annotations map a class to a table; Hibernate writes the SQL.',
   'A JpaRepository is an interface: Spring writes the class, and builds queries from method names.',
   'The data now lives in MySQL, so it survives a restart and other programs see it.',
   'Only the service changed: the controller and its REST API are the same as in Exp 9.']},
]
