TITLE = "Android Layouts"

def row(label, w):
    return f'<div class="n g">LinearLayout <i>horizontal</i></div><div class="kids"><div class="n">TextView <i>“{label}”</i></div><div class="n">{w}</div></div>'

TREE = ('<div class="tree"><div class="n g">LinearLayout <i>vertical · main</i></div><div class="kids">'
        '<div class="n">TextView <i>“Customer Info”</i></div>'
        '<div style="display:grid; grid-template-columns:1fr 1fr; gap:8px 24px">'
        + ''.join(f'<div style="display:flex; flex-direction:column; gap:8px">{row(l, w)}</div>' for l, w in
                  [('Id', 'EditText'), ('Name', 'EditText'), ('Phone', 'EditText'), ('Gender', 'Spinner')]) +
        '</div><div class="n">Button <i>“Add Customer”</i></div></div></div>')

STACK = '''<div style="display:flex; gap:40px; align-items:flex-end">
<div style="display:flex; flex-direction:column; gap:8px; width:330px"><div class="node node-dark">MainActivity</div><p class="small" style="text-align:center">The app starts</p></div>
<p class="cb" style="position:static; padding-bottom:70px">startActivity →</p>
<div style="display:flex; flex-direction:column; gap:8px; width:330px"><div class="node node-blue">AddCustomerActivity</div><div class="node node-dark">MainActivity</div><p class="small" style="text-align:center">The form is on top</p></div>
<p class="cb" style="position:static; padding-bottom:70px">finish() →</p>
<div style="display:flex; flex-direction:column; gap:8px; width:330px"><div class="node node-dark">MainActivity</div><p class="small" style="text-align:center"><b>onResume()</b> rebuilds the list</p></div>
</div>'''

