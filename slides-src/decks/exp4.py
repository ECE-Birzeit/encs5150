TITLE = "SQLite Database"
SLIDES = [
 {'id': 'cover', 'kind': 'cover', 'eyebrow': 'ENCS5150 · EXP 4', 'title': 'SQLite Database',
  'lead': 'The Exp 2 Customer List, now saved in an SQLite database that survives closing the app, with a confirmation dialog before a customer is deleted.'},
 {'id': 'app', 'eyebrow': 'THE LAB APP', 'title': 'Same screens, data that survives', 'body': [
  ('cards', [
    {'tag': 'EXP 2', 'color': 'soft', 'title': 'An ArrayList in memory', 'body': 'The customers were gone as soon as Android killed the app.'},
    {'tag': 'EXP 4', 'color': 'green', 'title': 'An SQLite database', 'body': 'Saved in the app\'s private storage. They survive closing the app and rebooting the phone.'},
    {'tag': 'NEW', 'color': 'blue', 'title': 'Long-press to delete', 'body': 'An <b>AlertDialog</b> asks “Delete customer?” first.'}]),
  ('body', 'Copy the <code>Exp2CustomerList</code> folder to <code>Exp4CustomerDatabase</code> and open the copy. The layouts stay exactly as they are; <code>Customer</code> loses its static list.', {'bottom': True})]},
 {'id': 'sqlite', 'eyebrow': '01 · SQLITE ON ANDROID', 'title': 'A database is one private file', 'body': [
  ('code', '/data/data/<package>/databases/EXP4', {'lang': 'text'}),
  ('defs', [('Built in, no server', 'SQLite is a small SQL engine on every Android device.'),
            ('Private to your app', 'Other apps and the user can\'t read that folder. Uninstalling, or <b>Clear storage</b>, deletes it.'),
            ('Schema in constants', 'The <code>CREATE TABLE</code> statement is the schema. Table and column names live in constants at the top of the helper, so a typo is a compile error, not a crash.')])]},
 {'id': 'helper', 'eyebrow': '02 · SQLITEOPENHELPER', 'title': 'The helper decides what the file needs', 'body': [
  ('raw', '<div style="display:flex; flex-direction:column; align-items:center; gap:16px"><div class="node node-dark" style="width:720px"><p>getWritableDatabase()</p><p class="mono">Is there a file? Which version?</p></div></div>'),
  ('cards', [
    {'tag': 'NO FILE YET', 'color': 'green', 'title': 'onCreate(db)', 'body': 'Run <code>CREATE TABLE</code>. Once in the app\'s life, not on every launch.'},
    {'tag': 'OLDER VERSION', 'color': 'orange', 'title': 'onUpgrade(db, old, new)', 'body': 'The lab drops the table and recreates it. A real app would <code>ALTER TABLE</code> to keep the data.'},
    {'tag': 'SAME VERSION', 'color': 'soft', 'title': 'Just open it', 'body': 'Almost every call. Nothing happens in the constructor itself.'}])]},
 {'id': 'schema', 'eyebrow': '02 · SQLITEOPENHELPER', 'title': 'DataBaseHelper: name, version, table', 'body': [
  ('code', '''private static final String DATABASE_NAME = "EXP4";
private static final int DATABASE_VERSION = 1;

public DataBaseHelper(Context context) {
    super(context, DATABASE_NAME, null, DATABASE_VERSION);
}

@Override
public void onCreate(SQLiteDatabase sqLiteDatabase) {
    sqLiteDatabase.execSQL("CREATE TABLE " + TABLE_CUSTOMER + " ("
            + COLUMN_ID + " INTEGER PRIMARY KEY, "
            + COLUMN_NAME + " TEXT NOT NULL, "
            + COLUMN_PHONE + " TEXT NOT NULL, "
            + COLUMN_GENDER + " TEXT NOT NULL)");
}''', {'size': 21}),
  ('small', '<code>INTEGER PRIMARY KEY</code>: no two customers share an Id. <code>NOT NULL</code>: the database itself rejects a missing value. Activities just call <code>new DataBaseHelper(this)</code>.')]},
 {'id': 'ops', 'eyebrow': '03 · WRITING AND READING', 'title': 'Four methods do the work', 'body': [
  ('table', ['Operation', 'Method', 'Returns'], [
    ['Insert a row', '<code>insert(table, null, contentValues)</code>', 'The new row\'s id, or <b>−1</b> if it failed'],
    ['Read rows', '<code>query(table, columns, selection, args, groupBy, having, orderBy)</code>', 'A <code>Cursor</code>'],
    ['Delete rows', '<code>delete(table, whereClause, whereArgs)</code>', 'How many rows were deleted'],
    ['Any other SQL', '<code>execSQL(sql)</code> / <code>rawQuery(sql, args)</code>', 'Nothing / a Cursor']], {'widths': [17, 53], 'size': 25}),
  ('split', [('code', '''ContentValues contentValues = new ContentValues();
contentValues.put(COLUMN_ID, customer.getCustomerId());
contentValues.put(COLUMN_NAME, customer.getName());
…
return sqLiteDatabase.insert(TABLE_CUSTOMER, null,
        contentValues) != -1;''', {'size': 20})], [
    ('body', 'A <b>ContentValues</b> maps column names to values. <code>insert</code> never throws: a duplicate Id just returns −1, so the helper returns <code>false</code> and the form can report it.')], {'w': 960})]},
 {'id': 'cursor', 'eyebrow': '03 · WRITING AND READING', 'title': 'A Cursor reads one row at a time', 'body': [
  ('split', [('code', '''try (Cursor cursor = sqLiteDatabase.query(TABLE_CUSTOMER,
        null, null, null, null, null, COLUMN_ID)) {
    int idIndex = cursor.getColumnIndexOrThrow(COLUMN_ID);
    int nameIndex = cursor.getColumnIndexOrThrow(COLUMN_NAME);
    …
    while (cursor.moveToNext()) {
        customers.add(new Customer(
                cursor.getLong(idIndex),
                cursor.getString(nameIndex), …));
    }
}
return customers;''', {'size': 20})], [
    ('pts', ['<code>SELECT * FROM CUSTOMER ORDER BY ID</code>: null columns means all, then no WHERE, GROUP BY or HAVING.',
             'The cursor starts <b>before</b> the first row. <code>moveToNext()</code> returns false when none are left.',
             'Columns are looked up <b>by name</b>, not by position.',
             '<code>try (…)</code> closes the cursor, even after an exception.'])], {'w': 1000}),
  ('small', 'getAllCustomers returns a <code>List&lt;Customer&gt;</code>, so the Activities never touch a cursor.', {'bottom': True})]},
 {'id': 'delete', 'eyebrow': '03 · WRITING AND READING', 'title': 'Delete with a ? placeholder', 'body': [
  ('code', 'sqLiteDatabase.delete(TABLE_CUSTOMER, COLUMN_ID + " = ?",\n        new String[]{String.valueOf(customerId)});'),
  ('body', 'Each <code>?</code> is replaced by the next value from the array, so the value can never change the SQL.'),
  ('body', 'Never glue user input into SQL with <code>+</code>: input such as <code>1 OR 1=1</code> would change the meaning of the query. This is called <b>SQL injection</b>.')]},
 {'id': 'activities', 'eyebrow': '04 · THE ACTIVITIES', 'title': 'What changed from Exp 2', 'body': [
  ('cards', [
    {'tag': 'ADDCUSTOMERACTIVITY', 'color': 'blue', 'title': 'Insert, and report a duplicate', 'blocks': [('code', 'if (!dataBaseHelper.insertCustomer(newCustomer)) {\n    idEditText.setError(\n        "A customer with this Id already exists");\n    return;\n}', {'size': 19})],
     'body': 'One helper is created in <code>onCreate</code> and closed in <code>onDestroy</code>.'},
    {'tag': 'MAINACTIVITY', 'color': 'green', 'title': 'Read in onResume', 'body': ['<code>showCustomers()</code> holds the old onResume code, but reads <code>dataBaseHelper.getAllCustomers()</code>.',
      'Two places call it: <code>onResume</code>, and the dialog after a delete.', 'A long-click listener on each customer\'s TextView opens the dialog.']}])]},
 {'id': 'dialog', 'eyebrow': '04 · THE ACTIVITIES', 'title': 'Ask before deleting', 'body': [
  ('split', [('code', '''new AlertDialog.Builder(this)
        .setTitle("Delete customer?")
        .setMessage("Delete " + customer.getName()
                + " (Id " + customer.getCustomerId() + ")?")
        .setPositiveButton("Delete", (dialog, which) -> {
            dataBaseHelper.deleteCustomer(customer.getCustomerId());
            showCustomers();
        })
        .setNegativeButton("Cancel", null)
        .show();''', {'size': 20})], [
    ('pts', ['Only <b>Delete</b> has a listener. <b>Cancel</b>, tapping outside or Back just closes it.',
             '<code>onLongClick</code> returns <code>true</code>: the long press was handled, so it isn\'t also a click.',
             'A deleted row can\'t come back, and a long press is easy to trigger. Name the item in the message.'])], {'w': 1000})]},
 {'id': 'run', 'eyebrow': '05 · RUN AND CHECK', 'title': 'What you should see', 'body': [
  ('table', ['Do this', 'You should see'], [
    ['Add customers in any order', 'The list, sorted by Id'],
    ['Add a second customer with the same Id', '“A customer with this Id already exists”; the form stays open'],
    ['Swipe the app away, or press Stop, and reopen', 'The customers are still there'],
    ['Long-press a customer', '“Delete customer?” with their name. Cancel keeps, Delete removes.'],
    ['<b>App Inspection → Database Inspector</b>', '<code>EXP4</code> → <code>CUSTOMER</code> with every row. Run your own SQL in a query tab.']], {'widths': [42], 'size': 25})]},
 {'id': 'manual', 'eyebrow': '06 · DIFFERENCES FROM THE MANUAL', 'title': 'What the guide fixes', 'body': [
  ('table', ['Manual', 'This guide', 'Why'], [
    ['<code>ID LONG PRIMARY KEY</code>', '<code>INTEGER PRIMARY KEY</code>', 'SQLite has no LONG; INTEGER already holds 8 bytes and becomes the row id'],
    ['<code>insert</code> result ignored', 'Checked, error on the Id field', 'A duplicate Id was silently lost'],
    ['Cursor never closed, <code>getString(0)</code>', '<code>try (…)</code>, <code>getColumnIndexOrThrow</code>', 'Leaked a cursor every onResume; positions break when columns change'],
    ['<code>"DB_NAME_EXP4"</code> in one Activity, <code>"EXP4"</code> in the other', 'Name and version once, in the helper', 'Two files: every customer saved, none shown'],
    ['Empty <code>onUpgrade</code>', 'Drop and recreate', 'A bumped version changed nothing, then crashed'],
    ['No dialog', 'AlertDialog before delete', 'An objective the manual never built']], {'widths': [32, 30], 'size': 22})]},
 {'id': 'problems', 'eyebrow': '07 · COMMON PROBLEMS', 'title': "If it doesn't work", 'body': [
  ('table', ['Symptom', 'Cause and fix'], [
    ['<code>no such table</code> / <code>has no column named …</code>', 'onCreate changed after the file existed. Uninstall or Clear storage, or bump <code>DATABASE_VERSION</code>.'],
    ['<code>Can\'t downgrade database from version 2 to 1</code>', 'The installed file is newer. Uninstall, or set the version back.'],
    ['The form closes, the customer is missing', '<code>insert</code> returned −1. Logcat: <code>UNIQUE constraint failed</code>.'],
    ['The list doesn\'t update', 'It is read in onCreate instead of onResume.'],
    ['Customers appear twice', '<code>removeAllViews()</code> is missing in showCustomers.'],
    ['<code>CursorIndexOutOfBoundsException: Index -1</code>', 'A get call before <code>moveToNext()</code>.'],
    ['<code>cannot find symbol: customersArrayList</code>', 'Replace both Activities as in Steps 4 and 5.']], {'widths': [44], 'size': 23})]},
 {'id': 'takeaways', 'kind': 'takeaways', 'items': [
   'SQLiteOpenHelper calls onCreate once per install, and onUpgrade when the version goes up.',
   'insert returns −1 instead of throwing: check it.',
   'Close every cursor with try (…), and read columns by name.',
   'Put user input in ? arguments, never into the SQL string.']},
]
