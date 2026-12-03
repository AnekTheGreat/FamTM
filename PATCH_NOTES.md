# Patch notes

Delivered to installed apps **over the air (OTA)**: on launch the app downloads the
latest `app/src/main/assets/index.html` from `main` and applies it the next time it is
opened (the newest release tag is read only when `main` cannot be). Only native changes
require a new APK.

Your family tree is stored on the device under a stable, versioned format and is
migrated when it loads, so your data carries over from version to version. As a
fallback you can always **Backup (JSON)** and **Restore from backup** — a backup made
in any version re-imports into any other.


## 2026-12-03 — v1.6.21: the map follows the hand, and a tap is answered at once

A page change: it arrives over the air, nothing to install. The page carries **v1.6.21** now.

### Changed
- **A zoom is a zoom, not a redraw.** `+`, `−` and **Fit** used to build the whole family again — every box
  and every line — just to change the scale. They now move and scale the tree that is already on the page:
  a zoom press **9.5 ms → 1.8 ms** and **Fit 11.5 ms → 1.2 ms**, and not one box is replaced in the DOM.
- **Drag and pinch move the map once per frame.** Every reading of the finger used to write a new transform;
  60 moves now write one instead of 60, and the panel is measured when the finger goes down rather than on
  every move. The line width the map already corrects for zoom still updates, from the same place.
- **A photo is decoded when it comes into view** (`loading="lazy" decoding="async"`), so a family with a
  picture on every card no longer decodes all of them at once when a screen opens.
- **The marriage bars** between a couple are all measured before any of them is moved, so the page is laid
  out once for the whole tree instead of once for each couple in it.
- **The search box redraws once after a pause** instead of on every letter, and only while the list is on
  screen.
- **A tap is answered immediately**: `touch-action:manipulation` on the controls, cards and rows, and
  `-webkit-tap-highlight-color:transparent`, so the browser's double-tap wait and its grey flash are gone.

### Not changed
- The boxes, the layout, the connector code, the storage format, the backups and the PDF export are
  untouched. Nothing new is stored and no file changes shape.

### Verified
- `node --check` on the page's script; the What's New JSON parses (56 entries, first 1.6.21).
- In a 390×844 browser on a generated 165-person family (146 drawn boxes, the same data measuring 1.6.20
  and 1.6.21): a zoom press no longer replaces any element in the DOM; `+`, `−` and `Fit` still change the
  scale; dragging still pans and writes one transform for 60 moves; `▾` still folds a branch; tapping a
  name still opens that person; the search box still narrows to the matching names and clears again.
- The zoom-corrected line width still follows the zoom (18.00 at the Fit zoom, 15.00 one step in).
- 1.6.20's ages and 1.6.19's family spacing are in the same page and still run: a May 2026 birth reads
  *Age 7 months*.

### Not verified
- A physical Android phone. The timings are from a desktop browser on the same page and data, and are
  reported as that rather than as a frame rate on a phone.
- The real 165-person family (no backup to hand — the test family is generated).


## 2026-11-30 — v1.6.20: a baby's age is counted in months

A page change: it arrives over the air, nothing to install. The page carries **v1.6.20** now.

### Changed
- **Under two, an age is the months lived.** A child of eleven months read *Age 0* and a child a
  month short of two read *Age 1* — whole years cannot say the ages that change fastest. They now
  read *Age 11 months* and *Age 23 months*, with *Age 1 month* and *under a month* for the first
  weeks, and the years from the second birthday on.
- **The month turns on the day of the month**, the rule the years already used (a birthday still
  to come in the current month is not counted), so the count changes on the right morning. A birth
  date with no month on it is still counted in years, because there is no month to count.
- **The same on the other side:** someone who died before their second birthday reads *Lived 5
  months* instead of *Lived 0*.
- Nothing is added to the family and nothing new is written down: it is the same dates, read
  differently, on the one screen that prints an age: a person's own page. The list, the birthdays
  sheet and the PDF print the dates, and are exactly as they were.

### Verified
- `node --check` on the page's script; the What's New JSON parses (55 entries, first 1.6.20).
- `age()` called in the browser with model dates, today being 30 Nov 2026: born 15 Jan 2025 →
  *Age 22 months*; born 1 May 2026 → *Age 6 months*; born 20 Nov 2026 → *under a month*; born
  1 Oct 2026 → *Age 1 month*; born 10 Feb 2024 → *Age 2*; born 1980 → *Age 46* (no month to count);
  born 1 Jan 2025, died 1 Jun 2025 → *Lived 5 months*; born 1950, died 1983 → *Lived 33*.

### Not verified
- A physical Android device. The months are read from the same stored dates as the years, so a
  person whose birth is only a year (or a year and a month) is unchanged and was checked only
  through the years path.

## 2026-11-30 — v1.6.19: two families stand apart, and the lines stay readable

A page change: it arrives over the air, nothing to install. The page carries **v1.6.19** now.

### Changed
- **A clear gap between two families.** A box belongs to the blood line at the top of its own
  parents, and two neighbouring boxes that do not share one are separated by 26px on a phone and
  36px on a tablet on top of the ordinary column gap, so a couple who married into the family no
  longer stands shoulder to shoulder with the family beside them. The map is wider by roughly one
  such gap per family boundary.
- **A family's own children stay in one run.** The family a child married into used to be laid
  out between two of their brothers and sisters; it is now set beside the whole run, so the
  brothers and sisters sit together under their own mother and father and the in-law family is a
  block to one side.
- **The lines keep their weight at every zoom.** The map is a div scaled by a CSS transform, so a
  1.6px line was a 0.4px hairline at the zoom a big family opens at. The stroke width is now
  divided by the zoom (`--lw`, set in `applyView`), so a line is 1.8px on the screen at any zoom,
  capped at 18 user units. The line colour is a shade stronger in both themes, the break around a
  crossing is 9px instead of 7px, and the bar that joins a couple is drawn in the connectors'
  colour rather than the border's.
- Nothing is added to the family and nothing new is written down: the stored people, the boxes,
  the rows, the row order and the folded branches are exactly as they were.

### Verified
- `node --check` on the page's script; the What's New JSON parses (54 entries, first 1.6.19).
- In a browser, on a generated 65-person family of five blood lines married across each other (the
  shape that used to weave families together): boxes of different blood lines that stood one 30px
  column apart in a row now stand 324px apart at phone width and 478px at desktop width, with **0
  overlapping boxes** in either. The canvas is 396px wider (11 boundaries x 36px) and the rows are
  the same height.
- The run of a family's own children tightened: the worst case was 8 empty columns between two of
  one box's children before and 6 after.
- The line weight is 1.8px on the screen at zoom 0.32 (5.63 user units) instead of 0.51px, and the
  stroke rises with the zoom-out rather than the line shrinking; the crossing break is 9 user units.

### Not verified
- A physical Android device, and the reported 202-person family itself (no backup of it here): the
  separation and the run of brothers and sisters were checked against a generated family of the
  same shape, not the real one.

## 2026-11-27 — v1.6.18: height, eye colour, hair colour and conditions on each person

A page change: it arrives over the air, nothing to install. The page carries **v1.6.18** now.

### Added
- **A height, an eye colour and a hair colour** on the person form, on the same screen as the dates (the
  empty second column beside *Second birthday* now holds the height, and a row below holds eyes and hair).
- **Conditions**, a free-text box for conditions, allergies or medication, above Notes.
- The person's page shows the three as one line under their dates (**Height 5 ft 9 in · Eyes brown · Hair
  black**) and the conditions on their own line below it, so a page opens with the facts rather than only
  the family links.

### Changed
- All four are free text — no units, no lists — because no two families write a height or a condition the
  same way. All four may be left blank.
- They are stored on the person like the name and dates, so they travel in **Backup (JSON)** and return with
  **Restore**. A backup written before this release still imports, with the four left blank. A field emptied
  on the form is removed from the person rather than kept as an empty string.
- Nothing else changes: the same boxes, the same map, the same lines, the same layout.

### Verified
- `node --check` on the page's script; the What's New JSON parses (53 entries, first 1.6.18).
- In a browser at phone width: a person saved with height, eyes, hair and conditions shows all four on their
  page; the values survive a reload (so they are in the stored record) and appear in Backup (JSON); an empty
  field is not written; a person with none of the four renders exactly as before.

### Not verified
- A physical Android device, and restoring a real pre-1.6.18 backup on it (the import path normalises the
  four as optional strings, and was checked with a synthetic older file).

## 2026-11-26 — v1.6.17: the rows stand further apart and every line keeps its own lane

A page change: it arrives over the air, nothing to install. The page carries **v1.6.17** now.

### Changed
- **More space between the rows on a phone: 88px of clear space instead of 58px** between one row of boxes
  and the next (a row sits 172px below the one above it instead of 142), and **72px instead of 60px** on a
  tablet-sized screen. A gap between two rows now has room for the lines that cross it and for air around
  them, which is what the map was missing when every line sat in one band.
- **Lines keep 20px between them instead of 14px, and 12px clear of the boxes** above and below instead of
  7px. A gap that is still not tall enough for the lines it carries is made taller, so two lines are never
  drawn on top of one another whatever the family looks like.
- **A line that passes another family's line is broken for 7px instead of 5px**, and the lines are drawn a
  little stronger (1.6px) with rounded ends — a slightly brighter colour in dark mode and a slightly darker
  one in light mode — so a crossing reads as a crossing when the whole map is on the screen.
- Nothing else changes: the same boxes, the same families, the same stored data. Where a gap holds a single
  line it is still drawn on exactly the same y it was.

### Verified
- A 31-person, 23-box sample family drawn at phone width: rows 172px apart, every line 12px clear of the
  boxes, **0 boxes overlapping another, 0 lines running through a box**, canvas unchanged in shape
  (2490×688), and the map still opens on the first person at the same zoom.
- Two families whose children interleave, checked against the page's own connector function: they take two
  separate lanes instead of one, 192px apart across a 216px gap — the whole gap less the 12px clearances,
  with the 20px lane spacing as the floor.
- `node --check` on the page's script; the What's New JSON parses (52 entries, first 1.6.17).

### Not verified
- Not on a real Android device, and not on the reported 165-person tree itself (no backup of it here): the
  spacing was set and checked against a sample family and the earlier measurements of a 146-person family
  of the same shape.


## 2026-11-26 — v1.6.16: each family's line keeps a lane of its own in the gap, and the rows stand far enough apart for it

A page change: it arrives over the air, nothing to install. The page carries **v1.6.16** now.

### Fixed
- **Lines in a crowded row were drawn on top of one another.** Every family worked its own line's height out
  from its own boxes, so in a gap holding several families the lines landed anywhere between the two rows
  instead of on a shared set of lanes. Measured on a 146-person family: one gap held **nine families' lines
  in eight lanes with a minimum spacing of 0.5px**, another seven lines **1.5px** apart. Drawn that close they
  read as one thick band, and it stopped being possible to tell whose line was whose — which is what a
  crowded tree looked like.
- **A crowded gap was not tall enough for the lines that cross it.** Five families over one row had their
  five lines squeezed into the same 38–58px, whatever the spacing came out as.

### Changed
- The lines that cross one gap now **share that gap's lanes**: one y is worked out for the gap — from just
  below the lowest box above to just above the highest box below — and each line takes one of those lanes
  evenly spread across it. Two lines can no longer be drawn half a pixel apart.
- **A gap grows to hold the lanes it needs** (a lane every 14px). A crowded part of the tree is a little
  taller and every line can be followed; an uncrowded one is not changed at all — a gap with a single
  family's line is drawn exactly where it was, and the boxes, the columns and the stored family are
  untouched.
