TITLE = "Singleton and Shared Preferences"
SLIDES = [
 {'id': 'cover', 'kind': 'cover', 'eyebrow': 'ENCS5150 · EXP 6', 'title': 'Singleton and Shared Preferences',
  'lead': 'Two screens that save and read a username, a password, a checkbox and a counter in a small key–value file, through one singleton class.'},
 {'id': 'app', 'eyebrow': 'THE LAB APP', 'title': 'Save on one screen, load on the other', 'body': [
  ('cards', [
    {'tag': 'MAINACTIVITY', 'color': 'green', 'title': 'The form', 'body': ['A username, a password and a <b>Remember password</b> checkbox. <b>Save</b> also counts how many times you saved.', 'On launch the form is filled with what was saved last time.']},
    {'tag': 'SECONDACTIVITY', 'color': 'blue', 'title': 'The values', 'body': ['<b>Load</b> reads the three values back and shows them. <b>Back</b> returns to the form.']},
    {'tag': 'SHAREDPREFMANAGER', 'color': 'orange', 'title': 'One singleton', 'body': 'Both screens use the file through this one class.'}]),
  ('body', 'Both layouts are <code>ConstraintLayout</code>s. Add the second screen with <b>New → Activity → Empty Views Activity</b>.', {'bottom': True})]},
 {'id': 'singleton', 'eyebrow': '01 · THE SINGLETON', 'title': 'One object, three parts', 'body': [
  ('split', [('code', '''public class SharedPrefManager {
    private static SharedPrefManager instance = null;

    private SharedPrefManager(Context context) { … }

    public static synchronized SharedPrefManager
            getInstance(Context context) {
        if (instance == null) {
            instance = new SharedPrefManager(context);
        }
        return instance;
    }
}''', {'size': 21})], [
    ('pts', ['A <b>static field</b> holds the object. It belongs to the class, so there is one for the whole app.',
             'The constructor is <b>private</b>: <code>new SharedPrefManager(…)</code> outside the class doesn\'t compile.',
             '<b>getInstance</b> creates it on the first call and returns the same one after: <b>lazy initialization</b>.'])], {'w': 900}),
  ('small', '<code>synchronized</code> lets one thread at a time run getInstance, so two threads can\'t both see null and create two objects.', {'bottom': True})]},
 {'id': 'prefs', 'eyebrow': '02 · SHARED PREFERENCES', 'title': 'Key–value pairs in a small XML file', 'body': [
  ('split', [
    ('code', 'context.getSharedPreferences(name, Context.MODE_PRIVATE)'),
    ('code', '/data/data/<package>/shared_prefs/<name>.xml', {'lang': 'text'}),
    ('body', 'Like a <code>HashMap</code> that survives closing the app. Keys are Strings; values can be <code>String</code>, <code>int</code>, <code>long</code>, <code>float</code>, <code>boolean</code> or <code>Set&lt;String&gt;</code>.')], [
    ('defs', [('Read with a default', '<code>getInt("save_count", 0)</code> returns 0 if the key was never saved.'),
              ('Write through an Editor', '<code>edit()</code>, one or more <code>put…</code> calls, then save them all at once.')]),
    ('code', 'sharedPreferences.edit()\n        .putString("username", "ahmad")\n        .putInt("save_count", 3)\n        .apply();', {'size': 22})], {'w': 900})]},
 {'id': 'apply', 'eyebrow': '02 · SHARED PREFERENCES', 'title': 'apply() or commit()?', 'body': [
  ('table', ['Method', 'Saves', 'Returns'], [
    {'cells': ['<code>apply()</code>', 'Updates the values in memory at once, writes the file in the background', 'Nothing']},
    ['<code>commit()</code>', 'Writes the file <b>now</b>, and waits until it is done', '<code>true</code> if it worked']], {'widths': [20, 56], 'size': 28}),
  ('body', 'Reads see the new values immediately with both. Prefer <code>apply()</code>: <code>commit()</code> makes the screen wait for the disk.'),
  ('table', ['', 'Shared preferences', 'SQLite (Exp 4)'], [
    ['Holds', 'A few single values', 'Many rows of the same shape'],
    ['Example', 'Last username, a setting, a counter', 'A list of customers'],
    ['Look up by', 'Key', 'Any WHERE condition']], {'widths': [18, 41], 'size': 25})]},
 {'id': 'manager', 'eyebrow': '03 · SHAREDPREFMANAGER', 'title': 'Constants, one file, one method per type', 'body': [
  ('split', [('code', '''public static final String KEY_USERNAME = "username";
…
private final SharedPreferences sharedPreferences;

private SharedPrefManager(Context context) {
    sharedPreferences = context.getSharedPreferences(
            SHARED_PREF_NAME, Context.MODE_PRIVATE);
}

public void writeString(String key, String value) {
    sharedPreferences.edit().putString(key, value).apply();
}
public String readString(String key, String defaultValue) {
    return sharedPreferences.getString(key, defaultValue);
}
public void remove(String key) {
    sharedPreferences.edit().remove(key).apply();
}''', {'size': 19})], [
    ('pts', ['<b>KEY_… constants</b>: typing <code>KEY_USERNAM</code> doesn\'t compile; typing <code>"usernam"</code> quietly reads nothing.',
             'The constructor opens the file <b>once</b> and keeps it in a field.',
             'Each write opens a new Editor and calls <code>apply()</code>. Each read passes the key and default straight through.',
             '<b>remove</b> deletes a key; reading it returns the default again.'])], {'w': 1000})]},
 {'id': 'constraints', 'eyebrow': '04 · THE LAYOUTS', 'title': 'ConstraintLayout attaches each side', 'body': [
  ('table', ['Attribute', 'Meaning'], [
    ['<code>app:layout_constraintTop_toTopOf="parent"</code>', 'My top edge is at the top of the screen'],
    ['<code>app:layout_constraintTop_toBottomOf="@id/editText_username"</code>', 'My top edge is just below the username field'],
    ['<code>…Start_toStartOf="parent"</code> and <code>…End_toEndOf="parent"</code>', 'My left and right edges are at the screen\'s edges'],
    ['<code>android:layout_width="0dp"</code>', '“Match constraints”: stretch between the two sides I\'m attached to']], {'widths': [56], 'size': 24}),
  ('body', 'Margins set the gap. Every view needs a horizontal <b>and</b> a vertical constraint, or it jumps to the top-left corner at run time. Each view here is constrained below the previous one. <code>inputType="textPassword"</code> hides the password as dots.', {'bottom': True})]},
 {'id': 'main', 'eyebrow': '05 · THE SCREENS', 'title': 'Fill the form, then save one value of each type', 'body': [
  ('split', [('code', '''SharedPrefManager sharedPrefManager = SharedPrefManager.getInstance(this);
usernameEditText.setText(
        sharedPrefManager.readString(SharedPrefManager.KEY_USERNAME, ""));

// Save
sharedPrefManager.writeString(SharedPrefManager.KEY_USERNAME, username);
sharedPrefManager.writeBoolean(
        SharedPrefManager.KEY_REMEMBER_PASSWORD, rememberPassword);
if (rememberPassword) {
    sharedPrefManager.writeString(SharedPrefManager.KEY_PASSWORD, password);
} else {
    sharedPrefManager.remove(SharedPrefManager.KEY_PASSWORD);
}
int count = sharedPrefManager.readInt(SharedPrefManager.KEY_SAVE_COUNT, 0);
sharedPrefManager.writeInt(SharedPrefManager.KEY_SAVE_COUNT, count + 1);''', {'size': 19})], [
    ('defs', [('String', 'The username. Empty? “Please enter a username” and nothing is saved.'),
              ('boolean', 'The checkbox. Unticked, <code>remove</code> really forgets the password.'),
              ('int', 'A preference can\'t add one to itself: read, add one, write back.'),
              ('SecondActivity', '<code>getInstance(this)</code> returns the <b>same object</b>. Back just calls <code>finish()</code>.')])], {'w': 1060})]},
 {'id': 'file', 'eyebrow': '06 · RUN AND CHECK', 'title': 'Look inside the file', 'body': [
  ('split', [
    ('code', '<map>\n    <boolean name="remember_password" value="true" />\n    <string name="password">secret123</string>\n    <int name="save_count" value="2" />\n    <string name="username">ahmad</string>\n</map>', {'lang': 'xml', 'size': 22}),
    ('small', '<b>Device Explorer</b> → <code>/data/data/edu.birzeit.encs5150.exp6/shared_prefs/exp6_prefs.xml</code>')], [
    ('cards', [{'tag': 'NEVER STORE PASSWORDS', 'color': 'red', 'title': 'It is plain text', 'body': ['Anyone with a rooted phone, a backup or a debug build can read it. The lab saves one only to show you that.',
      'A real app sends the password to the server once, and stores the <b>token</b> it gets back.']}])], {'w': 900})]},
 {'id': 'run', 'eyebrow': '06 · RUN AND CHECK', 'title': 'What you should see', 'body': [
  ('table', ['Do this', 'You should see'], [
    ['Save with no username', '“Please enter a username”, nothing saved'],
    ['Fill in, tick Remember, Save', 'A Toast: “Saved”'],
    ['Second screen → Load', 'Username, password and “Saved: 1 times”. Save again, the counter goes up.'],
    ['Back', 'The form, with everything still typed in'],
    ['Close the app completely, reopen', 'Username, password and the ticked box are filled in'],
    ['Untick, Save, restart', 'The username stays; the password is empty and Load shows “(not saved)”']], {'widths': [38], 'size': 25})]},
 {'id': 'manual', 'eyebrow': '07 · DIFFERENCES FROM THE MANUAL', 'title': 'What the guide changes', 'body': [
  ('table', ['Manual', 'This guide', 'Why'], [
    ['<code>static</code> SharedPreferences, one long-lived Editor', 'Only the instance is static; a new Editor per write', 'Everything else belongs to the one object'],
    ['<code>commit()</code>', '<code>apply()</code>', 'commit freezes the app until the disk is done'],
    ['<code>"userName"</code> typed in each Activity', '<code>KEY_…</code> constants', 'A misspelt key silently reads the default'],
    ['Only two strings', 'Plus an int, a boolean and <code>remove</code>; the form is filled on launch', 'The objectives promised them'],
    ['<code>MODE_WORLD_READABLE</code> / <code>WRITABLE</code>', '<code>MODE_PRIVATE</code> only', '<code>SecurityException</code> since Android 7'],
    ['Back starts a new MainActivity', '<code>finish()</code>', 'Kept the typed text and the Back button'],
    ['No <code>synchronized</code>', '<code>synchronized</code>', 'Two threads can\'t create two instances']], {'widths': [32, 34], 'size': 22})]},
 {'id': 'problems', 'eyebrow': '08 · COMMON PROBLEMS', 'title': "If it doesn't work", 'body': [
  ('table', ['Symptom', 'Cause and fix'], [
    ['<code>SharedPrefManager() has private access</code>', 'Use <code>SharedPrefManager.getInstance(this)</code>, not <code>new</code>.'],
    ['Load shows “(not saved)” after saving', 'The key is spelled differently. Use the <code>KEY_…</code> constants.'],
    ['Values gone after reinstalling', 'Expected: uninstalling deletes the private folder.'],
    ['The password is still filled in after unticking', 'Save wasn\'t pressed, or <code>remove</code> is missing from the else branch.'],
    ['<code>SecurityException: MODE_WORLD_READABLE</code>', 'Use <code>Context.MODE_PRIVATE</code>.'],
    ['<code>ActivityNotFoundException</code> for SecondActivity', 'It isn\'t in the manifest. Create it with New → Activity.'],
    ['A view jumps to the top-left corner', 'It is missing a constraint.']], {'widths': [44], 'size': 23})]},
 {'id': 'takeaways', 'kind': 'takeaways', 'items': [
   'A singleton is a static field, a private constructor and a synchronized getInstance.',
   'Read preferences with a default; write through an Editor and apply().',
   'Keep keys as constants, and use MODE_PRIVATE only.',
   'The file is plain text: never store a password in it.']},
]
