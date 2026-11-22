TITLE = "Integrating a REST API"
THREADS = '''<div style="display:grid; grid-template-columns:220px 1fr 1.6fr 1fr; gap:12px; align-items:stretch">
<p class="rowlabel" style="align-self:center">Main thread</p>
<div class="node node-green" style="font-size:24px">Show spinner,<br>start request</div>
<div style="border:3px dashed #D6D4CA; border-radius:14px; display:flex; align-items:center; justify-content:center"><p class="small">free: draws, scrolls, answers taps</p></div>
<div class="node node-green" style="font-size:24px">Hide spinner,<br>show the result</div>
<p class="rowlabel" style="align-self:center">Background</p>
<div></div>
<div class="node node-blue" style="font-size:24px">Send, wait for the reply, parse the JSON</div>
<div></div>
<div></div>
<p class="cb" style="position:static; font-size:22px">executor.execute(…)</p>
<div></div>
<p class="cb" style="position:static; font-size:22px">mainHandler.post(…)</p>
</div>'''

SLIDES = [
 {'id': 'cover', 'kind': 'cover', 'eyebrow': 'ENCS5150 · EXP 8', 'title': 'Integrating a REST API',
  'lead': 'An app that downloads students as JSON with a GET, sends a new one with a POST, and does all its networking on a background thread.'},
 {'id': 'app', 'eyebrow': 'THE LAB APP', 'title': 'Two buttons, two servers', 'body': [
  ('cards', [
    {'tag': 'GET · THIS SITE', 'color': 'green', 'title': 'Get Data', 'blocks': [('code', 'https://encs5150.birzeit.me/api/students.json', {'lang': 'text', 'size': 19})],
     'body': 'Downloads a list of students as JSON, turns it into Java objects, and lists them.'},
    {'tag': 'POST · JSONPLACEHOLDER', 'color': 'blue', 'title': 'Add Student', 'blocks': [('code', 'https://jsonplaceholder.typicode.com/users', {'lang': 'text', 'size': 19})],
     'body': 'Sends a new student as JSON and shows the server\'s answer. A test server: it answers like a real API but saves nothing.'}]),
  ('body', 'Both requests run on a background thread, with a spinner while they wait and a clear message if anything goes wrong.', {'bottom': True})]},
 {'id': 'rest', 'eyebrow': '01 · REST', 'title': 'Resources at addresses, verbs from HTTP', 'body': [
  ('table', ['Method', 'Means', 'Example'], [
    {'cells': ['<code>GET</code>', 'Read', '<code>GET /students</code> returns the list of students · <b>Get Data</b>']},
    {'cells': ['<code>POST</code>', 'Create', '<code>POST /students</code> with a student in the body adds one · <b>Add Student</b>']},
    ['<code>PUT</code>', 'Replace', '<code>PUT /students/3</code> replaces student 3'],
    ['<code>DELETE</code>', 'Delete', '<code>DELETE /students/3</code> deletes student 3']], {'widths': [16, 16], 'size': 27}),
  ('body', 'Each kind of data, such as students, is a <b>resource</b> with its own address. In Exp 9 you write a server like this; in this lab you write only the app side.', {'bottom': True})]},
 {'id': 'request', 'eyebrow': '02 · REQUEST AND RESPONSE', 'title': 'What the app\'s POST sends, and what comes back', 'body': [
  ('split', [('raw', '<p class="tag tag-blue">REQUEST</p>'), ('code', 'POST /users HTTP/1.1\nHost: jsonplaceholder.typicode.com\nContent-Type: application/json; charset=utf-8\nAccept: application/json\n\n{"name":"Ahmad","age":21}', {'lang': 'text', 'size': 20})],
   [('raw', '<p class="tag tag-green">RESPONSE</p>'), ('code', 'HTTP/1.1 201 Created\nContent-Type: application/json; charset=utf-8\n\n{\n  "name": "Ahmad",\n  "age": 21,\n  "id": 11\n}', {'lang': 'text', 'size': 20})], {'w': 860}),
  ('body', 'A request has a method, a URL, headers and maybe a body. <code>Content-Type</code> says what the body is; <code>Accept</code> says what you want back.', {'bottom': True})]},
 {'id': 'codes', 'eyebrow': '02 · REQUEST AND RESPONSE', 'title': 'The first digit of the status code is what matters', 'body': [
  ('table', ['Code', 'Means', 'You will see it when'], [
    ['<code>200 OK</code>', 'It worked, the answer is in the body', 'Get Data succeeds'],
    ['<code>201 Created</code>', 'It worked, something was created', 'Add Student succeeds'],
    ['<code>404 Not Found</code>', 'There is nothing at that address', 'The URL has a typo'],
    ['<code>500 Internal Server Error</code>', 'The server crashed handling it', 'The server has a bug']], {'widths': [30, 38], 'size': 27}),
  ('cards', [
    {'tag': '2XX', 'color': 'green', 'title': 'Success'},
    {'tag': '4XX', 'color': 'orange', 'title': 'The request was wrong'},
    {'tag': '5XX', 'color': 'red', 'title': 'The server failed'}], {'style': 'margin-top:auto'})]},
 {'id': 'json', 'eyebrow': '03 · JSON', 'title': 'Arrays become lists, objects become Students', 'body': [
  ('split', [('code', '[\n  { "id": 1, "name": "Ahmad", "age": 21 },\n  { "id": 2, "name": "Omar", "age": 22 }\n]', {'lang': 'text', 'size': 22}),
             ('code', '''JSONArray array = new JSONArray(json);
for (int i = 0; i < array.length(); i++) {
    students.add(fromJson(array.getJSONObject(i)));
}

JSONObject object = …;
return new Student(object.getInt("id"),
        object.getString("name"), object.getInt("age"));''', {'size': 20})], [
    ('table', ['JSON', 'Class', 'Use'], [
      ['<code>[ … ]</code>', '<code>JSONArray</code>', '<code>length()</code>, <code>getJSONObject(i)</code>'],
      ['<code>{ … }</code>', '<code>JSONObject</code>', '<code>getInt("id")</code>, <code>getString("name")</code>, <code>put(…)</code>']], {'widths': [16, 30], 'size': 23}),
    ('body', 'Built into Android, no library. Each <code>get</code> throws <code>JSONException</code> if a field is missing or the wrong type.'),
    ('body', '<code>toJson</code> builds the object to send, with no <code>id</code>: the server chooses it.')], {'w': 860})]},
 {'id': 'threads', 'eyebrow': '04 · NEVER ON THE MAIN THREAD', 'title': 'Wait in the background, show on the main thread', 'body': [
  ('raw', THREADS),
  ('table', ['Break the rule', 'Android throws'], [
    ['A request on the main thread (the app would freeze, then ANR)', '<code>NetworkOnMainThreadException</code>'],
    ['Touch a view from the background thread', '<code>CalledFromWrongThreadException</code>']], {'widths': [56], 'size': 25}),
  ('small', '<code>Executors.newSingleThreadExecutor()</code> runs requests one after another; a <code>Handler</code> on <code>Looper.getMainLooper()</code> runs posted code on the main thread.', {'bottom': True})]},
 {'id': 'get', 'eyebrow': '04 · NEVER ON THE MAIN THREAD', 'title': 'getStudents, thread by thread', 'body': [
  ('split', [('code', '''setBusy(true, "Connecting…");
executor.execute(() -> {
    try {
        HttpManager.Response response = HttpManager.get(STUDENTS_URL);
        if (!response.isSuccessful()) {
            showError("The server answered " + response.code);
            return;
        }
        List<Student> students = StudentJsonParser.fromJsonArray(response.body);
        mainHandler.post(() -> {
            setBusy(false, "Got " + students.size() + " students");
            for (Student student : students) addRow(student);
        });
    } catch (IOException e) {
        showError(describe(e));
    } catch (JSONException e) {
        showError("The reply is not the JSON we expected");
    }
});''', {'size': 19})], [
    ('pts', ['<b>setBusy</b> shows the spinner and disables both buttons, so a second tap can\'t start a second request.',
             'Everything before <code>mainHandler.post</code> runs in the background: request, status check, parsing.',
             '<b>showError</b> also goes through <code>mainHandler.post</code>.',
             '<b>onDestroy</b> shuts the executor down.'])], {'w': 1060})]},
 {'id': 'http', 'eyebrow': '05 · HTTPMANAGER', 'title': 'HttpURLConnection, step by step', 'body': [
  ('split', [('code', '''HttpURLConnection connection = (HttpURLConnection)
        URI.create(address).toURL().openConnection();
connection.setConnectTimeout(TIMEOUT_MS);
connection.setReadTimeout(TIMEOUT_MS);

connection.setRequestMethod("POST");
connection.setRequestProperty("Content-Type",
        "application/json; charset=utf-8");
connection.setDoOutput(true);            // this request has a body
try (OutputStream out = connection.getOutputStream()) {
    out.write(json.getBytes(StandardCharsets.UTF_8));
}

int code = connection.getResponseCode(); // send, and wait
InputStream stream = code < 400
        ? connection.getInputStream() : connection.getErrorStream();''', {'size': 19})], [
    ('pts', ['<b>Timeouts</b>: give up after 10 seconds instead of waiting for ever.',
             '<code>getResponseCode()</code> sends the request and waits for the answer.',
             'A <code>4xx</code>/<code>5xx</code> body is on the <b>error stream</b>; <code>getInputStream()</code> would throw.',
             '<code>Response</code> holds the code and the body; <code>isSuccessful()</code> is any 2xx. <code>disconnect()</code> runs in <code>finally</code>.'])], {'w': 1000})]},
 {'id': 'permission', 'eyebrow': '06 · PERMISSIONS AND HTTPS', 'title': 'One permission, and HTTPS only', 'body': [
  ('cards', [
    {'tag': 'EVERY NETWORK APP', 'color': 'green', 'title': 'The INTERNET permission', 'blocks': [('code', '<uses-permission\n    android:name="android.permission.INTERNET" />', {'lang': 'xml', 'size': 20})],
     'body': 'Above <code>&lt;application&gt;</code>. Granted at install, without asking. Missing it: <code>SecurityException</code>.'},
    {'tag': 'SINCE ANDROID 9', 'color': 'blue', 'title': 'HTTPS by default', 'blocks': [('code', '<domain-config\n    cleartextTrafficPermitted="true">\n    <domain>10.0.2.2</domain>\n</domain-config>', {'lang': 'xml', 'size': 20})],
     'body': 'Both servers use HTTPS. For your own laptop server in Exp 9, allow plain HTTP to <code>10.0.2.2</code> only.'}])]},
 {'id': 'break', 'eyebrow': '07 · RUN AND CHECK', 'title': 'Get it working, then break it on purpose', 'body': [
  ('table', ['Do this', 'On screen'], [
    {'cells': ['Press <b>Get Data</b>', '“Got 6 students” and the list']},
    {'cells': ['Fill in name and age, press <b>Add Student</b>', '<code>The server answered 201 with:</code> and the JSON, <code>"id": 11</code>']},
    ['Airplane mode, then Get Data', '“No internet connection, or the address is wrong” (<code>UnknownHostException</code>)'],
    ['<code>students.json</code> → <code>student.json</code>', '“The server answered 404”'],
    ['URL → <code>…/users/1</code> (one object)', '“The reply is not the JSON we expected”'],
    ['<code>https</code> → <code>http</code>', '“Cleartext HTTP traffic … not permitted”'],
    ['Move the request out of <code>executor.execute</code>', 'A crash: <code>NetworkOnMainThreadException</code>']], {'widths': [40], 'size': 23})]},
 {'id': 'manual', 'eyebrow': '08 · DIFFERENCES FROM THE MANUAL', 'title': 'What the guide changes', 'body': [
  ('table', ['Manual', 'This guide', 'Why'], [
    ['A <code>mocky.io</code> address, taken down', 'A file on this site', 'The manual\'s app gets no data'],
    ['GET only', 'Plus a POST', 'The objectives promised one'],
    ['<code>AsyncTask</code>', '<code>ExecutorService</code> + <code>Handler</code>', 'Deprecated; leaked the Activity, needed a cast, parsed on the main thread'],
    ['Errors return <code>null</code>', 'Each failure becomes a message', 'Any network problem crashed the app'],
    ['No status code check', '<code>getResponseCode()</code>', 'Can\'t tell a list from an error page'],
    ['<code>base-config</code> cleartext for every address', 'HTTPS; cleartext for <code>10.0.2.2</code> only', 'Stays as safe as before'],
    ['<code>android.support…ConstraintLayout</code>, fixed size', 'A LinearLayout; the list scrolls', 'The old class doesn\'t inflate']], {'widths': [32, 30], 'size': 22})]},
 {'id': 'problems', 'eyebrow': '09 · COMMON PROBLEMS', 'title': "If it doesn't work", 'body': [
  ('table', ['Symptom', 'Cause and fix'], [
    ['<code>missing INTERNET permission?</code>', 'Add <code>&lt;uses-permission&gt;</code> above <code>&lt;application&gt;</code>.'],
    ['<code>NetworkOnMainThreadException</code>', 'Every HttpManager call goes inside <code>executor.execute</code>.'],
    ['<code>CalledFromWrongThreadException</code>', 'Wrap view changes in <code>mainHandler.post</code>.'],
    ['“No internet connection” on the emulator', 'Turn Airplane mode off, or Cold Boot the emulator.'],
    ['<code>JSONException: No value for age</code>', 'A field name doesn\'t match the JSON. Names are case-sensitive.'],
    ['The spinner never goes away', 'A path ends without <code>mainHandler.post</code> or <code>showError</code>.'],
    ['The added student always gets id 11', 'JSONPlaceholder only pretends to save.']], {'widths': [42], 'size': 23})]},
 {'id': 'takeaways', 'kind': 'takeaways', 'items': [
   'A request is a method, a URL, headers and maybe a body; check the status code first.',
   'JSONArray and JSONObject turn the reply into Java objects, field by field.',
   'Network in the background with an executor, views on the main thread with a Handler.',
   'Ask for INTERNET, use HTTPS, and turn every failure into a message.']},
]
