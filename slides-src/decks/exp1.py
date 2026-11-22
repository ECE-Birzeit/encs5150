TITLE = "Introduction to Android Programming"
PHONE = '''<div class="phone"><p class="field">Sara</p><p class="btn solo">Say Hello</p><p class="big">Hello, Sara!</p></div>'''
SLIDES = [
 {'id': 'cover', 'kind': 'cover', 'eyebrow': 'ENCS5150 · EXP 1', 'title': 'Introduction to Android Programming',
  'lead': 'Your first project: the parts every app is made of, a screen in XML, Java code that answers a tap, and running it on the emulator and on a phone.'},
 {'id': 'app', 'eyebrow': 'THE LAB APP', 'title': 'A text field, a button and a greeting', 'body': [
  ('raw', '<div class="split-phone">' + PHONE + '<div class="pts" style="gap:32px; flex:1">'
   '<div><h3>Type a name</h3><p class="body">An <code>EditText</code> with the hint “Enter your name”.</p></div>'
   '<div><h3>Tap Say Hello</h3><p class="body">The <code>Button</code> runs your Java code.</p></div>'
   '<div><h3>Get a greeting</h3><p class="body">The <code>TextView</code> shows <b>Hello, Sara!</b> An empty field shows the error “Please enter your name” instead.</p></div>'
   '<div><h3>Run it twice</h3><p class="body">On the emulator, then on a real phone.</p></div></div></div>')]},
 {'id': 'components', 'eyebrow': '01 · APP COMPONENTS', 'title': 'An app is built from four kinds of components', 'body': [
  ('table', ['Component', 'What it is', 'Example'], [
    {'cells': ['<b>Activity</b>', 'One screen with a user interface. Most labs are about Activities.', 'A login screen']},
    ['<b>Service</b>', 'Work done in the background, with no UI', 'Downloading new email'],
    ['<b>Broadcast Receiver</b>', 'Reacts to system-wide announcements', 'Doing something when Wi-Fi connects'],
    ['<b>Content Provider</b>', "Shares an app's data with other apps", 'The Contacts app sharing phone numbers']],
   {'widths': [26, 44], 'size': 28}),
  ('body', 'You will meet all four during the course. This lab has one Activity, <code>MainActivity</code>.', {'bottom': True})]},
 {'id': 'project', 'eyebrow': '02 · THE PROJECT', 'title': 'Three files to open first', 'body': [
  ('cards', [
    {'tag': 'MANIFESTS/', 'color': 'soft', 'title': 'AndroidManifest.xml', 'body': ["Lists the app's components (every Activity), the permissions it needs, and which Activity opens from the icon.",
      'The <code>MAIN</code> / <code>LAUNCHER</code> intent filter makes <code>MainActivity</code> open first.']},
    {'tag': 'RES/LAYOUT/', 'color': 'blue', 'title': 'activity_main.xml', 'body': ['<b>What</b> is on screen. Switch between <b>Code</b>, <b>Split</b> and <b>Design</b> in the top-right corner.']},
    {'tag': 'JAVA/', 'color': 'green', 'title': 'MainActivity.java', 'body': ['<b>What happens</b>: the code that shows the layout and reacts to the user.']}])]},
 {'id': 'r-class', 'eyebrow': '02 · THE PROJECT', 'title': 'The R class joins the layout to the code', 'body': [
  ('split', [
    ('code', '<Button\n    android:id="@+id/button_Greet"\n    … />', {'lang': 'xml'}),
    ('code', 'setContentView(R.layout.activity_main);\nButton greetButton =\n        findViewById(R.id.button_Greet);'),
   ], [
    ('defs', [('The layout names each view', 'Every view you use from code gets an id: <code>@+id/button_Greet</code>.'),
              ('The build generates R', 'One constant for every layout, id, string and image: <code>R.layout.activity_main</code>, <code>R.id.button_Greet</code>.'),
              ('Never edit R', 'If <code>R</code> shows up red, a resource file usually has an error.')])], {'w': 820})]},
 {'id': 'layout', 'eyebrow': '03 · THE LAYOUT', 'title': 'A vertical LinearLayout with three views', 'body': [
  ('split', [
    ('code', '<LinearLayout\n    android:id="@+id/main"\n    android:orientation="vertical" …>\n\n    <EditText\n        android:id="@+id/editText_Name"\n        android:layout_width="match_parent"\n        android:hint="Enter your name" … />\n\n    <Button\n        android:id="@+id/button_Greet"\n        android:layout_width="wrap_content"\n        android:text="Say Hello" … />\n\n    <TextView\n        android:id="@+id/textView_Greeting" … />\n</LinearLayout>', {'lang': 'xml', 'size': 21}),
   ], [
    ('pts', ['<code>orientation="vertical"</code> stacks the children from top to bottom.',
             '<code>match_parent</code>: as wide as my parent. <code>wrap_content</code>: just big enough for my content.',
             '<code>hint</code> is the grey placeholder shown while the field is empty.',
             'The root keeps <code>@+id/main</code>, because the template\'s Java code looks for it.',
             '<code>"Say Hello"</code> gets a <i>Hardcoded string</i> warning. Real apps use <code>strings.xml</code>; in the labs it is fine.'])], {'w': 860})]},
 {'id': 'code', 'eyebrow': '04 · THE CODE', 'title': 'Find the views, then listen for the tap', 'body': [
  ('split', [
    ('code', '''EditText nameEditText = findViewById(R.id.editText_Name);
Button greetButton = findViewById(R.id.button_Greet);
TextView greetingTextView = findViewById(R.id.textView_Greeting);

greetButton.setOnClickListener(new View.OnClickListener() {
    @Override
    public void onClick(View view) {
        String name = nameEditText.getText().toString().trim();
        if (name.isEmpty()) {
            nameEditText.setError("Please enter your name");
        } else {
            greetingTextView.setText("Hello, " + name + "!");
        }
    }
});''', {'size': 20}),
   ], [
    ('pts', ['<b>findViewById</b> returns the view for each id. No cast is needed.',
             '<b>setOnClickListener</b> registers an event listener. Android calls <code>onClick</code> on every tap.',
             '<b>onClick</b> reads the text, then shows an error with <code>setError</code> or a greeting with <code>setText</code>.'])], {'w': 1000}),
  ('small', 'The same listener as a lambda: <code>greetButton.setOnClickListener(view -&gt; …);</code>', {'bottom': True})]},
 {'id': 'run', 'eyebrow': '05 · RUN AND CHECK', 'title': 'On the emulator, then on a phone', 'body': [
  ('cards', [
    {'tag': 'EMULATOR', 'color': 'blue', 'title': 'Select it, press Run', 'body': 'Pick your emulator in the toolbar and press the green play button.'},
    {'tag': 'PHONE', 'color': 'green', 'title': 'Enable USB debugging', 'body': 'Plug the phone in, accept <b>Allow USB debugging?</b>, select it and press Run. The app stays installed.'}]),
  ('table', ['Do this', 'You should see'], [
    ['Start the app', 'An empty field, a <b>Say Hello</b> button, no greeting'],
    ['Tap Say Hello with the field empty', 'A red error icon and “Please enter your name”'],
    ['Type <code>Sara</code> and tap', '<b>Hello, Sara!</b>'],
    ['Rotate the emulator', 'The layout still looks right']], {'widths': [40], 'size': 25})]},
 {'id': 'problems', 'eyebrow': '06 · COMMON PROBLEMS', 'title': "If it doesn't work", 'body': [
  ('table', ['Symptom', 'Cause and fix'], [
    ["<code>Cannot resolve symbol 'R'</code>", 'An XML file has an error. Fix it, then <b>Build → Rebuild Project</b>.'],
    ["<code>Cannot resolve symbol 'editText_Name'</code>", "The id in Java doesn't match the layout. Ids are case-sensitive."],
    ['Crash at <code>setOnApplyWindowInsetsListener</code>', 'The root lost <code>android:id="@+id/main"</code>. Add it back.'],
    ['<code>ComponentActivity</code> or Kotlin', 'You chose <b>Empty Activity</b>. Recreate with <b>Empty Views Activity</b>.'],
    ['The phone is not listed', 'Accept the USB debugging prompt. Try another cable: some only charge.']], {'widths': [42], 'size': 25})]},
 {'id': 'takeaways', 'kind': 'takeaways', 'items': [
   'An app is built from Activities, Services, Broadcast Receivers and Content Providers.',
   'The manifest lists the components; MAIN and LAUNCHER pick the first screen.',
   'XML says what is on screen, Java says what happens, and R joins them.',
   'setOnClickListener makes Android call your onClick on every tap.']},
]
