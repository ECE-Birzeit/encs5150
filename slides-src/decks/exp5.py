TITLE = "Frame Animation and Tween Animation"
SLIDES = [
 {'id': 'cover', 'kind': 'cover', 'eyebrow': 'ENCS5150 · EXP 5', 'title': 'Frame Animation and Tween Animation',
  'lead': 'Two light bulbs that animate by swapping pictures, and an image that rotates, scales, moves, fades and goes on a tour of the screen.'},
 {'id': 'app', 'eyebrow': 'THE LAB APP', 'title': 'One screen, two kinds of animation', 'body': [
  ('cards', [
    {'tag': 'DRAWABLE ANIMATION', 'color': 'orange', 'title': 'Change the picture', 'body': ['<b>Switch</b>: the left bulb fades smoothly from off to on.', '<b>Blink</b>: the right bulb flashes frame by frame, like a flip book.']},
    {'tag': 'TWEEN ANIMATION', 'color': 'blue', 'title': 'Move the view', 'body': ['<b>Rotate</b>, <b>Scale</b>, <b>Move</b> and <b>Fade in</b> the launcher icon.', '<b>Tour</b>: right, down, left, up, then one spin.']}]),
  ('body', 'Both systems are old, simple, work on every Android version, and are defined in XML resource files.', {'bottom': True})]},
 {'id': 'drawables', 'eyebrow': '01 · DRAWABLE ANIMATIONS', 'title': 'Two drawables that animate themselves', 'body': [
  ('table', ['XML root', 'Java class', 'What it does'], [
    ['<code>&lt;animation-list&gt;</code>', '<code>AnimationDrawable</code>', 'Shows a list of pictures (<i>frames</i>) one after another, each for a set time. This is <b>frame animation</b>.'],
    ['<code>&lt;transition&gt;</code>', '<code>TransitionDrawable</code>', 'Holds exactly two pictures and cross-fades from the first to the second (<code>startTransition</code>) and back (<code>reverseTransition</code>).']], {'widths': [24, 24], 'size': 26}),
  ('split', [('code', '<animation-list android:oneshot="false" …>\n    <item android:drawable="@drawable/bulb_off"\n          android:duration="400" />\n    <item android:drawable="@drawable/bulb_on"\n          android:duration="400" />\n</animation-list>', {'lang': 'xml', 'size': 21})],
   [('code', '<transition …>\n    <item android:drawable="@drawable/bulb_off" />\n    <item android:drawable="@drawable/bulb_on" />\n</transition>', {'lang': 'xml', 'size': 21})], {'w': 780})]},
 {'id': 'vectors', 'eyebrow': '01 · DRAWABLE ANIMATIONS', 'title': 'The bulbs are vector drawables', 'body': [
  ('defs', [('A list of shapes in XML', '<code>bulb_off</code> and <code>bulb_on</code> are the same bulb; only the glass colour differs. Sharp at any size, a few hundred bytes.'),
            ('A 24 × 24 grid', '<code>viewportWidth</code>/<code>Height</code> set up the grid <code>pathData</code> draws on. <code>M</code> moves the pen, <code>h</code>/<code>v</code>/<code>c</code> draw, <code>z</code> closes.'),
            ('Nobody writes paths by hand', 'They are the lightbulb from <b>File → New → Vector Asset → Clip art</b>, split so the glass can be coloured on its own.'),
            ('All four live in res/drawable', '<code>bulb_off</code>, <code>bulb_on</code>, <code>bulb_switch</code> (transition) and <code>bulb_blink</code> (animation-list).')])]},
 {'id': 'bulb-code', 'eyebrow': '01 · DRAWABLE ANIMATIONS', 'title': 'Cast the ImageView\'s drawable, then drive it', 'body': [
  ('split', [('code', '''TransitionDrawable switchDrawable =
        (TransitionDrawable) switchImageView.getDrawable();
if (bulbOn) {
    switchDrawable.reverseTransition(SWITCH_DURATION);
} else {
    switchDrawable.startTransition(SWITCH_DURATION);
}

AnimationDrawable blinkDrawable =
        (AnimationDrawable) blinkImageView.getDrawable();
if (blinkDrawable.isRunning()) {
    blinkDrawable.stop();
    blinkDrawable.selectDrawable(0);  // back to "off"
} else {
    blinkDrawable.start();
}''', {'size': 20})], [
    ('defs', [('Switch', '<code>startTransition</code> always starts from the first layer. <code>reverseTransition</code> plays backwards from wherever it is, so a quick second tap turns the fade around.'),
              ('Blink', '<code>stop()</code> freezes on <b>whatever frame</b> is showing, maybe “on”. <code>selectDrawable(0)</code> switches back to the off bulb.')])], {'w': 940})]},
 {'id': 'tweens', 'eyebrow': '02 · TWEEN ANIMATIONS', 'title': 'Give the start and end, Android draws the rest', 'body': [
  ('table', ['Element in res/anim', 'Changes', 'Main attributes'], [
    ['<code>&lt;translate&gt;</code>', 'Position', '<code>fromXDelta</code>, <code>toXDelta</code>, <code>fromYDelta</code>, <code>toYDelta</code>'],
    ['<code>&lt;rotate&gt;</code>', 'Angle', '<code>fromDegrees</code>, <code>toDegrees</code>, <code>pivotX</code>, <code>pivotY</code>'],
    ['<code>&lt;scale&gt;</code>', 'Size', '<code>fromXScale</code>, <code>toXScale</code>, …, <code>pivotX</code>, <code>pivotY</code>'],
    ['<code>&lt;alpha&gt;</code>', 'Transparency', '<code>fromAlpha</code>, <code>toAlpha</code> (0.0 invisible, 1.0 opaque)']], {'widths': [26, 18], 'size': 25}),
  ('table', ['Value', 'Means', 'Example'], [
    ['<code>100</code>', 'Pixels', '<code>toXDelta="100"</code> moves 100 px right'],
    ['<code>50%</code>', 'Percent of the <b>view itself</b>', '<code>pivotX="50%"</code> is the view\'s centre'],
    ['<code>30%p</code>', 'Percent of the <b>parent</b>', '<code>toXDelta="30%p"</code>: 30 % of the parent\'s width']], {'widths': [16, 34], 'size': 24})]},
 {'id': 'play', 'eyebrow': '02 · TWEEN ANIMATIONS', 'title': 'Load the XML, start it on the view', 'body': [
  ('split', [
    ('code', '<rotate\n    android:duration="3000"\n    android:fromDegrees="0"\n    android:toDegrees="360"\n    android:pivotX="50%"\n    android:pivotY="50%" />', {'lang': 'xml'}),
    ('code', 'Animation rotate = AnimationUtils.loadAnimation(\n        MainActivity.this, R.anim.rotate);\ntweenImageView.startAnimation(rotate);', {'size': 22})], [
    ('pts', ['The <b>pivot</b> stays fixed: rotation turns around it, scale grows away from it. The default is the top-left corner, so use <code>50%</code>.',
             '<code>AnimationUtils.loadAnimation</code> turns the XML into an <code>Animation</code>.',
             'A new <code>startAnimation</code> on the same view replaces the old one at once.',
             'Inside an anonymous listener, <code>this</code> is the listener, so write <code>MainActivity.this</code>.'])], {'w': 860})]},
 {'id': 'tour', 'eyebrow': '03 · SETS AND TIMING', 'title': 'The tour: five animations in a set', 'body': [
  ('split', [('code', '''<set
    android:fillAfter="true"
    android:interpolator="@android:anim/linear_interpolator"
    android:shareInterpolator="true">
    <translate android:duration="800"
        android:toXDelta="25%p" />                  <!-- right -->
    <translate android:duration="800" android:startOffset="800"
        android:toYDelta="25%p" />                  <!-- down -->
    <translate android:duration="800" android:startOffset="1600"
        android:toXDelta="-25%p" />                 <!-- left -->
    <translate android:duration="800" android:startOffset="2400"
        android:toYDelta="-25%p" />                 <!-- up -->
    <rotate android:duration="800" android:startOffset="3200"
        android:toDegrees="360" … />                <!-- spin -->
</set>''', {'lang': 'xml', 'size': 18})], [
    ('pts', ['<b>startOffset</b> is when the previous part ends: 0, 800, 1600, 2400, 3200.',
             'Inside a set the effects <b>add up</b>, so the image goes round a square and ends where it began.',
             '<b>fillAfter</b> on the set keeps each part\'s end position; the set passes it to its children.',
             '<b>linear_interpolator</b>, shared: constant speed, no slowing at each corner.'])], {'w': 1000})]},
 {'id': 'listener', 'eyebrow': '03 · SETS AND TIMING', 'title': 'Disable the buttons during the tour', 'body': [
  ('split', [('code', '''Animation tour = AnimationUtils.loadAnimation(this, R.anim.tour);
tour.setAnimationListener(new Animation.AnimationListener() {
    @Override
    public void onAnimationStart(Animation animation) {
        for (Button button : tweenButtons) button.setEnabled(false);
    }
    @Override
    public void onAnimationEnd(Animation animation) {
        for (Button button : tweenButtons) button.setEnabled(true);
    }
    …
});''', {'size': 20})], [
    ('body', 'Android calls the listener when the animation starts, ends and repeats.'),
    ('body', 'Why it matters: if another <code>startAnimation</code> replaced the tour halfway, <code>onAnimationEnd</code> would never run and the buttons would stay disabled forever.')], {'w': 1000})]},
 {'id': 'drawing', 'eyebrow': '03 · SETS AND TIMING', 'title': 'Only the drawing moves', 'body': [
  ('cards', [
    {'tag': 'AT THE END', 'color': 'soft', 'title': 'The view snaps back', 'body': 'When a tween ends, the view returns to how it was. <code>android:fillAfter="true"</code> keeps the last frame on screen instead.'},
    {'tag': 'THE CATCH', 'color': 'orange', 'title': 'Taps still land in the old place', 'body': 'A tween changes where the view is <b>drawn</b>, not where it <b>is</b>. A button moved with <code>&lt;translate&gt;</code> must still be tapped where it started.'}]),
  ('code', 'tweenImageView.animate().rotationBy(360).setDuration(3000);', {'size': 22}),
  ('small', 'Property animation, <code>view.animate()</code>, really moves the view. It is one of the lab\'s Things to try.')]},
 {'id': 'run', 'eyebrow': '04 · RUN AND CHECK', 'title': 'What you should see', 'body': [
  ('table', ['Press', 'You should see'], [
    ['<b>Switch on / off</b>', 'The left bulb fades in half a second; a quick second tap reverses the fade'],
    ['<b>Blink</b>, then <b>Stop</b>', 'The right bulb flashes until Stop, then is always off'],
    ['<b>Rotate</b>', 'One turn in 3 s, around the centre'],
    ['<b>Scale</b>', 'Grows to 3× in 2 s, then snaps back'],
    ['<b>Move</b>', 'Slides right for 3 s, then jumps back'],
    ['<b>Fade in</b>', 'Disappears and fades back in over 1 s'],
    ['<b>Tour</b>', 'Right, down, left, up, spin. The tween buttons are greyed out until it ends.']], {'widths': [24], 'size': 25})]},
 {'id': 'manual', 'eyebrow': '05 · DIFFERENCES FROM THE MANUAL', 'title': 'What the guide changes', 'body': [
  ('table', ['Manual', 'This guide', 'Why'], [
    ['“Frame animation” built with <code>&lt;transition&gt;</code>', 'Switch bulb <i>and</i> a real <code>&lt;animation-list&gt;</code> Blink bulb', 'A transition cross-fades two pictures once; it can\'t show frames or loop'],
    ['PNGs that exist only inside the PDF', 'Two vector drawables, and the launcher icon', 'Paste them as text; sharp on every screen'],
    ['Every animation wrapped in <code>&lt;set&gt;</code>', 'One element per file', 'A set is for combining; used only for the tour'],
    ['<code>repeatCount="infinite"</code>, <code>cycle_interpolator</code>', 'A tour that ends', 'Never ended, wobbled; now onAnimationEnd matters'],
    ['Moves by <code>75%p</code>, <code>70%p</code>', '<code>25%p</code> from the centre', 'The square stays on screen'],
    ['Two apps', 'One screen', 'One project setup']], {'widths': [32, 32], 'size': 22})]},
 {'id': 'problems', 'eyebrow': '06 · COMMON PROBLEMS', 'title': "If it doesn't work", 'body': [
  ('table', ['Symptom', 'Cause and fix'], [
    ['<code>ClassCastException</code> … AnimationDrawable', 'The ImageView\'s <code>src</code> isn\'t the drawable the code expects.'],
    ['<code>cannot find symbol: variable anim</code>', 'Create <code>res/anim</code> with <b>New → Android Resource Directory</b>, type <code>anim</code>.'],
    ['<code>Element rotate is not allowed here</code>', 'Wrong folder: drawables in <code>res/drawable</code>, tweens in <code>res/anim</code>.'],
    ['Rotate or Scale works from the corner', '<code>pivotX</code>/<code>pivotY</code> missing. Use <code>50%</code>.'],
    ['The tour moves right, then jumps back', '<code>fillAfter="true"</code> is missing on the <code>&lt;set&gt;</code>.'],
    ['All parts of the tour play at once', '<code>startOffset</code> is missing.'],
    ['The blinking bulb stops on “on”', 'Call <code>selectDrawable(0)</code> after <code>stop()</code>.']], {'widths': [42], 'size': 23})]},
 {'id': 'takeaways', 'kind': 'takeaways', 'items': [
   'Frame animation swaps pictures (AnimationDrawable); a transition cross-fades two (TransitionDrawable).',
   'A tween gives the start and end; set the pivot to 50% to turn around the centre.',
   'In a set, startOffset plays parts in sequence and fillAfter keeps where each one ended.',
   'Tweens move only the drawing: the view itself stays where it was.']},
]
