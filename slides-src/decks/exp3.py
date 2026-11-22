TITLE = "Using Intents and Notifications"
PHONE = ('<div class="phone">' + ''.join(f'<p class="btn" style="flex:none; padding:14px 0">{b}</p>' for b in
         ['Dial', 'Send Email', 'Open Maps', 'Show Notification', 'Show Toast']) +
         '<div style="flex:1"></div><p style="align-self:center; background:#3C3C3C; color:#fff; font-size:17px; padding:10px 18px; border-radius:20px">This is my toast message</p></div>')

SLIDES = [
 {'id': 'cover', 'kind': 'cover', 'eyebrow': 'ENCS5150 · EXP 3', 'title': 'Using Intents and Notifications',
  'lead': 'One screen, five buttons: three hand work to other apps with implicit Intents, and two tell the user something with a Toast and a notification.'},
 {'id': 'app', 'eyebrow': 'THE LAB APP', 'title': 'Five buttons, five jobs', 'body': [
  ('raw', '<div class="split-phone">' + PHONE + '<div class="pts" style="gap:30px; flex:1">'
   '<div><h3>Dial · Send Email · Open Maps</h3><p class="body">Implicit Intents: the phone dialer, an email app and a map app do the work.</p></div>'
   '<div><h3>Show Notification</h3><p class="body">An icon in the status bar, with a title and body in the drawer. Tapping it reopens the app.</p></div>'
   '<div><h3>Show Toast</h3><p class="body">A short message that pops up and fades away by itself.</p></div>'
   '<div><h3>Prepare the emulator</h3><p class="body">Use a <b>Google Play</b> image, so Gmail is there, and install <b>Google Maps</b> from the Play Store.</p></div></div></div>')]},
 {'id': 'fields', 'eyebrow': '01 · INTENTS', 'title': 'An Intent describes an operation you want performed', 'body': [
  ('table', ['Field', 'Meaning', 'Example'], [
    ['<b>Action</b>', 'What to do', '<code>ACTION_DIAL</code>, <code>ACTION_VIEW</code>, <code>ACTION_SENDTO</code>'],
    ['<b>Data</b>', 'What to do it on, as a URI', '<code>tel:+97022982000</code>, <code>geo:31.959,35.182</code>, <code>mailto:</code>'],
    ['<b>Category</b>', 'Which component may handle it', '<code>CATEGORY_LAUNCHER</code>'],
    ['<b>Component</b>', 'The exact class, when you know it', '<code>AddCustomerActivity.class</code>'],
    ['<b>Extras</b>', 'Additional key–value data', '<code>EXTRA_SUBJECT</code> → <code>"My Subject"</code>']], {'widths': [18, 34], 'size': 25}),
  ('code', 'Intent intent = new Intent(Intent.ACTION_DIAL, Uri.parse("tel:+97022982000"));\n// is the same as\nintent.setAction(Intent.ACTION_DIAL);\nintent.setData(Uri.parse("tel:+97022982000"));', {'size': 22})]},
 {'id': 'implicit', 'eyebrow': '01 · INTENTS', 'title': 'Explicit names the class, implicit names the job', 'body': [
  ('cards', [
    {'tag': 'EXPLICIT · EXP 2', 'color': 'soft', 'title': 'Start this component', 'blocks': [('code', 'new Intent(this, AddCustomerActivity.class)', {'size': 21})], 'body': 'Inside your own app, where you know the class name.'},
    {'tag': 'IMPLICIT · THIS LAB', 'color': 'blue', 'title': 'Do this, whoever can', 'blocks': [('code', 'new Intent(Intent.ACTION_VIEW, geoUri)', {'size': 21})], 'body': 'Any installed app that can show a map may answer.'}]),
  ('body', '<b>Intent resolution:</b> Android compares the action, data and category with the <b>intent filters</b> other apps declare. One match starts; several show a chooser; <b>none</b> throws <code>ActivityNotFoundException</code>, which crashes an app that doesn\'t catch it.', {'bottom': True})]},
 {'id': 'three', 'eyebrow': '02 · THE THREE INTENTS', 'title': 'Dial, email and maps', 'body': [
  ('table', ['Button', 'Intent', 'Notes'], [
    ['<b>Dial</b>', '<code>ACTION_DIAL</code> + <code>tel:+97022982000</code>', 'Opens the dialer with the number typed in. The user presses call, so no permission is needed. <code>ACTION_CALL</code> would need <code>CALL_PHONE</code>.'],
    ['<b>Send Email</b>', '<code>ACTION_SENDTO</code> + <code>mailto:</code>', '<code>mailto:</code> matches <b>only email apps</b>. Extras fill in recipients, subject and body.'],
    ['<b>Open Maps</b>', '<code>ACTION_VIEW</code> + <code>geo:31.9590,35.1820?q=Birzeit+University</code>', '<code>geo:</code> centres the map; <code>?q=</code> searches and drops a pin.']], {'widths': [15, 37], 'size': 25}),
  ('code', 'gmailIntent.putExtra(Intent.EXTRA_EMAIL, new String[]{"your.email@example.com"});', {'size': 22}),
  ('small', '<code>EXTRA_EMAIL</code> <b>must be a <code>String[]</code></b>. A single String is silently ignored and the To field stays empty.')]},
 {'id': 'safe', 'eyebrow': '02 · THE THREE INTENTS', 'title': 'Start other apps inside a try', 'body': [
  ('split', [('code', '''private void startActivitySafely(Intent intent) {
    try {
        startActivity(intent);
    } catch (ActivityNotFoundException e) {
        Toast.makeText(this,
                "No app installed to handle this",
                Toast.LENGTH_SHORT).show();
    }
}''')], [
    ('defs', [('Why', 'An implicit Intent can always find no app: an emulator without Maps, a phone without an email account.'),
              ('Used by all three', 'Dial, Send Email and Open Maps all go through this helper.'),
              ('Not resolveActivity()', 'Since Android 11 apps can\'t see other installed apps without a <code>&lt;queries&gt;</code> block, so that old check returns null even when Maps is installed.')])], {'w': 840})]},
 {'id': 'toast-notif', 'eyebrow': '03 · TELLING THE USER', 'title': 'A Toast or a notification', 'body': [
  ('cards', [
    {'tag': 'TOAST', 'color': 'soft', 'title': 'Pops up and fades away', 'blocks': [('code', 'Toast.makeText(MainActivity.this, TOAST_TEXT,\n        Toast.LENGTH_SHORT).show();', {'size': 20})],
     'body': ['Over the current screen. The user doesn\'t interact with it.', '<code>LENGTH_SHORT</code> is about 2 s, <code>LENGTH_LONG</code> about 3.5 s. Forgetting <code>.show()</code> is the most common bug.']},
    {'tag': 'NOTIFICATION', 'color': 'blue', 'title': 'Stays until dismissed', 'body': ['In the status bar outside your app, and in the drawer. Tapping it can open your app. The system manages it, not your Activity.',
      'Since Android 8 every notification belongs to a <b>channel</b>. Since Android 13 the app must ask <b>permission</b>.']}])]},
 {'id': 'notif-steps', 'eyebrow': '04 · THE NOTIFICATION', 'title': 'Four pieces', 'body': [
  ('table', ['Piece', 'What the lab does'], [
    ['<b>1 · A channel</b>', '<code>createNotificationChannel()</code> runs once in <code>onCreate</code>. Creating one that already exists does nothing.'],
    ['<b>2 · The permission</b>', '<code>&lt;uses-permission android:name="android.permission.POST_NOTIFICATIONS" /&gt;</code> in the manifest, plus a runtime check on Android 13+'],
    ['<b>3 · A PendingIntent</b>', 'Wraps an Intent so the <i>system</i> can fire it when the notification is tapped. <code>FLAG_IMMUTABLE</code> is required on Android 12+.'],
    ['<b>4 · The builder</b>', 'Icon, title, text and tap action. <code>setAutoCancel(true)</code> removes it on tap; <code>notify(NOTIFICATION_ID, …)</code> with the same id replaces it.']], {'widths': [24], 'size': 25})]},
 {'id': 'notif-code', 'eyebrow': '04 · THE NOTIFICATION', 'title': 'Ask first, then build and post', 'body': [
  ('code', '''if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU
        && ContextCompat.checkSelfPermission(this, Manifest.permission.POST_NOTIFICATIONS)
        != PackageManager.PERMISSION_GRANTED) {
    requestPermissionLauncher.launch(Manifest.permission.POST_NOTIFICATIONS);
    return;      // the launcher's callback calls createNotification again on Allow
}

PendingIntent pendingIntent = PendingIntent.getActivity(
        this, 0, new Intent(this, MainActivity.class), PendingIntent.FLAG_IMMUTABLE);

NotificationCompat.Builder builder = new NotificationCompat.Builder(this, MY_CHANNEL_ID)
        .setSmallIcon(R.drawable.ic_launcher_foreground)
        .setContentTitle(title)
        .setContentText(body)
        .setContentIntent(pendingIntent)
        .setAutoCancel(true);
NotificationManagerCompat.from(this).notify(NOTIFICATION_ID, builder.build());''', {'size': 20}),
  ('small', 'The small icon is drawn as a white silhouette, so the lab uses the flat <code>ic_launcher_foreground</code>, not the colourful <code>mipmap/ic_launcher</code>.')]},
 {'id': 'manual', 'eyebrow': '05 · DIFFERENCES FROM THE MANUAL', 'title': 'Why the 2019 code fails today', 'body': [
  ('table', ['Manual', 'This guide', 'Why'], [
    ['<code>NotificationChannel</code>, minSdk 26', '<code>NotificationChannelCompat</code>, minSdk 24', 'The Compat class checks the version; no channels on API 24–25'],
    ['No permission handling', 'Runtime <code>POST_NOTIFICATIONS</code> check', 'On Android 13+ <code>notify()</code> is silently ignored without it'],
    ['<code>PendingIntent</code> flags <code>0</code>', '<code>FLAG_IMMUTABLE</code>', 'Android 12+ throws <code>IllegalArgumentException</code>'],
    ['<code>R.mipmap.ic_launcher</code>', '<code>R.drawable.ic_launcher_foreground</code>', 'A colour icon shows as a white square, and can crash System UI on Android 8'],
    ['—', '<code>setAutoCancel(true)</code>', 'Tapping removes the notification'],
    ['<code>setType("message/rfc822")</code>', 'Removed', '<code>setData</code> clears it anyway; <code>mailto:</code> does the filtering'],
    ['<code>startActivity</code> directly', '<code>startActivitySafely</code>', 'No matching app crashed the app']], {'widths': [30, 32], 'size': 22})]},
 {'id': 'run', 'eyebrow': '06 · RUN AND CHECK', 'title': 'What you should see', 'body': [
  ('table', ['Press', 'You should see'], [
    ['<b>Dial</b>', 'The phone app with <code>+970 2 298 2000</code> typed in, not calling'],
    ['<b>Send Email</b>', 'Gmail (or a chooser) with recipient, subject and body filled in'],
    ['<b>Open Maps</b>', 'Birzeit University with a pin, or a Toast if no map app is installed'],
    ['<b>Show Notification</b>', 'A permission prompt the first time; then an icon in the status bar'],
    ['The notification', 'Tapping it opens the app and removes it. Pressing the button again keeps <b>one</b>.'],
    ['<b>Show Toast</b>', '“This is my toast message” for about two seconds']], {'widths': [26], 'size': 25})]},
 {'id': 'problems', 'eyebrow': '07 · COMMON PROBLEMS', 'title': "If it doesn't work", 'body': [
  ('table', ['Symptom', 'Cause and fix'], [
    ['<code>ActivityNotFoundException</code>', 'No app handles the Intent. Use <code>startActivitySafely</code>, and install the app.'],
    ['Email opens with an empty To field', '<code>EXTRA_EMAIL</code> got a String. It must be <code>new String[]{"…"}</code>.'],
    ['Email lists every sharing app', 'You used <code>ACTION_SEND</code>. Use <code>ACTION_SENDTO</code> with <code>mailto:</code>.'],
    ['Nothing on Show Notification', 'Permission denied, or the <code>&lt;uses-permission&gt;</code> line is missing.'],
    ['<code>requires … FLAG_IMMUTABLE or FLAG_MUTABLE</code>', 'Pass <code>PendingIntent.FLAG_IMMUTABLE</code>, not 0.'],
    ['<code>No Channel found</code> in Logcat', 'The channel was never created, or the ids don\'t match.'],
    ['The icon is a white square', 'Use a flat vector such as <code>ic_launcher_foreground</code>.'],
    ['Toast never appears', '<code>.show()</code> is missing.']], {'widths': [42], 'size': 23})]},
 {'id': 'takeaways', 'kind': 'takeaways', 'items': [
   'An implicit Intent describes a job; Android picks the app through intent filters.',
   'No matching app means ActivityNotFoundException: start other apps inside a try.',
   'A notification needs a channel, an immutable PendingIntent and, on Android 13+, permission.',
   'The …Compat classes let the same code run from API 24 up.']},
]