- A line that passes another family's line is now **broken for 5px instead of 3px**, so a crossing reads as a
  crossing at the zoom the phone opens with rather than as a join.
- **The tree opens on its first box, not on the empty top-left corner.** A big family's oldest box is centred
  over its own children, a long way across the page, so the corner the view opened on was blank and the
  family sat off to one side — on a phone the first thing the map showed was an empty rectangle with boxes
  cut off at the edge. A family that fits the panel is still centred as it always was.
- The lane list itself is built in one place, and the room a gap needs is worked out from that same list, so
  the spacing and the drawing can never disagree.

### Verified
- On the 146-person generated family (82 boxes, 45 lines, 4 generations, 9 brother-and-sister groups with no
  parent recorded): the closest two lanes in any gap went from **0.5px to 22px**, and the widest spread in a
  gap from 7px to 44px. No box overlaps another (0), no line runs through a box (0), nobody is drawn twice
  (0), no line is clipped at the top (0), and the canvas is unchanged at 3346×1934 because no gap needed
  growing.
- The same tree at 1:1: each family's line is a separate stroke a finger can follow, its trunk still leaves
  its own parent's card, and its drops still land on its own children's cards.
- `node --check` on the page's script; the What's New JSON parses (51 entries, first 1.6.16).

### Not verified
- Not on a real Android device, and not on the reported 165-person tree itself (no backup of it here): it was
  measured on a generated family of the same size and shape.


## 2026-11-25 — v1.6.15: a brother or sister with no parent recorded stands beside the family, joined by a line

A page change: it arrives over the air, nothing to install. The page carries **v1.6.15** now.

### Fixed
- **A brother or sister with no parent written down was pushed to the far side of the block.** With no
  parent's box to hang under, the page laid them out as a family of its own, at the end of the family
  block they belonged to — on a phone that is off the screen in a large tree, and it reads as though
  they were never added.
- **Nothing was drawn between them and their own brother or sister.** The link was stored and shown on
  the person's page under Siblings, but the tree drew no line at all for it, so two boxes standing
  side by side looked like two families that happened to be next to one another.

### Changed
- A brother or sister with no parent recorded is now placed **right beside the box that holds the
  brother or sister they are linked to**.
- They are joined by **a line of their own**: one short bus above their row with a drop onto each of
  them — the shape every family in the tree already has, but with no trunk, since there is no parent's
  box to come down from. It takes its own lane, so it never merges with another family's line, and a
  line passing it is broken as before.
- Nothing else moves, no other line is redrawn, and nothing new is stored: it is the same
  brother-and-sister link (`sibs`), drawn so it can be seen. A pair who already share a recorded parent
  are left exactly as they were, joined by their parent's own line.

### Verified
- Reproduced the reported shape in the page itself (Parmjit Singh & Gurjit Kaur, their children, and
  Amarbir Singh as Gurjit's brother with his own two children, nobody's parents recorded): before, the
  brother landed at x=398 of a 674-wide canvas with **no line** joining him to his sister; after, he sits
  beside her box and one line joins the two.
- Run on three families — the reported 12, three brothers and sisters with no parent at all on the top
  row, and a 90-box tree (6 families plus 8 unparented brother-and-sister pairs): no box overlaps
  another, no line passes through a box, nobody is drawn twice, and every one of the 36 lines sits on
  its own lane.
- A family with no unparented brother or sister is laid out exactly as before (same canvas, same
  connectors).
- `node --check` on the page's script; the What's New JSON parses.

### Not verified
- Not on a real Android device, and not on the reported 151-person tree itself (no backup of it here):
  it was reproduced in the page with the same shape of family.


## 2026-11-20 — v1.6.14: each family's line is drawn on a lane of its own, so two families are never joined by one line

A page change: it arrives over the air, nothing to install. The page carries **v1.6.14** now.

### Fixed
- **Two families' lines were drawn as one.** Every child used to be its own path whose sideways stretch
  sat on the midpoint of the gap between two rows, so **every family on a row put its line on exactly
  the same y**. Two families that merely stood next to each other had their lines drawn on top of each
  other, and the one continuous stretch read as though everyone on it belonged to everyone else.
- **A line ran along the top edges of boxes.** Where a bus landed a pixel or two under a row, it drew
  along those boxes' top border, in the same colour as the border, so an unrelated box looked joined to
  it. Each bus now keeps a clear margin from both rows.

### Changed
- **A family is one line.** A trunk down from the parent's own card, a bus that spans only that
  family's own children, and a drop into each child's own card — drawn as one path per family.
- **Each family's bus has a lane of its own** in the gap above its children, placed with the widest
  family nearest its parents so a bus always sits above the drops of the families standing inside it. A
  lane is reused only by two families whose buses can never meet sideways, so unrelated lines are never
  collinear.
- **Where a line still has to pass another,** the line that passes is broken for a few pixels around it,
  so the two are visibly not touching instead of crossing into a shape that reads as a junction. A
  family's own bus is never broken.
- **The lines have their own colour,** a shade stronger than the boxes' border, so a line that runs
  near a box no longer looks like that box's edge, in light and dark mode.

### Unchanged
- **Nothing about the layout, the boxes, the photos or the stored family changed**: same columns, same
  rows, same canvas, same `people` shape. Only where a line runs.

### Verified
Measured on a synthetic family shaped like the screenshot (84 people, 60 boxes, three root couples of
five children each, every child married with two grandchildren, in-laws recorded for two of them), in a
real browser at 390×844 and at 1600×1200:
- **24 families, 24 bus segments** — **0 horizontal segments on the same y overlapping**, **0 buses
  within 2.5px of a box edge they cross over**, **0 line segments through a box**, and **0 verticals
  passing through another line** (6 crossings, each one broken around the line it passes).
- **36 drops, every one ending on a child box's top edge and starting on its own family's bus** — 0
  unmatched; a name still opens its person, Everyone still lists all 60 boxes, and Map returns.
- **Not verified here:** the reported 146-person family itself — the shape above is a stand-in built from
  the screenshot, and the numbers are measured on it, not on your tree.

## 2026-11-20 — v1.6.13: a photo is cropped and zoomed before it becomes the person's picture

A page change: it arrives over the air, nothing to install. The page carries **v1.6.13** now.

### Added
- **A picture is cropped before it is kept.** Every picture used to be shrunk whole into a 240px
  square, so a photo of four people — or a snapshot taken across a room — became a tiny circle with
  everybody in it. The picked picture now opens in a square, and what is inside that square is what
  the person gets.
- **Zoom and move it there.** Drag the picture to move it, pinch to zoom in and out; **−** and **+**
  and the slider do the same without a pinch, and the wheel zooms on a desktop browser. Zoom runs from
  the whole picture to 4×, and the picture always covers the square, so no bare edge can be saved.