SLIDES = [
 {'id': 'cover', 'kind': 'cover', 'eyebrow': 'ENCS5150 · EXP 2', 'title': 'Android Layouts',
  'lead': 'A Customer List app with two screens: a form written in XML, a list built in Java code, and an Intent that moves between them.'},
 {'id': 'app', 'eyebrow': 'THE LAB APP', 'title': 'Two screens, each built a different way', 'body': [
  ('cards', [
    {'tag': 'MAINACTIVITY · JAVA CODE', 'color': 'green', 'title': 'The list', 'body': ['An <b>Add Customer</b> button above a scrollable list of every customer added so far.', 'Its whole layout is built <b>in Java</b>, with no XML file.']},
    {'tag': 'ADDCUSTOMERACTIVITY · XML', 'color': 'blue', 'title': 'The form', 'body': ['<b>Id</b>, <b>Name</b>, <b>Phone</b>, a <b>Gender</b> spinner and an <b>Add Customer</b> button.', 'Its layout is written <b>in XML</b>.']}]),
  ('body', 'Tapping <b>Add Customer</b> opens the form with an <b>Intent</b>. Submitting it adds the customer and returns to the list, which now shows the new entry.', {'bottom': True})]},
 {'id': 'views', 'eyebrow': '01 · VIEWS AND VIEWGROUPS', 'title': 'Every screen is a tree of View objects', 'body': [
  ('split', [('raw', TREE)], [
    ('defs', [('Widgets', 'One UI element each: <code>TextView</code>, <code>EditText</code>, <code>Button</code>, <code>Spinner</code>. They extend <code>View</code>.'),
              ('Layouts', 'Containers that position their children. They extend <code>ViewGroup</code>, which extends <code>View</code>, so layouts nest inside layouts.'),
              ('This is the form', 'The add-customer screen you write in XML.')])], {'w': 900, 'align': 'center'})]},
 {'id': 'layouts', 'eyebrow': '01 · VIEWS AND VIEWGROUPS', 'title': 'Four common layouts', 'body': [
  ('table', ['Layout', 'Arranges its children…'], [
    {'cells': ['<code>LinearLayout</code>', 'in a single row (<code>horizontal</code>) or column (<code>vertical</code>). Used in this lab.']},
    ['<code>ConstraintLayout</code>', 'by constraints relative to each other and to the parent. The template default, best for complex screens.'],
    ['<code>FrameLayout</code>', 'stacked on top of each other, usually holding one child'],
    {'cells': ['<code>ScrollView</code>', 'in a scrollable area. It has exactly <b>one</b> child, usually a <code>LinearLayout</code>. Used in this lab.']}], {'widths': [30], 'size': 27}),
  ('body', '<b>Keep the tree shallow.</b> Each nested layout costs time to measure and draw. This lab nests LinearLayouts because they are easy to understand; real apps often use one ConstraintLayout instead.', {'bottom': True})]},
 {'id': 'form', 'eyebrow': '02 · THE FORM IN XML', 'title': 'One horizontal row per field', 'body': [
  ('split', [
    ('code', '<LinearLayout\n    android:orientation="horizontal" …>\n\n    <TextView\n        android:layout_width="80dp"\n        android:text="Id" … />\n\n    <EditText\n        android:id="@+id/editText_Id"\n        android:layout_width="0dp"\n        android:layout_weight="1"\n        android:inputType="number"\n        android:maxLength="9" … />\n</LinearLayout>', {'lang': 'xml', 'size': 21})], [
    ('pts', ['The label is a fixed <code>80dp</code>, so all the fields line up.',
             '<code>0dp</code> plus <code>layout_weight="1"</code>: fill whatever width is left.',
             '<code>inputType</code> picks the keyboard: <code>number</code> is a digits-only keypad, <code>phone</code> a dial pad. <code>maxLength="9"</code> keeps the Id parseable as a <code>long</code>.',
             'The spinner has no items in XML. Java adds them.'])], {'w': 760})]},
 {'id': 'form-code', 'eyebrow': '02 · THE FORM IN XML', 'title': 'The form code: fill the spinner, check, save, close', 'body': [
  ('split', [
    ('code', '''String[] options = {"Male", "Female"};
ArrayAdapter<String> genderAdapter = new ArrayAdapter<>(this,
        android.R.layout.simple_spinner_item, options);
genderAdapter.setDropDownViewResource(
        android.R.layout.simple_spinner_dropdown_item);
genderSpinner.setAdapter(genderAdapter);

// in onClick
if (name.isEmpty()) {
    nameEditText.setError("Name is required");
    valid = false;
}
…
if (!valid) return;
Customer.customersArrayList.add(new Customer(id, name, phone, gender));
finish();''', {'size': 20})], [
    ('pts', ['<b>ArrayAdapter</b> turns the array into one row per option.',
             '<b>setError</b> marks every empty field with a red icon and a message.',
             '<b>return</b> stops before saving if anything is missing.',
             '<b>finish()</b> closes the form. No new Intent back: MainActivity is still underneath.'])], {'w': 1020})]},
 {'id': 'code-layout', 'eyebrow': '03 · THE LIST IN CODE', 'title': 'MainActivity builds its views with new', 'body': [
  ('split', [
    ('code', '''LinearLayout rootLinearLayout = new LinearLayout(this);
rootLinearLayout.setOrientation(LinearLayout.VERTICAL);

Button addButton = new Button(this);
addButton.setText("Add Customer");
addButton.setLayoutParams(new LinearLayout.LayoutParams(
        ViewGroup.LayoutParams.WRAP_CONTENT,
        ViewGroup.LayoutParams.WRAP_CONTENT));

ScrollView scrollView = new ScrollView(this);
customersLinearLayout = new LinearLayout(this);

rootLinearLayout.addView(addButton);
scrollView.addView(customersLinearLayout);
rootLinearLayout.addView(scrollView);
setContentView(rootLinearLayout);''', {'size': 20})], [
    ('raw', '<div class="tree"><div class="n g">LinearLayout <i>root</i></div><div class="kids"><div class="n">Button <i>“Add Customer”</i></div><div class="n g">ScrollView</div><div class="kids"><div class="n g">LinearLayout <i>customers</i></div><div class="kids"><div class="n">TextView <i>one per customer</i></div></div></div></div></div>'),
    ('body', '<code>LayoutParams</code> is the code version of <code>layout_width</code> and <code>layout_height</code>.')], {'w': 1000})]},
 {'id': 'template', 'eyebrow': '03 · THE LIST IN CODE', 'title': 'Remove the template lines', 'body': [
  ('code', 'EdgeToEdge.enable(this);\nsetContentView(R.layout.activity_main);\nViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main), …);', {'style': 'border:4px solid #C62828'}),
  ('body', '<code>R.id.main</code> exists only inside <code>activity_main.xml</code>, which this screen no longer loads. <code>findViewById</code> returns <code>null</code> and the app crashes on launch.'),
  ('body', 'The lab attaches the same kind of insets listener to <code>rootLinearLayout</code> instead. It is still needed, because Android 15 and later always draw apps behind the status bar.')]},
 {'id': 'intent', 'eyebrow': '04 · INTENTS AND THE BACK STACK', 'title': 'startActivity pushes, finish pops', 'body': [
  ('code', 'startActivity(new Intent(MainActivity.this, AddCustomerActivity.class));'),
  ('raw', STACK),
  ('body', '<b>onResume</b> runs on first launch <i>and</i> every time the user comes back. It calls <code>removeAllViews()</code>, then adds one TextView per customer. Filled in onCreate, new customers would never appear.', {'bottom': True})]},
 {'id': 'manual', 'eyebrow': '04 · INTENTS AND THE BACK STACK', 'title': 'Different from the PDF manual', 'body': [
  ('cards', [
    {'tag': 'THE MANUAL', 'color': 'soft', 'title': 'Start a new MainActivity', 'body': ['The form started a <b>new</b> MainActivity and finished the old one.', 'That breaks Back: you had to press it once for every customer added, and the screen is rebuilt for nothing.']},
    {'tag': 'THIS GUIDE', 'color': 'green', 'title': 'finish() and onResume()', 'body': ['The form just calls <code>finish()</code>. MainActivity comes back and rebuilds its list in <code>onResume()</code>.', 'Back on the main screen exits the app in one press.']}])]},
 {'id': 'run', 'eyebrow': '05 · RUN AND CHECK', 'title': 'What you should see', 'body': [
  ('table', ['Do this', 'You should see'], [
    ['Start the app', 'An <b>Add Customer</b> button and “No customers yet.”'],
    ['Tap Add Customer, then Back', 'The form opens; Back returns without adding anything'],
    ['Tap Add Customer on the empty form', 'Errors on <b>Id</b>, <b>Name</b> and <b>Phone</b>; the form stays open'],
    ['Fill everything in and tap Add Customer', 'Back on the list, with the new customer'],
    ['Add several customers', 'The list scrolls; the button stays at the top'],
    ['Back on the main screen', 'The app exits in one press']], {'widths': [42], 'size': 25})]},
 {'id': 'problems', 'eyebrow': '06 · COMMON PROBLEMS', 'title': "If it doesn't work", 'body': [
  ('table', ['Symptom', 'Cause and fix'], [
    ['Crash at <code>setOnApplyWindowInsetsListener</code> in MainActivity', 'The template\'s <code>findViewById(R.id.main)</code> line is still there. Remove it.'],
    ['<code>ActivityNotFoundException</code>', 'AddCustomerActivity is missing from the manifest. Create Activities with the wizard.'],
    ['<code>TextAppearance_AppCompat_…</code> not found', 'Write <code>androidx.appcompat.R.style.…</code>, not <code>R.style.…</code>'],
    ['New customers don\'t appear', 'The list is filled in onCreate instead of onResume.'],
    ['Customers appear twice', '<code>removeAllViews()</code> is missing at the start of onResume.'],
    ['<code>ScrollView can host only one direct child</code>', 'Add views to <code>customersLinearLayout</code>, not to the ScrollView.'],
    ['All customers disappear after a while', 'Expected: the list lives in memory. Exp 4 stores it in SQLite.']], {'widths': [42], 'size': 23})]},
 {'id': 'takeaways', 'kind': 'takeaways', 'items': [
   'A screen is a tree: widgets inside layouts, and layouts inside layouts.',
   'XML for a screen you know in advance, Java code for content known only at run time.',
   'An explicit Intent opens another Activity; finish() returns to the one underneath.',
   'Refresh the screen in onResume, after clearing it with removeAllViews().']},
]