- **The circle is what the card will show.** The square is masked to the round hole a person's picture
  is drawn through (card, people list, tree, the person's page), so the face is placed where it will
  land before it is saved.
- **Use photo / Cancel.** Cancel — or the phone's back — leaves the person exactly as they were; nothing
  is written. Use photo cuts the square out and writes it.

### Unchanged
- **What is stored is the same photo.** The picture is still a 240×240 JPEG at the same quality in the
  same `photo` field, so a backup is byte-for-byte the same shape and an older version still reads it.
  A photo already saved is never re-encoded or touched, and nothing is written twice.
- **Every door has the crop.** Photos, Gallery, Files, the camera, **Add photo** / **Change photo** in
  the Add/Edit form and on a person's own page all go through it, and a picture the app cannot decode
  still says so in the same words.

### Verified
- **In a real browser** (Chromium, the page served over http): a 600×400 picture in three colour bands
  opened at 450×300 covering a 300×300 square, and **Use photo** produced a 240×240 JPEG of the centre
  band only (left/centre/right samples red/green/blue). Zoomed to 4× all three samples are the centre
  band; dragging right at 4× brings the left band back; **+ / −** step 25% and the wheel 12%; the round
  mask measures 50%; **Cancel** closes the crop with the person's stored photo byte-for-byte unchanged;
  and from a person's own page **Change photo** saved a 240×240 JPEG and said *Photo updated*.
- **Not verified here:** a pinch on a real phone — the two-pointer path is the same code the mouse drag
  exercises, and there is no Android device in this environment.

## 2026-11-06 — v1.6.8

**My Hub is off the Other apps list.**

- Other apps lists the three apps beside this one that a tap can install: UJournal,
  SideCut and MeasureT. My Hub is a repository, not a store listing, so a tap on it left the
  app for a page that could not install anything.
- The Guide's own line for Other apps says the same three.
- This one is in the page: it arrives the next time the app opens, with nothing to install.

## 2026-11-06 — v1.6.7

**A welcome, a tour, and a Guide under the gear.**

- A first launch opens on a welcome: one line on what the tree is for, and two buttons,
  Show me around and Skip. Shown once, marked seen when it appears rather than when it closes.
- The tour is five steps - the tabs, adding someone, the tree's gestures, the backup, the
  updates - with Next, Back and Skip. It draws in the app's own dialog, so it looks like the
  rest of the app and needs no new chrome.
- Settings gains a Guide tab: the same tour, the welcome, and every feature in one list.
- What's New waits behind the welcome, so a new phone is not met by two popups at once.

## 2026-11-06 — v1.6.6

Other apps is the whole family now - UJournal, SideCut, MeasureT and My Hub beside this one, each
with the page it installs from. The row of tabs also keeps the place you scrolled it to: picking a
tab further along used to snap the row back to the first tab, and now it stays put and brings the
tab you picked into view. Page only, so it arrives over the air.


## 2026-11-06 — v1.6.5

Settings is one panel with tabs — Family, Transfer, Updates, Support, Other apps — and a newer screen
is drawn as soon as the app opens instead of waiting for the refresh button. Nothing reloads while a
card or a note is open, so a half-typed person is never lost.
## 2026-11-06 — v1.6.4: every born date the page can show is a birthday it counts

A page change: it arrives over the air, nothing to install. The page carries **v1.6.4** now.

### Fixed
- **A born date shown on a card could be missing from Birthdays.** The list is built by `bdOf`, which
  had its own date pattern, while the Born box writes through the forgiving `normDate`. A date that
  arrived any other way - `4 Jul 1950`, `7/4`, `21/7`, from a note, from an older backup - was
  displayed on the person's card and skipped by the list, so Birthdays could be empty, and UJournal
  was handed nothing to find.
- **One reader now.** `bdOf` runs the stored date through `normDate` first: what the page can show,
  it counts. A year on its own, or a month with no day, still has no day to keep.


## 2026-11-06 — v1.6.3: a birthday written as 7/4 counts too

A page change: it arrives over the air, nothing to install. The page carries **v1.6.3** now.

### Fixed
- **The birthday list dropped dates that were not zero-padded.** The function that reads a born date
  wanted the exact shape the date field writes, `1950-07-04` or `--07-04`, and returned nothing for
  `1950-7-4`, `7/4` or a date from a hand-made backup. The list handed to UJournal is built from the
  same function, so UJournal was told there were no birthdays while Birthdays in this app showed a
  full list. One- or two-digit months and days are read now, with a dash or a slash, with or without
  a year.
- **A year or a month without a day is still skipped**, because there is no day to come round again.
  Birthdays already says so under the list.

### Unchanged
- The provider, the reminders and the family tree are untouched; only the reader of a date changed.


## 2026-11-06 — v1.6.2: UJournal's birthdays show up here, and both apps name each other

An app change: it needs the new APK. The page that came with it carries **v1.6.2**.

### Fixed
- **UJournal could not read this app's list, and said so as "FamTM is not installed".** Android 11 and
  later hide one app from another unless the first names it, and neither app named the other: the
  query for this app's birthdays was refused before it reached `BirthdayProvider`. UJournal 1.9.2
  declares this app; this release declares UJournal, so each can see the other's list.
- **The list went over only when reminders were on.** The page handed its birthdays to the phone on
  every family change, but on launch only if reminders had been turned on, so a journal opened on a
  phone that never turned reminders on found nothing. It is handed over on every launch now.

### Added
- **Birthdays → From UJournal.** The birthdays UJournal keeps, with the day each comes round and the
  year when it was given, read from the journal's own read-only provider. They are shown, not copied:
  nothing is added to the family, the tree is untouched, and the reminders still fire from this app's
  own list.

### Unchanged
- `BirthdayProvider` still answers with names and days only, still refuses every write, and the
  family tree, the reminders and the people are exactly as they were.


## 2026-11-05 — v1.6.1: the notes catch up, a backup can be added, and the page follows `main`

A page change: it arrives over the air, nothing to install. The page carries **v1.6.1** now.

### Changed
- **The page finally says which version it is.** It had been calling itself **v1.0.3** since 26 October while
the app was on 1.5.0 and 1.6.0, so What's New had nothing to say about the birthdays — the popup stayed silent
after an update that changed something. The page carries **v1.6.1** and its notes name the birthday hand-off,
so the popup appears on the first launch after this update, once.
- **The page is read from `main`, not from the last release tag.** The app used to fetch the page the newest
release was tagged with, so a page-only change could not reach a phone until a release was cut for it — the one
thing an over-the-air screen exists to avoid. `main` is read first now and the newest tag is kept as the
fallback, so a phone still gets the last published page when the branch cannot be reached. A page that is not
the family tree is still refused, and a bad copy still falls back to the screen the APK ships with.
- **A backup can be added to the family instead of replacing it.** *Import a backup* used to have one answer —
replace everything — so a file from another phone could only be restored over the family already here. It now
asks: **Add to my family** brings the people and the notes in beside the ones you have, and anyone this phone
already has is the same person and is left exactly as they were, so the same file cannot be added twice.
**Replace everything** is still there, unchanged.
- **Your settings travel with the file.** *Export everything* writes the birthday reminders, the automatic
parent linking and the update you have already read into the backup, and restoring one puts them back, so a
new phone opens the way the old one did.
- **The menu says what the buttons do** — *Export everything* and *Import a backup* — instead of *Backup
(JSON)* and *Restore from backup*, which read as though the file were the app rather than the family in it.

### Unchanged
- Nothing about the family is stored differently: the shape is the same, only with a settings block added, so a
backup made here restores into any earlier version and an older backup still restores into this one.
- The tree, the reminders and the people are exactly as they were.

### Verified
- The page's What's New block is read back out of the delivered page and parsed, and its newest entry is
**v1.6.1**; the page names **v1.6.1** in its own version constant; and the two copies of the page
(`index.html` and `app/src/main/assets/index.html`) are byte-for-byte identical.
- **Not verified here:** the Android half (reading the page from `main`, falling back to the tag) is reviewed
rather than compiled — CI builds the APK on push.

## 2026-11-05 — v1.5.0: the birthdays are shared with UJournal

- **UJournal can now see the birthdays.** If UJournal is installed, its Plans tab offers to bring over the name and the day of everyone alive, and marks each one on its calendar every year. One tap, and nobody is typed in twice.
- **It is the same short list the reminders already keep** — a name, a month, a day and the year when one was given. No photo, no note and no date of death is in it, and the family tree itself is not reachable from outside.
- **Nothing is given away without the app being asked.** The list is handed over only when another app asks for it, and only ever read: no app can add, change or remove a person through it.
- **Nothing here changes.** The tree, the reminders and the people are exactly as they were; this build only adds the way the list is handed over.

## 2026-10-26 — v1.0.3: A HEIC photo is a photo like any other

This one is **both**: the page carries **v1.0.3** and arrives over the air as usual, but the picture is now
read by the app instead of by the page, so a phone still on an older APK keeps working exactly as it does
today and gains nothing until the new one is installed. The APK is **1.3 (versionCode 4)**.

### Changed
- **The app reads the picture, not the page.** An iPhone's photo, and a modern Android's, is HEIC — and a
  page running inside the app has no way to draw one, so it was handed the file, could not open it, and
  said so. The app now turns the picked picture into a JPEG itself (`ImageDecoder`, which knows HEIC/HEIF,
  AVIF, WebP, PNG, GIF, BMP and JPEG) and hands the page a picture it can always open. The page still
  keeps the same small photo it always did, so nothing stored changes shape.
- **A big photo is scaled down while it is decoded, not after.** The page keeps a 240px picture; a 12 MP
  photo would otherwise need about 48 MB of memory for something that is about to be thrown away. It is
  decoded at no more than 1024px on its long edge and written out as a JPEG at quality 90.
- **Files no longer hides a picture it does not recognise.** When a picture is wanted, the Files entry of
  the chooser offers every file rather than only the ones the file app already calls an image: a HEIC from
  a cloud app can arrive with no image type at all, and an image-only list quietly left it out. Photos and
  the Gallery are unchanged. A file that is not a picture is refused when it comes back, with a message.
- **"Add photo" in the Edit form now names the form as where the picture belongs.** It used to leave that
  to the file input's own change event, which is how a picture handed straight back by the app could land
  nowhere in that one form.

### Unchanged
- **An older app keeps working.** The page still fills the photo from the file input itself when the app
  cannot hand one back, so a phone on the old APK behaves exactly as before; it simply has no HEIC.
- Nothing about the stored family changes. A photo is still a data URL in the same field, a backup is
  byte-for-byte what it was, and a photo already saved is not touched or re-encoded.
- The camera path, the person's own page (Add photo / Change photo) and the 240px limit are all as they
  were — they go through the same door, so they gain the new formats too.
- Before Android 9 there is no HEIF decoder in the platform, so HEIC on such a phone is still refused,
  and the page now says which of the two it is instead of blaming HEIC in general.

### Verified
- **15 checks in a real browser** (Chromium, the page served over http, the app's bridge stubbed) —
  **0 failed**: a picture handed back by the app lands in the Edit form and survives Save; "Add photo"
  points the form at that picture and opens the input; the page names the right kind of trouble for a new
  app, an older app and a plain browser; an older app still fills the photo through the input itself from
  a file with a `.HEIC` name and no type at all; the page carries v1.0.3, Settings shows it, and What's
  New leads with this update.
- **The APK builds** — `gradle assembleDebug` with the Android SDK, and the built APK is **versionCode 4 /
  versionName 1.3** with the v1.0.3 page inside it (`assets/index.html`).
- **Not verified here:** a HEIC being decoded on a real phone — there is no Android device in this
  environment. The decode is `ImageDecoder.decodeBitmap`, the platform's own reader, and the fallback if it
  refuses a file is the old path (the file goes to the page untouched, which says it cannot be opened), so
  a refusal cannot leave a broken photo behind.

## 2026-10-13 — v1.0.2: What's New is a folded list of short notes

A page change: it arrives over the air, nothing to install. The page now carries **v1.0.2** and shows
it in Settings.

### Changed
- **What's New is a list you can read at a glance.** Every update is drawn as one folded block — its
  date, its version and its title on a single line — and **only the newest one is open**. Tap any other
  one and it opens where it stands; tap it again and it folds back. Nothing on the page moves, so you
  keep your place in the list.
- **Each change is one short line.** A note is written out in full in these patch notes, but in the app
  each one now shows only its first, short thought — the part before its colon or its dash, or its first
  sentence — with the whole of it behind **more** beside it, and **less** to put it back. A line that is
  short already is shown as it is, with nothing to tap.
- **A note that a later update replaced reads as the thing that replaced it.** Two old notes about a
  couple's names and about the tree opening collapsed were struck through and superseded; in the folded
  list they now read as what replaced them, instead of as the thing that was undone.
- **The popup after an update is the same list.** The first launch of a new version shows the newest
  update open, with every earlier update folded underneath it — so the popup and the archive in Settings
  are now the same thing seen twice, and nothing has to be opened twice to read it.

### Unchanged
- **Nothing was taken away.** The full text of every note is still there, one tap behind **more**, and
  the archive in Settings still holds every update this app has ever had.
- The notes themselves are exactly as they were — the same dates, the same titles, the same sentences.
  Only how they are laid out has changed.
- A folded update draws nothing but its own line, so the list stays quick to open on a phone even with
  every update this app has ever had in it: an update's notes are built the first time it is opened.

### Verified
- 24 new checks in a real browser on the page itself, alongside the 43 that were already there — 67 in
  all, every one passing: the newest update is open and every older one is closed; a tap on a closed one
  opens it and a tap again closes it with the row it was tapped on still in the same place on the screen;
  every summary is under the cap and is really the beginning of its own note, and every note this app has
  is drawn; **more** shows the whole note and **less** puts the summary back; the superseded notes read as
  what replaced them; and the popup after an update lists the newest open with the rest folded.

## 2026-10-13 — v1.0.1: Two marriages side by side, a settings icon, and What's New

A page change: it arrives over the air, nothing to install. The page now carries its own version,
**v1.0.1**, and shows it in Settings.

### Added
- **What's New after an update.** The first time a new version runs — which is what the app does the
  moment an OTA update has been applied — a popup lists what changed in it. The version whose notes have
  been shown is kept on the device, so the popup appears once per version and not again on every launch.
  The version is marked seen when the popup is **closed**, not when it is built, so the notes cannot be
  marked seen without having been put in front of you, and it is marked whichever way the popup is
  dismissed — its own button, or the phone's back button.
- **What's New archive in Settings.** Every update this app has ever had, newest first — this one and all
  32 before it — built from this file at release time and carried in the page itself, so it is there with
  no network at all.
- **Two marriages, side by side.** Someone married to two people is drawn in the **middle** of the box,
  with one husband or wife on the left and the other on the right. The people in a box are ordered so
  that the two a marriage joins sit next to each other; nobody is drawn twice and nobody in the box is
  dropped.
- **Every marriage is drawn as a line between the two cards it belongs to.**

### Changed
- **The ⋮ menu is now a settings icon** in the top bar — the same page, opened with a gear — and it shows
  the version of the app at the bottom.
- **A line is drawn only where there is really a marriage.** The old page drew a bar in every gap between
  the people in a box, so two people who were not married were joined as if they were, and the marriage
  that ran past them was missed. A bar is now drawn per marriage, and where it goes is measured from the
  cards once they are on the page: how wide a card comes out depends on the phone's own font, and a
  position worked out from a formula drifted as soon as a box held more than the couple.
- **The list, the outline and the PDF are unchanged**: they still name a family by its eldest, exactly as
  before. Only the order the box is **drawn** in has changed.

### Unchanged
- **The stored format is exactly the same.** Nothing new is written down: a marriage is still the partner
  link it always was, so a backup made here restores into any earlier version and an older backup restores
  into this one.
- **No native change, no new APK needed** — this is all in `index.html`.

Verified on the delivered bytes (`index.html` = `app/src/main/assets/index.html`), in a real browser
(headless Chrome at 390×844, the real page, the real buttons, the real page script), **44 checks**:
- **The family with two marriages**: the twice-married person is drawn in the middle (not by birth year,
  and the test uses a person who is the *youngest* of the three), a spouse on each side, exactly two
  lines, each landing in the gap between two cards, each joining two people who really are partners — and
  the same again in a family whose box also has children and a connector line leaving it, which is where
  the old formula drifted.
- **A couple** (two cards, one line) and **a chain of four marriages** (three lines, and no line between
  two people who are not married).
- **The settings icon**, the version shown in Settings, the **archive of all 33 updates** reaching the
  oldest, and the **What's New popup**: shown, naming v1.0.1, listing what changed, *not* marked seen
  while it is open, marked seen when it is closed, absent on the next launch, and back again when the
  page is newer than the last version seen.
- **The rest of the page** still works: the Everyone outline, the People list, and a person's own page.
- **Control, the same page as it was, on the same family**: it puts the twice-married person *not* in the
  middle, joins two people who are not married, has no popup, and still uses the three dots — so the
  checks measure this change and nothing else.

## 2026-10-12 — The parents a family already states are linked by themselves

A page change: it arrives over the air, nothing to install.

### Changed
- **You no longer link every parent by hand.** Two rules, both of them things the page already did
  elsewhere, are now applied to the whole tree — when it opens and before every save:
  - **The other half of a couple.** A child of one half of a couple is a child of the other half. That is
    what *+ Child* from someone's own page already wrote down; picking a child who is already in the tree,
    or linking a brother or sister to somebody who has a parent, used to record **one** parent only — so
    the mother had to be linked by hand on every child, and the father on every one of hers.
  - **A brother or sister with nobody recorded** takes the parents their brother or sister has, the
    mother and father alike, and through a chain (a brother of my brother is my brother too) — which is
    what the sibling link already meant when the parent was filled in first.
- **It only ever fills in, and only where the family is sure.** A parent is added only where there is
  room for one (two parents, no self, no duplicate, no loop back on the family), where nothing else is
  contradicted, and where the family can still be drawn. **Nobody is invented, nothing is ever taken
  away**, and every link already stored is left exactly as it is.
- **Where the family speaks with two voices it is left alone.** A person with two partners (a second
  marriage) is not guessed at — which of them a child belongs to is not something the page can tell. A
  brother or sister who has a parent the others do not have is left as they are: that is a second family,
  and not something to guess at either.
- **Menu (⋮) → Stop linking parents automatically** turns the whole thing off; **Link parents
  automatically** turns it back on, filling the family in there and then. With it off the page links only
  what you link by hand, and a parent you take off by hand **stays off**.

### Added
- **The page says what it linked by itself** — *Linked N parents automatically* — when it opens on a tree
  that was entered by hand, and the result is saved, so it happens once and not on every launch.

### Unchanged
- **The stored format is exactly the same**: a filled-in parent is an ordinary parent link, so a backup
  made here restores into any earlier version and an older backup restores into this one. The page writes
  to storage only when there was something to fill in.
- **What it cannot know**: a step-parent cannot be told from a parent, so the other half of a couple is
  taken as a parent like any other. That is what the switch in the menu is for, and any single parent can
  still be taken off on the person's own page → **Edit**.

Verified on the delivered bytes (`index.html` = `app/src/main/assets/index.html`, both `1f622d52`):
- **37 model checks** on the real page script: the couple rule and the sibling rule (including the shape
  from the screenshot — a father with two married sons, and their children), the pages, the people list
  and the tree reading it, the switch on and off, a save doing it, a hand-made link being filled in,
  idempotence, the grandparent never written in as a parent, **nobody invented and no link ever lost**,
  and the refusals (a man with two wives, a brother or sister with a parent of their own, an empty
  family). **Control, the same script with only this fill-in reverted: 16 of the 37 fail and the other 21
  pass** — so the checks measure this change and nothing else.
- **26 browser checks** driving the real page (headless Chrome, 390×844, the real buttons): the tree on the
  phone comes up with the parents linked and says so; the child's own page and the people list read both
  parents; everyone is drawn exactly once with nothing on top of anybody, and the line into a child of a
  couple leaves the couple rather than one half of it; the menu switch off and on again, with the message
  each time; a parent taken off by hand with the switch off stays off, and turning the switch back on
  links only what was missing. 0 failed. **Control, the same page with only this fill-in reverted: 10 of
  the 26 fail, 16 pass** — and the page on the phone today fails those same checks (the menu entry does
  not exist there at all).
- **The launch path itself**: 7 model checks on a tree that was linked by hand, opened for the first time
  — the parents are filled in, saved, and the message says how many; **2 more** with the switch off (the
  family is left exactly as it was, nothing is said) and **2 on the second launch** (nothing is left to
  link, so nothing is said). **Control: 4 of the 7 fail without the change.**
- **Measured** on a 144-person tree built the way the phone's was (couples whose children were linked to
  one parent each): **60 parents filled in 67 ms**, a whole save 24 ms, and the second pass 0 ms and
  nothing written — so the tree on the phone fills itself in on one launch and costs nothing after that.
- **The 105 existing model suites**: byte for byte identical results and exit codes to the run on the
  page on the phone.
- **The 41 existing browser suites**: identical results and exit codes, apart from the added checks
  above (`auto_ui.js`) — including the drawing measurements (`wife_ui.js` 176.4/208.5px, `wife_ui2.js`
  9.4/41.5px), which are unchanged to the decimal.
- Two suites from the previous round carried one assertion each that described the old *one parent only*
  behaviour (`sibnone.js` 52 checks, `sib_ui.js` 41 checks); they now assert that **both** parents are
  shared, rather than being deleted or loosened, and those rewritten checks **fail on the page on the
  phone** (one each) and pass here. Both suites are otherwise green: 64 and 41 checks, 0 failed.

## 2026-10-12 — A brother or sister without a parent is no longer a stranger called "Unknown"

A page change: it arrives over the air, nothing to install.

### Changed
- **Brothers and sisters with no parent recorded are drawn beside each other.** Two people linked this
  way used to be laid out as two separate families, one on the page below the other — *the sibling goes
  further down with their family*. They are now one block: the two sit **on the same row, side by side**,
  each with **their own family under them**, and their own children on their own side rather than under
  the other family. It is the same picture the app already draws for brothers and sisters who *do* have
  a parent, which the notes below measured at a 410px gap between the two couples.
  - When only one of them has a parent written down, that parent stays above their own child and the two
    are still drawn on one row — nobody is left a row below their brother or sister.
  - Families with no such link are laid out exactly as before: the block only merges boxes that really
    hold brothers or sisters.

### Fixed
- **Linking two people as brother and sister when neither of them has a parent recorded invented a
  person called "Unknown"** and made it the parent of both. That stranger then sat in the tree as a box
  of its own, and — worse — a husband and wife could be linked as brother and sister this way, which
  quietly gave the couple an invented parent too. Nobody is invented any more.
- **The two are now written down as each other's brother or sister**, which is all the family really
  knows. They appear under **Siblings** on both their pages, and everyone the family reads off a brother
  or sister still works from that link (a child of theirs is a niece or nephew, their parent's other
  children are cousins, and so on).
  - A brother of my brother is my brother too: three people joined two at a time are all brothers and
    sisters of one another, exactly as they would be if a parent of theirs had been filled in. Only the
    pairs that were new are stored.
  - **A husband and wife can no longer be linked as brother and sister** — it is refused (*Already
    partners*) and nothing is written, in the picker and on the tree's **Connect people** alike.
- **The ways that already worked are untouched.** If one of the two has a parent recorded, that parent
  is still shared with the other (the long-standing "a sibling a married-in person can take" behaviour),
  and two people who already share a real parent are left exactly as they are — nothing extra is stored
  for them.

### Added
- **Remove N Unknown parents** in the menu (⋮), which appears only when the tree actually holds one of
  these invented parents — someone called **Unknown** with no dates, no photo, no note, no parents, no
  partner and two or more children. It asks first, then takes the invented parent away and leaves the
  people who were under it where they are: **brothers and sisters stay linked to each other**, and a
  married couple under one is left a couple rather than being made into brother and sister. Nobody real
  is ever deleted, and an **Unknown** with a real date (or any links of their own) is left alone.

### Unchanged
- **The stored format only grew a field, and only for a pair with no parent** (`sibs`, written on both
  people). A person with no such link is stored byte for byte as before, so a backup from any earlier
  version restores into this one and this one's backups restore into it. A backup made *here* and
  restored into an older app keeps everybody and every parent link; the two-sibling links that stand in
  for a missing parent are simply not shown by that older page.

Verified on the delivered bytes (`index.html` = `app/src/main/assets/index.html`, both `c0ac4009`):
- **64 model checks** on the real page script: no person is invented; the pair is written on both, in
  storage; the tree draws everyone exactly once with no boxes on top of each other; both pages list each
  other under Siblings; a niece, an aunt and a cousin all read off the link; the third person in a chain
  is a brother or sister of both; one side of a saved pair (or a dead name, themselves, an ancestor or a
  husband) is put right on launch; a husband and wife, and a parent and child, are refused with nothing
  written; a real parent is still taken; **deleting** one of a pair takes the link with it; the menu
  entry, its confirmation and its message; and that no amount of sibling linking ever invents anybody.
  **Control, the page on the phone: 20 of these fail.**
- **12 more model checks** on the drawing: two brothers and sisters who each have a family are on **one
  row, side by side, with nothing but their own two boxes on that row**, each family's children on their
  own side, an unrelated family still in its own block below, nobody on top of anybody, and everybody
  drawn once. With only one of them having a parent, they still share a row with that parent above their
  own child. Without the link the same family is drawn as two blocks (which is all the family knows), so
  the link is what puts them together.
- **41 browser checks** driving the real page (headless Chrome, 390×844, the real buttons): the
  reported flow — *+ Brother / Sister* from a person's own page — adds one person, invents nobody, writes
  the pair, and shows them as siblings on both pages; the picker path and the chain (a brother of my
  brother); the married couple refused from the picker and from the tree's **Connect people**; the
  existing "take the parent they have" path; the menu cleanup of two invented parents with the couple
  under one left a couple and the brothers and sisters under the other still linked. 0 failed.
  **Control, the page on the phone: 9 fail** (an *Unknown* box appears, both get a parent, the couple is
  accepted, and there is nothing in the menu to clean up).
- **7 browser measurements of the drawing itself**, taken from the rendered boxes after linking two
  people who each have a family through the real page: one row, side by side (measured 158px apart for
  202px-wide boxes, versus one family 328px below the other before), each family's children on their own
  side, the unrelated family below, and nothing overlapping. **Control, the same page with only the
  layout change reverted: those 4 checks fail and the other 37 pass.**
- **12 measurements at 390px and 320px**: every menu entry fits inside the dialog, none lands on
  another, the new entry is exactly as wide as the ones beside it and its words are never cut off (at
  320px it wraps to two lines, as any long entry does), and the confirmation and its buttons fit.
- **The 105 existing model suites**: the same result and exit code as the page on the phone, apart from
  `badlink.js` 28→29 checks (two of its assertions were about the invented parent and are now about the
  new link) and `fuzz.js`, where the reported violations **drop from 1580 to 1412**: the 168 that went
  away are exactly the `dangling parent` reports of the invented people, and its 5690 cycle reports are
  unchanged. `upcheck.js`, a debug script that used to crash on this shape, now runs to the end.
- **The 41 existing browser suites**: the same results as before, apart from `rel_ui.js` 36→37 (its
  "a shared parent" check is now the two checks above), `nick_paths.js` (needs its page argument; 5/5
  with it), a hanging debug script, and one measurement script that no longer crashes.

## 2026-10-12 — A birthday reminder for everyone who is alive

Half a page change and half a native one: the page arrives over the air, but a notification is the
phone's own work, so this one also needs the new APK (**1.2**, versionCode 3).

### Added
- **Birthdays** in the menu (⋮): everyone alive whose born date has a day and month, soonest first, with
  how far off it is — *today*, *tomorrow*, *in 12 days* — and the age they turn when a year was given.
  Tapping a name opens that person.
- **Remind me on the day** in that page. Turned on, the phone puts one quiet notification on the screen
  in the morning of each living person's birthday — *“🎂 Neelu Chopra’s birthday · Turning 46 today”* —
  whether the app is open or not.
  - Only the **day and month** of each living person is handed to the phone, so the date comes round on
    its own every year and nothing has to be sent again. The names never leave the phone.
  - Someone with a **Died** date is never included. A born date with only a year (or none) has no day to
    keep, so it is skipped, and the page says how to give one.
  - Android 13 and later asks for notification permission at the moment reminders are turned on;
    nothing is asked for at install time. The daily check runs shortly after 9am (the exact minute is
    the phone's own choice), and the phone may hold it back a while on a battery-saving day.
- An app older than this page says *Update the app first (⟳ in the top bar)* instead of offering a
  toggle that could not work.

### Changed
- The list the phone holds is refreshed whenever the family changes — adding, editing, deleting, or
  restoring a backup — so a birthday added today is reminded from the next morning on.

## 2026-10-12 — Cousins, aunts and uncles, nieces and nephews, and no example dates in the form

A page change: it arrives over the air, nothing to install.

### Added
- **The rest of the family.** A person's own page now offers, beside **+ Parent / + Partner / + Child /
  + Brother / Sister**:
  - **+ Aunt / Uncle** — a brother or sister of one of their parents. With two parents it asks which side.
  - **+ Niece / Nephew** — a child of one of their brothers or sisters.
  - **+ Cousin** — a child of one of their aunts or uncles.
  - **+ Grandparent** — a parent of one of their parents.
  - **+ Grandchild** — a child of one of their children.

  Every one of these is only the links a family already has (a parent, or a shared parent), so nothing
  new is ever stored: the new person appears straight away in the right section of *both* pages — a new
  cousin is listed under **Cousins** on their page and on yours.
- **Link someone already added** gained **Pick an aunt / uncle**, **Pick a niece / nephew** and **Pick a
  cousin** for people who are already in the tree. A brother or sister is never offered as an aunt, a
  niece or a cousin.
- **Connect people** on the tree now also offers "is an aunt or uncle of", "is a niece or nephew of" and
  "They are cousins".
- When more than one relative could hold the new person, the app asks which one (e.g. *Whose brother or
  sister?*) instead of guessing; when the family has nobody for them to hang off yet it says what to add
  first (e.g. *Add Neelu's father or mother first – a cousin is their child*) rather than inventing one.

### Changed
- **No example dates in the form.** Born no longer shows *7/4, 4 Jul 1950 (year optional)* and Died no
  longer shows *7/4 or 4 Jul 1950 – blank if living* (which was being cut off mid-word in the
  half-width box); Nickname's hint is just **optional**. Dates read exactly as before, year or no year,
  and a date it cannot read is still refused with the formats spelled out.
- A message about something done inside a dialog is now shown **over** the dialog instead of behind it,
  so a refusal is actually readable.
- Tapping a person, a name or a **▾** in the tree with a mouse now works: while the panel is watching for
  a drag the browser can send it the click itself, and the panel hands that click to whoever is really
  under the pointer.

### Unchanged
- The stored format. Every new relative is written as the ordinary parent links the family already uses,
  so a backup from any earlier version restores into this one and this one's backups restore into it.

Verified on the delivered bytes:
- **36 checks driving the real page in a real browser** (a seeded family, the real buttons): the new
  relatives are offered; an aunt asks which parent and is stored as that parent's brother or sister; a
  niece or nephew is stored as the child of the brother or sister; a cousin as the child of the aunt or
  uncle, and listed under Cousins on both pages; a grandparent as a parent of the parent chosen; a
  grandchild as a child of the child chosen; the "pick someone already added" path for a cousin; a
  brother or sister is not offered as an aunt; the tree's Connect people can say two people are cousins
  (and refuses the way round that has nothing to hang off); and the family still draws. 0 failed. The
  same suite fails the same way on the previous build, so it is measuring the change and not the page.
- **11 checks on the form itself:** no example in Born, *blank if living* in Died, *optional* in
  Nickname, nothing saved from a hint, a bare "7/4" still saved and written out as *Jul 4*, editing
  shows the date in the box, and a bad date still names the formats it accepts. 0 failed.
- **10 checks measuring the page** (rendered at 390px and at 320px): all eight new buttons fit inside the
  dialog, none lands on another, and each is exactly the size of the chips that were already there. 0
  failed.
- **The 105 existing model suites are byte-for-byte unchanged**, and all **39 existing browser suites**
  give the same result as before (the same pass counts, or the same pre-existing failures), apart from
  the new ones, which fail on the previous build as a control.

## 2026-10-11 — Take a photo with the camera, and change a picture from the person's own page

This one has two halves: **the page comes over the air as usual, and the camera needs the new APK**
(the camera is part of the app, not the page).

### Added
- **Take photo.** The Photo section of the Add/Edit form and a person's own page both offer **Take
  photo**, which opens the phone's camera and puts the picture straight into the person — shrunk to the
  same small picture as every other photo. **No camera permission and no storage permission is asked
  for**: the camera app is handed a one-off writable address into the app's own files, and the page
  reads the picture back from that same private place. Nothing is written into the phone's gallery.
- **Change photo from the person's own page.** Their page now has **Add photo / Change photo** and
  **Take photo** right under their dates, so a picture can be changed without going into Edit first.
  The new picture is saved and shown the moment it arrives.
- The taken picture is kept only as long as it takes the page to read it: only the newest one is kept
  and the folder is emptied on every launch, so the app does not slowly fill the phone.

### Notes
- **Version 1.1 (versionCode 2).** Install the new APK from Actions to get the camera; until then the
  page updated over the air simply hides the Take photo buttons rather than offering a camera it cannot
  open, and everything else keeps working. In a plain phone browser the same button uses the browser's
  own camera input.
- The picture is an ordinary photo like the ones you already have: pick a new one and the old one is
  replaced, or use Remove to drop it.

Verified on the delivered bytes:
- **12 checks driving the real page** with the app's side of the camera played back exactly as
  `MainActivity` does it (a real portrait 900×1200 JPEG standing in for the camera's file, served from
  the same private address the app serves): the form offers Take photo, asks the camera once, shows the
  picture before saving and keeps it on save at the usual small size; the person's own page takes a new
  picture and shows it; Change photo from that page still comes from photos/Files and does not open the
  camera; and the form's original photo button still works. 0 failed.
- **7 checks for the two older worlds:** an app installed before this change (no camera bridge) hides
  the Take photo buttons on both surfaces and still takes a picture from photos/Files; and a plain
  phone browser offers Take photo and sends it to the camera input (`capture="environment"`). 0 failed.
- **8 checks on where the buttons actually land** (measured on the rendered page at a 390px panel):
  Add photo and Take photo sit side by side and on the panel, Remove stays hidden until there is a
  picture to remove and then joins them on a second line, and the person's own page fits Change photo
  and Take photo with their picture above them — none of them on top of another. 0 failed. Screenshots
  taken of both.
- **The 105 existing suites are unchanged**, and the earlier suites all still pass on this page — 71
  checks (9 nickname, 5 nickname paths, 41 dates, 12 note dates, 4 PDF).
- **Could not be run here:** this sandbox has no JDK and no Android SDK, so the Android half (the
  FileProvider, the camera intent, the private photo address) is reviewed rather than compiled; the CI
  builds the APK on push. The page half above was executed in a real browser.

## 2026-10-11 — A date with no year is fine, and it is written out in full

This is a page change, so it arrives over the air.

### Changed
- **The Born and Died boxes take a date however it is written, and the year can be left out.** "7/4"
  is the 4th of July and is accepted on its own — so are "4 Jul", "4th July", "July 4", "July 1950",
  "7/4/1950", "4 Jul 1950", "7-4-1950", "7/1950", "1950-07", "1950", and a month by itself for
  "some time in July". A first number over 12 can only be a day, so "21/7" is 21 July; with both
  numbers 12 or under it is month first (7/4 is July 4), the same order the form has always asked for.
  Anything it still cannot read is refused, and the refusal now says what is allowed:
  *"Dates look like 7/4, 4 Jul 1950 or 1950 – the year can be left out."*
- **A date is written out in full wherever it is shown** — the person's page ("Born 4 Jul"), the people
  list, the cards on the map and the exported PDF: a day and a month when no year was given, "Jul 1950"
  when only the month and the year are known, and the year whenever there is one. The stored code is
  never shown.
- **Opening a person for editing shows the date written out** ("4 Jul"), and saving it again keeps the
  date exactly as it was — a date with no year stays a date with no year.
- **Notes read the same dates.** "Mary Smith b. 7/4", "born July 4 1950" and "b. 21/7" now give the
  person a real date, and a month written out is no longer swallowed into the name — "born July 4 1950"
  used to make the name "Mary Smith born July 4".
- A date with no year is kept as itself (`--07-04`, the standard way to write a date without a year), so
  **no year is ever invented for it**: ages, the year range on a card and the A–Z ordering all treat it
  as "year unknown".

### The wife's parents, measured
- On the build on your phone her father's box is centred over the **couple** — measured on your shape at
  phone zoom he sits **11.5 canvas px from the middle of the pair** and only **21 px from the husband's
  card**, which is why he reads as the husband's parents. This file lines him up on **her own card**
  (**9.4 px** off it), with her line ending on her card.
- Where the husband's own parents' box is in the same row and the row has no slack, her father's box
  leans as close as the row allows instead of being drawn over the family beside it — his line still
  ends on her own card.

Verified on the delivered bytes:
- **41 checks driving the real form in a real browser** (headless Chrome, 390×844, the real buttons):
  17 ways of writing a date each saved and read back, editing a date with no year and saving it
  unchanged, a date with no year showing on the people list, a blank date still fine, and three
  unreadable dates refused with the new message and adding nobody. **Control, the build on the phone:
  26 of the 41 fail.**
- **12 checks on the notes path** — "b. 7/4", "born July 4 1950", "b. 21/7", "b. 1950", "born July
  1950", "b. 4 Jul" all give the right name and the right date. **Control: 7 of the 12 fail.**
- **4 checks reading the exported PDF**, taken from the real Menu → Export PDF: it says "4 Jul", not the
  stored code.
- **The 105 existing suites are unchanged** — the same result line and exit code per suite as the build
  you already have (82 exit 0, 23 exit 1).

## 2026-10-11 — If all you know is a nickname, that is enough

This is a page change, so it arrives over the air.

### Changed
- **A person can now be saved with only a nickname.** The Add/Edit form insisted on a **Name** and
  refused the save with *"Name is required."*, so someone you only know by a nickname could not be
  added at all. Either box is now enough: type the nickname, save, and the person is added and shown
  under it. The Nickname box reads *"optional – fine on its own"* to say so, and the refusal you still
  get — when **both** boxes are blank — now reads *"Add a name or a nickname."*
- **When a nickname is all there is, it becomes the person's name.** Nothing is left with an empty
  name and the nickname trailing behind it as a quoted afterthought (a card reading just `“Bobby”`).
  If you do know the full name, both are kept exactly as before and the card reads
  **Robert Singh “Bobby”**.
- **People made from a note work the same way.** A note like `“Bobby” b. 1950` — via **Make person** or
  **Make people from all** — used to produce somebody with no name at all, drawn as a blank card with
  `“Bobby”` beside it. They now come out named **Bobby**. Records already saved that way, and backups
  restored from them, are named from the nickname as they load, so blank cards you may already have
  disappear.

Verified on the delivered bytes:
- **9 checks driving the real form in a real browser** (headless Chrome, 390×844, clicking the real
  buttons): typing only a nickname saves a person shown as **Bobby**, with no empty name and no
  duplicated *“Bobby”* nickname; a full name **and** a nickname still store and display as
  `Robert Singh “Bobby”`; and a save with both boxes blank is still refused, with the new message, and
  adds nobody. **Control:** the shipped build fails 7 of the same checks — it stores 0 people.
- **5 checks on the note path** in the same browser: the form opens holding the nickname from the note,
  saving it makes **Bobby**, **Make people from all** names them from their nicknames, nobody is left
  with an empty name, and both appear on the People list. **Control:** the shipped build fails 4 of the
  same checks — both people come out with no name.
- **2 checks for a record already stored with a nickname and no name** (as an older backup could hold):
  it loads and shows as **Rosie** instead of a blank card reading `“Rosie”`. **Control:** the shipped
  build fails both.
- **All 105 existing suites keep their result** — 82 exit 0, 23 exit 1, the same per-suite output line
  as the shipped build.

## 2026-10-11 — The girl's parents are drawn over the girl

This is a page change, so it arrives over the air.

### Changed
- **A couple's in-law parents now sit over their own child inside the box, not over the middle of the
  pair.** When a mother and father have just the one child in a couple box — a daughter who married into
  the family above her — their box was drawn centred on the *pair*, so the family over the couple read as
  the parents of both of them. It is now lined up on **her own card**: directly over the girl, with her
  line coming down onto her. Measured on the drawn page at phone zoom, the parents' box went from
  **54px off her card to 0px** on the two-family shape, and on the 66-person two-sided family from
  **164px to 19px** — 19px being the closest the row could carry it without touching the family next
  door; the line still ends on her own card either way.
- Nothing else moved: the couple still stays with the family it is read through, the family next door is
  never shifted to make room, and no box ever overlaps another. If the room on the row is not there, the
  box leans as close as it can and the **page grows instead** — it is never drawn over its neighbour.

### Unchanged
- **The map still opens at the readable zoom** (names around 9–10px on a phone), not fitted to the whole
  family. **Fit** shows everyone when you want the overview.

Verified on the delivered bytes:
- **9 checks, 0 failed** across four shapes — two families with one marriage; the same with a
  grandchild; the reported two-sides family with in-law parents who have brothers and sisters of their
  own; and that family with the girl's parents having only her — measuring, for every parent box whose
  only child on its row is one half of a couple, how far it sits from **that child's own card**, plus
  that no two boxes overlap and none leaves the page. **Control:** the build that was shipped fails 2 of
  the same checks (16px and 164px off her card).
- **Measured on the real page** (headless Chrome, 390×844 phone, rendered markup, not the model): the
  parents' box centre is **0.0px** from the girl's own card on the two-family shape, and **18.6px** on the
  66-person family — the closest the row allows. Screenshots taken of both.
- **All 105 existing suites keep their result**, and the earlier folding and Fit work still passes
  (10 checks × 2 phone panel sizes, and 7 checks in a real browser driving the real buttons).

Two diagnostics report the trade this feature makes, and both still pass: `health2`'s *child-off-column*
metric reads **2** instead of 0 — an in-law box is now over the child's own card rather than exactly in
its column — and `shape`'s *not-under* count for the 17-person joined family reads **4** instead of 5,
because one box that was not under its parents now is.

## 2026-10-11 — Folding a branch keeps your place, and Fit really shows everyone

This is a page change, so it arrives over the air.

### Fixed
- **Folding a branch no longer leaves you somewhere else on the page.** Folding a box can cut a family
  loose — the married couple that joined two sides is drawn inside one of them — and the page is then
  laid out with that family as its own block, below the first. The view, though, was left exactly where
  it had been, so you were looking at a corner of the page where your family no longer was and the rest
  of it sat off the panel: it read as the tree breaking and hiding people. Now the box you folded is
  **kept on the panel** — the view is slid only as far as it needs to be — so a branch folds where you
  are looking and everything else stays where it was.
- **Collapse no longer opens in the middle of itself.** Pressing **Collapse** (or folding with a box's
  **▾**) used to leave the view clamped into whatever part of the old, much larger page you had last
  scrolled to — on a family of 76 that meant the folded tree opened with its start 119px off the left of
  the panel and, on a short phone, 9px above the top of it. The view is now put back on the **first box
  of what you are left with**, so a folded tree starts at its own beginning and reads downwards from
  there.
- **Fit now really shows everyone.** It only ever fitted the *width*: on a 390px phone panel it left a
  folded 76-person family 334×2188px (55% of it on the panel) and a whole 68-person family 628px wide on
  a 390px panel — so pressing it repeatedly never showed the bottom or the far side. It now fits **both
  ways round** (width and height), and its floor no longer stops it fitting a big family: 60% of the tree
  on the panel before, **100% after** — folded or whole, every person drawn.

### Changed
- **Expand all** returns you to the readable view the map opens with, instead of leaving the zoom you
  were using on a page that has just changed size.
- Opening the map is unchanged: a big family still opens at the readable zoom, so on a phone you are
  looking at part of it until you press **Fit**, which is what Fit is for.

Verified on the delivered bytes:
- **10 checks in the browser layout, 0 failed**, at two phone panel sizes (390×640 and 390×1200), on a
  68-person family in the reported shape — two whole sides, each child's in-law parents and brothers and
  sisters, joined by **one** marriage. **Control:** the same checks against the build that was shipped
  fail **4 and 3** of them — the folded box left 2,986px off the panel, the folded family opening in the
  middle of itself, and Fit leaving the folded family and the whole family off the panel.
- **7 checks in a real browser** (headless Chrome, 390×844 phone) driving the real buttons and the real
  ▾: drag the map 3,000px away, fold the marriage, zoom in three steps, drag deep, then **Collapse** and
  **Fit** — the folded box stays on the panel, the collapsed family starts at the panel, and Fit puts
  **20 of 20** people of the folded family and **68 of 68** people of the whole family on the panel.
- **105 existing suites are unchanged** — same result line and same exit code as on the previously
  shipped build (space 24, link 28, zoom 25, combine 18, badlink 28, badload 11, sidefamily 27,
  anchoring 18, groups 96, the sweeps, the fuzzers and the shape dumps), so nothing about the drawing,
  the spacing or the connectors moved.

Two assertions in `space` were restated rather than loosened. They ask *“the default view keeps names
readable (≥9px)”* and *“and never zooms out past the readable floor”*, but reached the default view by
pressing **Fit** — which passed only because Fit used to be capped at the readable floor on the first
render. Now that Fit does its job and may be smaller than that floor, both checks measure the view the
map actually opens with, with the same thresholds (≥9px, ≥0.78). The new behaviour they had to state —
that Fit is smaller than the readable default and still inside the panel — is asserted separately.

## 2026-10-11 — The Menu no longer offers to delete everyone

### Removed
- **“Delete everything” is gone.** The Menu now offers **Export PDF**, **Backup (JSON)**, **Restore from backup** and
  **Close**, and nothing else. The code behind it is gone as well, so nothing on the page can empty your family any
  more — not the button, and not a mistap on where it used to be. Removing one person from their own card
  (**Edit → Delete**) is unchanged, and **Restore from backup** still replaces your tree on purpose, after asking.

This is a page change, so it arrives over the air like the rest.

Verified on the delivered bytes:
- **9 checks in a real browser, 0 failed** — the menu opens with the ways back and out, no button on it asks to
  delete, no element anywhere in the page carries a delete-everything action, the app's own script contains no
  delete-everything code at all, nobody is deleted while the menu is open, **Close** closes it, **Backup** still works
  and no error is thrown while using the menu. **Control:** the same checks against the build before this change fail
  three of them — the button, the wording, and the code — so they really do test this change.
- everything else is unchanged: 87 layout checks, 154 photo checks, 78 geometry checks with no clipped text, 414
  consistency checks, 10 pixel checks, and link 28, zoom 25, combine 18, space 24, badlink 28, badload 11,
  sidefamily 27, anchoring 18, groups 96 — **0 failed**.

## 2026-10-11 — A picture can come from your photos, not only from Files

**This one needs a new APK** (it is a phone-side change), built from this commit. It is not an over-the-air update.

### Added
- **“Add photo” now offers the phone's own pictures.** The app used to open the file browser for every picture
  choice, so the photo gallery was never on the list. For a page asking for an image it now opens a sheet with
  **Photos** (Android 13+ system photo picker) and **Gallery** (the phone's gallery app on older Android) as well as
  **Files**, and the picture you tap in the picker comes straight back to the card and is saved as before. Restores
  and any other kind of file still open the file browser directly, with no extra screen in the way.
- If a phone has no gallery and no photo picker at all, the choice falls back to the file browser, so Add photo can
  never end up doing nothing.

### Fixed (delivered over the air)
- **A picture that cannot be opened now says so.** If the phone hands back a picture the app cannot decode — a HEIC
  photo on a phone without a decoder, or a gallery that returns a photograph we are not allowed to read — the card
  used to stay exactly as it was, with no message at all, so it looked as though the tap had been ignored. It now
  says *“That picture couldn’t be opened – if it is a HEIC photo, pick it from Files as a JPEG instead”*, and no
  half-set picture is saved.

Verified:
- **9 browser checks, 0 failed** on the page as a phone sees it — a real picture picked through the card's file
  input is taken, shrunk and saved on the person, and a picture the phone cannot hand over says so, keeps no
  half-set picture and writes no photo. **Control:** the same checks against the build before this change fail
  exactly the new one (*“the app tells you the picture could not be opened”* reads empty), so the check really does
  test the new behaviour.
- the rest of the battery is unchanged on these bytes: 87 layout checks, 154 photo checks, 78 geometry checks with
  no clipped text, 414 consistency checks, 10 pixel checks, and link 28, zoom 25, combine 18, space 24, badlink 28,
  badload 11, sidefamily 27, anchoring 18, groups 96 — **0 failed**.

The phone-side change follows Android's own rules: the system photo picker needs no permission and no manifest
entry (Android 13+, `MediaStore.ACTION_PICK_IMAGES`), and older phones use `ACTION_PICK` against the pictures
library. It could not be compiled in this workspace — there is no JDK, Gradle or Kotlin here — so it is compiled
and packaged by the repository's own CI workflow on push.

## 2026-10-11 — Everyone who has a picture shows it, in their own card

### Fixed
- **A box holding a couple drew only one of the two pictures, and never inside a card.** The picture was drawn
  once per box, for the person the box is read through (the earliest born of the pair), floating at the box's left
  edge — so a husband's or wife's own picture was simply dropped and no card ever showed the picture of the person
  it belonged to. On the reported shape (two of the five people pictured, one of them the second person in a
  couple) the tree drew **1 of 2** pictures, and on a couple where only the *younger* partner has one it drew
  **none**. Now **each person's own picture is drawn inside their own card, immediately before their name**, so
  everyone who was given a picture shows it: 1 of 2 before, **2 of 2 after**; 0 before, **1 after**; and on the
  23-person family with everyone pictured, **14 of 23 before, 23 of 23 after**.
- **A picture no longer eats the room a name was given.** A column is now a whole name column (CW: 64px on a
  phone, 96px on a wider screen) *plus* the 34px picture and the 6px gap after it whenever that person has one, so
  no name is narrowed to fit a picture. In a couple where the first person had a picture, both names used to share
  **39px** of column each (the picture's room was taken out of the names); each column is now **104px** — the full
  name column, with the picture alongside it. A box with nobody pictured is unchanged (a lone box is still
  122×84 on a phone).

### Changed
- A box grows by the picture's width (40px) for each of its columns when anyone in it has a picture: a couple
  where both are pictured is 282px wide (with a ▾ button) instead of 194. The page therefore gets wider as pictures
  are added — with all 23 people pictured it grows from 1050px to 1448px — so the tree opens a little smaller in
  that case; nothing is clipped and **Fit** still shows the whole family at once.

Verified on the exact bytes delivered:
- **87 new layout checks, 0 failed** — a picture is drawn for each person who has one and for nobody else, inside
  their own card, before their own name, never outside a card; and a pictured box keeps a whole name column plus
  the picture's width, so no name is narrowed to fit a picture;
- **154 browser checks, 0 failed** in a real browser at a 390px-wide phone viewport, both colour schemes — each
  picture is drawn inside the person's own card and beside (never over) their name, at its full 34px page size at
  the current zoom, the name is not clipped, and the picture is really painted on the screen (a marker-coloured
  photo: the centre pixel and at least 55% of its circle are that colour, and a blank picture is refused).
  **Control:** the same checks against the previously shipped build find **4 pictures for 5 people, none of them
  inside a card** — that is the bug, and the check catches it;
- everything else still passes: **78 geometry checks, 0 failed** with **no clipped text**, **414 consistency
  checks, 0 failed**, **10 pixel checks, 0 failed** in dark and light, and on the layout side **link 28, zoom 25,
  combine 18, space 24, badlink 28, badload 11, sidefamily 27, anchoring 18, groups 96 — 0 failed**; the
  4,260-operation sweep introduced no violation, and over 250 random families and the shape sweeps still draw with
  nothing overlapping, no connector running upward, none through a box and none off the canvas.

Three assertions were restated rather than loosened, and the new behaviour they had to state was verified directly:
- `space` measured a couple's spare width (`box − lone − gap ≥ 60`) — a proxy that came from an estimate of the
  box's padding, and which reported 60 even while a pictured couple's names really had only 39px each. It now asks
  for what it is named after: **every person's own column is at least a whole name column (CW)**;
- `zoom`'s “dragging up moves the canvas up” assumed the page overhangs the panel by more than the drag; the tree
  getting slightly narrower left the fitted page only 0.57px taller than a 600px panel, so the check now first
  requires (and asserts) at least 300px of overhang in both directions, then the drag must still move by exactly
  the drag distance — the panning itself is unchanged;
- `pixels` measured how much of a 3px band the card's 1px outline covers, which is decided by where the fractional
  zoom puts that pixel: it read 0.20 after this change (0.33 before) on a ring that is drawn *exactly*. It now asks
  for a pixel matching the outline colour anywhere in the band — measured at **difference 0** on both the top and
  the left edge, where the previous build only reached a blended value.

The picture is drawn from the same 34px circle the card already had; the People list and a person's own card are
unchanged.

## 2026-10-10 — Brothers and sisters are drawn in one run, under their own mother and father

### Changed
- **Each family's children now sit in one run on their row.** A child who married into another family is
  drawn at the end of their own brothers and sisters nearest the family they married into, so a family
  reads as a block: mother and father above, their sons and daughters side by side, and their children on
  the row below theirs — branching out and going down.
- **A mother and father are drawn over their own children**, and over the ones the family is read through
  (children who went on to have children of their own), instead of over a block that belongs to a family
  which merely married into theirs. In the reported tree `Parmjit Singh` and `Gurjit Kaur` were drawn above
  `Baljit Singh` & `Deepa Kaur` — another family's children — with `Maninder Kaur Singh` three boxes away;
  they now sit over their own three children (`Kulvinder`, `Ranbir` and `Maninder`) with `Maninder`'s box
  next to her brother's.
- **A row is settled after every column in it is known**, so a parent follows the columns its children
  actually got. `S Grandad` was a full box-width off his own son; he is now directly above him.
- Nothing else moved: same canvas for the 23-person family (1850×812), same box widths and row spacing, no
  text clipped, and the tree still opens at the same readable zoom.

### Fixed
- Families could interleave: two families' children were woven together, so a parent's lines fanned across
  the whole row and you could not see whose sons and daughters were whose. Measured on the 23-person
  family, the sideways travel from a mother and father to a child fell from **average 249px and worst
  748px** to **average 156px and worst 374px**, and both families' children are now unbroken runs.

Verified on the drawn page and in the layout itself:
- **96 new layout checks, 0 failed** — every box's children are drawn below it, no other family's box sits
  inside a family's run of brothers and sisters, and every mother and father is drawn over their own
  children (the in-law side of a marriage, whose child can only be drawn under one of the two families, is
  drawn beside it with its line coming in sideways);
- **78 geometry checks, 0 failed** in a real browser at a 390px phone viewport, **414 consistency checks,
  0 failed** and **10 pixel checks, 0 failed** in dark and light mode, with **no clipped text** in six
  families;
- **177 existing assertions, 0 failed** (link 28, zoom 24, combine 18, space 23, badlink 28, badload 11,
  sidefamily 27, anchoring 18), the 4,260-operation sweep introduced no violation, and over 250 random
  families and 6 set shapes no box overlaps, no connector runs upward, none crosses a box and none leaves
  the canvas; cyclic and 120-generation families still terminate.

Three assertions were restated rather than loosened: `sidefamily` previously required a married brother's
couple to be drawn in the *same column* as his parents and each of a wife's parents' children to be within
half a box of them — that is not possible once a family's children share one run, so those checks now state
the requested rule instead (the couple is drawn inside its own family's run, and a parent is drawn between
its own children rather than under the family it married into). Everything `sidefamily` was written to
protect — the couple not being dragged under the wife's parents, her family set beside them, the children
under their own parents — still passes.

## 2026-10-10 — Each person fills their own cell, so a couple stops looking like a half-empty box

### Changed
- **The two people in a couple now fill their box.** Before, each person's card hugged its own text and sat
  at the top of the box: one card came out taller than the other, the names were stranded at the top and the
  rest of the box was empty — which read as the tree glitching out. Both cards are now exactly as tall as the
  box's inside, so the pair is a tidy two-cell block and every box in a row is the same height.
- **A card is now the same colour as a single person's box** (`--card`, with a 1px outline), instead of a
  darker tint: on one row a person on their own and a person in a couple now look like the same thing drawn
  once or twice, rather than two different kinds of box.
- **The name is centred in its card**, so a one-line name sits level with a two-line one beside it.
- **The marriage bar moved down to the middle of the box** (it was 17px below the top, which on the taller
  card read as a stray dash). It now sits in the middle of the 10px gap between the two cards.

Measured on the rendered page (headless Chrome, 390px-wide phone viewport, six families, both colour
schemes):
- **414 consistency checks, 0 failed** — every card in every couple is the same height as its partner, fills
  the box's inside exactly (78px of an 84px box), is flush with the box's top and bottom, carries the same
  fill as a single person's box, has its name centred, and the marriage bar is centred in the gap between
  the two cards and on the vertical middle of the box;
- **78 geometry checks, 0 failed** and **0 clipped text** — every connector still leaves and arrives on the
  right person's card, and long names still wrap instead of being cut;
- **10 pixel checks, 0 failed** in dark and light mode — each card is still filled and ringed and the line's
  last pixel still sits on the target card's top edge;
- **177 Node assertions, 0 failed** (link 28, zoom 24, combine 18, space 23, badlink 28, badload 11,
  sidefamily 27, anchoring 18), the 4,260-operation sweep introduced no violation, and over 250 random
  families and 6 set shapes nothing overlaps, no connector runs upward and none crosses a box.

## 2026-10-10 — Each person in a couple sits in their own card, so a line can be seen to touch one of them

### Changed
- **A box that holds a couple now draws each person in their own card**, joined by a short marriage bar,
  instead of two names loose in one box. Each card has its own outline and a slightly darker fill, so the
  pair reads as **two separate people at a glance** — and the line that arrives at the box can be seen to
  land on **one** person's card. On the couple in the reported tree (`Rinku Singh` + `Maninder Kaur
  Singh`) the drop from `Parmjit Singh` used to reach the middle of the box; it now ends on **Maninder
  Kaur Singh's** own card, measured from the rendered pixels on a 390px-wide phone at 87% zoom.
- **The connector reaches the card itself**, not just the edge of the box: a couple's box reserves only 2px
  above the cards, so the line ends exactly on the top edge of the person's card.
- **Everything else is where it was.** The card is drawn with `outline`, which takes up no space, so the
  canvas, box widths, wrapping, row spacing and every connector position are unchanged (1050×896 for the
  23-person family, opening at 78%) and no text is clipped.

Verified in a real browser — headless Chrome at a 390px-wide phone viewport, both colour schemes:
- the rendered markup was measured, not modelled: **78 geometry checks, 0 failed** — every connector's two
  ends fall inside the right person's own card, and a line shared by both parents still leaves the middle
  of the pair;
- **10 pixel checks, 0 failed** — each card is filled and ringed (its outline and fill colours are present
  in 33–72% of the band sampled along its edges and face), the marriage bar is inked between the cards, and
  the line's last pixel sits on the target card's top edge;
- **no clipped text** anywhere in six families (the card adds no inset, so a long name wraps as before),
  and the canvas, scale and card widths are identical to the previous build.

The existing suites still pass: link 28, zoom 24, combine 18, space 23, badlink 28, badload 11,
sidefamily 27 = **159 assertions, 0 failed**, plus the 18 connector-anchoring assertions; the
4,260-operation sweep introduced no violation; cyclic and 120-generation families terminate; over 250
random families (2,325 connectors) and 6 set shapes nothing overlaps, no connector runs upward and no
connector crosses a box it does not join.

## 2026-10-10 — A connector points at the person it belongs to, not at the couple

### Fixed
- **A parent's line into a box that holds a couple no longer lands between the two names.** Every
  connector used to be drawn from the middle of the parent's box to the middle of the child's box, so a
  line belonging to **one** spouse arrived between the pair — and with both names under one line the
  family above read as **the parents of the couple**, when they are only the parents of one of them.
  A connector now **leaves the name of the parent and arrives at the name of the child**, measured on
  the name's own column (the column sits between the photo on the left and the ▾ button on the right,
  so a name's place is measured from that). On the couple box in the reported tree — `Rinku Singh` and
  `Maninder Kaur Singh` — the line from `Parmjit Singh` used to land on the box centre, four pixels
  short of where the two names meet; it now lands on the middle of **Maninder Kaur Singh's** own name,
  so the line visibly belongs to her.
- **A line both parents share still leaves the middle of the pair.** When the two people in the box are
  both the child's parents the two ends average out, so the couple's own line down to their children is
  unchanged — the change only separates the one-parent case from the two-parent case.

Verified: 18 new assertions on the rendered markup — every connector's two ends land inside the right
person's own name column, and nearer that person than anyone else in the box — on the reported family
and on a couple in every box. The 159 existing assertions still pass (link 28, zoom 24, combine 18,
space 23, badlink 28, badload 11, sidefamily 27); the 4,260-operation sweep is unchanged; over 250
random families (2,325 connectors) and 6 set shapes, nothing overlaps, no connector runs upward and no
connector crosses a box it does not join.

## 2026-10-10 — Brothers and sisters share a row, and a family sits above its children

### Fixed
- **A brother or sister who married into a family that goes back further no longer leaves the rest of
  the family a row higher.** The married sibling is drawn deep in the other family's line, and the
  unmarried brothers and sisters used to stay where their own parents left them, so the family looked
  split — and the parents sat a row above the sibling who stayed home while their married child was
  drawn rows below. Now **every child of a family is drawn on one row**, and the parents are drawn on
  the **row just above their children**, following them down. Measured on a family where the son marries
  a girl whose line goes back two more generations: the brothers and sisters were spread over **1 row,
  now 0** — son, his wife and his sister share a row, with the parents directly above them.
- **A girl's parents are no longer left rows up the page.** Even when their own parents are recorded — so
  they have a fixed generation to sit on — the parents now move down to the row above the couple their
  child married, one generation at a time, instead of staying where they were with a long line reaching
  down to their child.

The two rules feed each other (a family that moves down moves its own parents down, which moves their
brothers and sisters), so they are repeated until nothing moves. A link that loops back on itself
cannot push a box past its own row, so a saved tree with a crossed link still draws and still finishes.

Verified on the exact bytes shipped: link 28, zoom 24, combine 18, space 23, badlink 28, badload 11,
sidefamily 27 — **159 assertions, 0 failed**; the 4,260-operation fuzz sweep introduced no violation;
cyclic and 120-generation families terminate; nothing overlaps, nothing goes upward and nothing is
drawn outside the canvas; the 23-person family is unchanged at **1050×896**.

## 2026-10-10 — A new branch goes down the page, not up it

### Fixed
- **A relative who arrives with a family of his own is no longer dragged across into it.** Adding a
  brother with a wife, children **and her parents** used to shuffle your own family sideways and file
  everyone into the other family's columns — the brother was hung under *her* parents instead of his
  own, and his children ended up beneath the grandparents' box. Measured on that family: his box used
  to be drawn **374px out to the side**, under her parents; now it is **straight below his parents**.
  A child used to be drawn **449px from under its own parents**, under the grandparents' box; now every
  child hangs under its parents. Her family is set **beside** yours — clear of every box of your own
  family, with her brother under her parents — instead of being threaded through it.
- **The same holds a generation down: your children's in-laws.** When a child marries and the spouse's
  parents (and their other children) are recorded, the child's couple used to be drawn **374px out**
  under those in-laws and a grandchild **449px away** under the great-grandparents' box; now the
  child's couple is **straight below you**, each grandchild **hangs under its own parents**, and the
  in-laws are set **aside as their own little branch**, with the spouse's brother under them.
- **A family that marries into another is now laid out right beside the couple it joins**, inside their
  parents' span, instead of at the far end of the page — so the two halves of a related family stay
  together and the connecting lines stay short. Across 40 generated families with marriages at every
  depth the average sideways drift of a connector fell from **425px to 365px**, with nothing overlapping
  and nothing drawn outside the canvas.
- Each family is laid out as its own **block**: a box is drawn above its children and centred on them,
  and each child stays under its parent, so a branch reads straight down the page. A family that joins
  by marriage is placed next to the one it joins rather than between its rows. (A wife's parents are
  still drawn **above** the couple, as parents are — they are simply kept to the side, out of your own
  family's columns, instead of pulling your brother and his children in with them.)
- A saved tree whose rows do not start at the top (which a link crossed by mistake could produce) is
  now **drawn instead of throwing the tree away** — the layout walks the rows that are actually there.

Same family, same size: on the 23-person family the canvas is **1050×896** and the tree still opens at
**78%** with 9.4px names, exactly as before this change.

## 2026-10-10 — A couple sits side by side in the tree

### Changed
- **Partners are drawn next to each other instead of one above the other.** In a box holding a
  couple each person now gets their own **column**, so the two names sit **side by side**; the box
  makes room by growing **wider** rather than taller. A box only grows taller when a single name is
  too long for its column and wraps.
- Each person's column is as wide as the name column of a box holding one person, so no partner is
  squeezed into half the room. On a phone a couple's box is **194px** wide instead of 122, and a
  single-person box is unchanged at 122.
- A box holding a long marriage chain (up to 10 people) now spreads **across** the width instead of
  stacking ten lines high, so the tree is shorter as well as wider.

Measured on the 23-person family: 9 of 14 boxes hold a couple and are now 194px wide (was 122 flat),
all boxes are 84px tall (was 84 or 96), and the canvas is **1050×896** instead of **708×944**. The
Tree still opens at a readable zoom and **Fit** still shows the whole family at once.

## 2026-10-10 — A link that would break the tree is refused instead

### Fixed
- Linking a relative you had already added could save a link that made the family impossible to
  draw — for instance a son's wife becoming his father's parent, or a great-granddaughter being
  made a brother or sister. The tree then **stopped redrawing**, so it looked frozen and went on
  showing the relationships from before the link. Links like that are now **refused with a message
  naming both people**, nothing is written, and the tree always redraws.
- A family **already saved** with such a link is **repaired when the app opens** — just those links
  are undone, nothing else is touched, and the app says so.
- **Names in a crowded box no longer run into each other.** A box that holds several people gives
  each one their own **column** (and a second line for a long name), so no name is ever drawn over
  another and a parent is never hidden inside their child's box.

### Changed
- The pickers now only offer people who could really hold the place you tapped: never yourself,
  never your partner and never someone already in that place, and never anyone straight up or
  down your own line — so a mis-tap cannot quietly wreck the family.

## 2026-10-10 — The tree opens readable instead of shrunk to a speck

### Changed
- The tree used to open zoomed all the way out so every box fitted, which made the names too
  small to read once the family grew. It now opens at a **readable size** (never below 78%)
  and you **drag** to the rest — **Fit** still shows the whole family at once.
- **Zoomed out, the clutter is hidden.** Below 90% zoom the boxes show **names only**, with
  the dates and nicknames dropped and the names drawn slightly larger, so the wide view stays
  legible. Zoom in and the dates come back.
- Boxes are a little narrower and taller on a phone (122×84) so more of the family fits per
  screen.

Measured on a 23-person family whose two sides are joined by a marriage: names now draw at
about **10px** instead of **5.6px**, with around two thirds of the tree on screen when it
opens and the rest one drag away.

## 2026-10-10 — Link people you already added

### Added
- Someone's card now has a **Link someone already added** section: **Pick a parent / partner /
  child / brother or sister / grandparent / grandchild**, then choose the person from a
  searchable list. No new person is created and nothing is typed twice — the relationship is
  made between two people you already have.
- The card and the tree update immediately afterwards.

### Changed
- The old create-new-person chips now sit under a clear **Add a new person** heading, so it is
  obvious which row adds someone and which one links someone.
- Verified the usual guards still hold when linking: no loops, no self-links, no third parent,
  no duplicate links — each is refused with a message instead of quietly duplicating.

## 2026-10-10 — Drag the tree, pinch to zoom

### Added
- The tree is now a **pannable, zoomable canvas**: **drag** with one finger to move around,
  **pinch** with two fingers to zoom, **− / +** to zoom a step at a time, and **Fit** to jump
  back to the whole family. On a desktop browser the mouse drags and the wheel zooms.
- Panning is clamped, so the family can never be thrown off the screen.

### Changed
- The tree is a fixed-height panel you move around inside instead of a page you scroll, so
  zooming in and sliding sideways both work. A drag no longer opens a person's card by
  accident — only a tap does.

## 2026-10-10 — Room to breathe in the tree boxes

### Changed
- ~~**A couple's names no longer sit side by side and touch.** Each person in a box now gets
  their **own line** inside it, with their dates beside the name, so two names can never
  collide.~~ Superseded: partners are **side by side** again (see the entry at the top). The two
  names still can never collide, because each now gets its own equal-width **column** that clips
  and wraps its own text rather than overlapping its partner's.
- Roomier, more even spacing: column gap 22px (was 16) and row pitch 136px (was 112) on a
  phone, with 44px between one family block and the next.

## 2026-10-10 — Related families are one tree, plus a ⟳ update button

### Added
- **⟳ in the top right, next to ⋮.** Tap it and the app checks for a newer version and
  applies it straight away. (Until now a downloaded update only took effect on the *next*
  launch; launching now says “Update ready – tap ⟳ to apply”.)

### Changed
- **Families joined by a marriage are drawn as one tree.** Each blood family used to get its
  own block, so a couple whose two sides were both recorded was drawn twice and their two
  families sat apart. People are now grouped into couples first, and a couple keeps the
  parents from **both** sides — so the whole related family becomes one diagram and **nobody
  is drawn twice**.
- A family only stays a separate block when there is genuinely no relationship between them.
- Because a combined tree is wider, the Tree still opens **fitted to the screen**. When it is
  too wide to read at a glance the hint says so — tap **+** to zoom in, or **Everyone** for
  readable names.

## 2026-10-10 — The tree fits a phone and shows every branch

### Fixed
- **The tree is a tree again, and the whole family is in it.** The Tree was drawn on one
  canvas about **4.5x wider than a phone screen**, so only the first branch was visible
  and the rest — including relatives who joined by marriage — sat off to the right. Each
  root family is now laid out on its own and **stacked vertically**, so the canvas is only
  as wide as the widest family instead of the sum of all of them.

### Changed
- Boxes are sized for a phone on narrow screens (132x66 instead of 176x72), and the Tree
  **auto-fits the remaining width** when it opens. A 23-person family now draws at about
  **80% scale, all at once**, with nothing clipped and no overlapping boxes.
- **Everyone** — an indented list of the whole family that never scrolls sideways — is
  still one tap away beside **Map**. **Fit**, **−** and **+** zoom the Map, and
  **Expand all** / **Collapse** fold branches in either view.

## 2026-10-10 — The tree always shows everyone

### Fixed
- **Everyone is visible in the Tree again.** The Tree was opening folded, so only the
  top-level people were drawn and most of the family (brothers, sisters, cousins) looked
  missing. The Tree now opens **fully expanded**, so every person in your tree is on
  screen — including people who are only linked as someone's partner, and anyone whose
  parent isn't recorded. Folding is still available, but only when you ask for it.

### Changed
- The **▾ / ▸** toggle now starts at ▾ (open); **Collapse** folds the whole tree and
  **Expand all** opens it again.

## 2026-10-10 — Easier relationships & a calmer tree

### Added
- **Children in the edit screen.** The Add/Edit person screen now has Parents,
  Partners **and Children**, so a person's whole immediate family can be set up in one
  go. Removing a child unlinks it from that person.
- **Expand all / Collapse** buttons on the Tree, plus a per-person ▸ / ▾ toggle that
  shows how many people are hidden under it.

### Changed
- ~~**The Tree opens collapsed.**~~ Superseded: the Tree now opens expanded so everyone
  is visible. See the entry above.

## 2026-10-10 — Faster entry, version-safe saves & a clearer tree

### Added
- **Save & another** button when adding a person, so you can enter several people in a
  row without reopening the form.
- **Enter now saves** the Add/Edit screen from any field (except Notes), and the Name
  field is focused automatically.

### Changed
- The Add/Edit screen is tidier — Name / Nickname, then Born / Died, then Notes, with
  the photo picker moved below — so adding someone takes fewer taps.
- The Tree shows **both** people in a couple with their years.
- The People list shows both parents with their years, e.g. `Child of Sam 1950– & Ada 1948–`.
- **Siblings are listed oldest to youngest.**

### Fixed
- Restoring a backup saved in the older `{ people, notes }` shape now brings the notes
  back as well.
- Backup files carry a version stamp and import tolerantly across versions.

## 2026-10-10 — Nicknames & a real tree

### Added
- **Nicknames**, shown beside the name everywhere and included in search and backups.
  A note like `John "Jack" Smith` is split into name + nickname.
- **Brother / Sister** when adding a relative, plus **siblings**, **grandparent** and
  **grandchild** on the Connect people screen — so more than just parent/partner/child.
- **A real tree.** The Tree tab draws a branching diagram — a box for each person
  (with photo and nickname) joined by connector lines — that scrolls and zooms.

## 2026-10-10 — Photos & richer relationships

### Added
- **A photo for each person** (shrunk on the device), shown on the person view and in
  the People list.
- **Edit any time** — a ✎ button on every People-list row.
- **More relatives shown** — Parents, Partners, Children, Siblings, Grandparents,
  Grandchildren, Aunts & Uncles, Nieces & Nephews and Cousins.

## 2026-10-10 — US date format

### Added
- Dates can be entered as **`MM/DD/YYYY`** (for example `01/13/1985`) alongside
  `YYYY`, `YYYY-MM` and `YYYY-MM-DD`.
