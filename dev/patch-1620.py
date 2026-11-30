#!/usr/bin/env python3
"""FamTM 1.6.20 - a baby's age is counted in months.

An age has always been whole years, so the two ages that change fastest were the two the page
could not show: a child of eleven months read "Age 0", and a child a month short of two read
"Age 1". Under two, the age is now the months lived - and a baby who died before their second
birthday reads "Lived 5 months" instead of "Lived 0".

The month only counts once the day of the month has come round, which is the rule the years
already followed; a birth date with no month on it is still counted in years, because there is
no month to count.

Idempotent: every change is guarded by a marker, so a second run writes the same bytes.
  python3 dev/patch-1620.py           apply
  python3 dev/patch-1620.py --check   report only
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "app" / "src" / "main" / "assets" / "index.html"
NOTES = ROOT / "PATCH_NOTES.md"
VERSION = "1.6.20"
DATE = "2026-11-30"
TITLE = "A baby's age is counted in months"

CHECK = "--check" in sys.argv


def swap(src, old, new, marker, what):
    if marker in src:
        print(f"  already: {what}")
        return src
    n = src.count(old)
    if n != 1:
        raise SystemExit(f"!! {what}: the text appears {n} times, expected 1")
    print(f"  changed: {what}")
    return src.replace(old, new, 1)


src = PAGE.read_text(encoding="utf-8")

# ---- the version ---------------------------------------------------------------------------
src = swap(
    src,
    "const VER='1.6.19',UPD=",
    f"const VER='{VERSION}',UPD=",
    f"const VER='{VERSION}',UPD=",
    f"page version -> {VERSION}",
)

# ---- the age, in months under two ----------------------------------------------------------
src = swap(
    src,
    """const age=p=>{if(!yr(p.birth))return'';if(p.death&&!yr(p.death))return'';
 const n=yrs(p.birth,p.death||dayNow());
 return n==null||n<0?'':(p.death?'Lived ':'Age ')+n};""",
    """// 1.6.20 - under two, an age is the months lived. Whole years cannot say the two ages that change
// fastest: a child of eleven months read "Age 0" and a child a month short of two read "Age 1", so
// the page now says the months a baby is, the way anyone does. The month only counts once the day
// of the month has come round, the rule the years already followed, and a birth date with no month
// on it is still counted in years because there is no month to count.
const mons=(a,b)=>{const x=dp(a),z=dp(b);if(!x||!x.y||!z||!z.y||!x.m||!z.m)return null;
 let n=(z.y-x.y)*12+(z.m-x.m);
 if(x.d&&z.d&&z.d<x.d)n-=1;
 return n};
const age=p=>{if(!yr(p.birth))return'';if(p.death&&!yr(p.death))return'';
 const when=p.death||dayNow(),n=yrs(p.birth,when);
 if(n==null||n<0)return'';
 if(n<2){const m=mons(p.birth,when);
  if(m!=null&&m>=0)return (p.death?'Lived ':'Age ')+(m?m+(m==1?' month':' months'):'under a month')}
 return (p.death?'Lived ':'Age ')+n};""",
    "const mons=(a,b)=>",
    "the age in months under two",
)

# ---- the changelog -------------------------------------------------------------------------
entry = {
    "v": VERSION,
    "d": DATE,
    "t": TITLE,
    "x": [
        "An age was always whole years, so the two ages that change fastest were the two the page could not show: a child of eleven months read Age 0, and a child a month short of their second birthday read Age 1.",
        "Under two, the age is counted in months now - Age 7 months, Age 1 month, and under a month for a newborn - which is how anyone says a baby's age. From the second birthday it is the years it always was.",
        "The month only counts once the day of the month has come round, the same rule the years already used, so the count turns on the day it should and not on the 1st. A birth date with no month on it still reads in years, because there is no month to count.",
        "A baby who died before their second birthday reads Lived 5 months instead of Lived 0, which is the same change on the other side of the same line.",
        "Nothing else changes: the same people, the same dates, the same map, and nothing new is written down. This one is in the page: it arrives the next time the app opens, with nothing to install.",
    ],
}
packed = json.dumps(entry, ensure_ascii=False, separators=(",", ":"))
changelog = '<script id="upd" type="application/json">['
if f'"v":"{VERSION}"' in src:
    print("  already: changelog entry")
elif src.count(changelog) != 1:
    raise SystemExit("!! changelog: the list start appears more than once")
else:
    src = src.replace(changelog, changelog + packed + ",", 1)
    print("  added:   changelog entry")

# ---- notes ---------------------------------------------------------------------------------
notes = NOTES.read_text(encoding="utf-8")
if f"## {DATE} — v{VERSION}" not in notes:
    section = (
        f"## {DATE} — v{VERSION}: a baby's age is counted in months\n\n"
        "A page change: it arrives over the air, nothing to install. The page carries **v1.6.20** now.\n\n"
        "### Changed\n"
        "- **Under two, an age is the months lived.** A child of eleven months read *Age 0* and a child a\n"
        "  month short of two read *Age 1* — whole years cannot say the ages that change fastest. They now\n"
        "  read *Age 11 months* and *Age 23 months*, with *Age 1 month* and *under a month* for the first\n"
        "  weeks, and the years from the second birthday on.\n"
        "- **The month turns on the day of the month**, the rule the years already used (a birthday still\n"
        "  to come in the current month is not counted), so the count changes on the right morning. A birth\n"
        "  date with no month on it is still counted in years, because there is no month to count.\n"
        "- **The same on the other side:** someone who died before their second birthday reads *Lived 5\n"
        "  months* instead of *Lived 0*.\n"
        "- Nothing is added to the family and nothing new is written down: it is the same dates, read\n"
        "  differently, on the one screen that prints an age: a person's own page. The list, the birthdays\n"
        "  sheet and the PDF print the dates, and are exactly as they were.\n\n"
        "### Verified\n"
        "- `node --check` on the page's script; the What's New JSON parses (55 entries, first 1.6.20).\n"
        "- `age()` called in the browser with model dates, today being 30 Nov 2026: born 15 Jan 2025 →\n"
        "  *Age 22 months*; born 1 May 2026 → *Age 6 months*; born 20 Nov 2026 → *under a month*; born\n"
        "  1 Oct 2026 → *Age 1 month*; born 10 Feb 2024 → *Age 2*; born 1980 → *Age 46* (no month to count);\n"
        "  born 1 Jan 2025, died 1 Jun 2025 → *Lived 5 months*; born 1950, died 1983 → *Lived 33*.\n\n"
        "### Not verified\n"
        "- A physical Android device. The months are read from the same stored dates as the years, so a\n"
        "  person whose birth is only a year (or a year and a month) is unchanged and was checked only\n"
        "  through the years path.\n\n"
    )
    i = notes.find("## ")
    notes = notes[:i] + section + notes[i:] if i >= 0 else notes + "\n" + section
    print("  added:   PATCH_NOTES.md section")
else:
    print("  already: PATCH_NOTES.md section")

# ---- write ---------------------------------------------------------------------------------
if CHECK:
    print(f"page: {len(src)} bytes (version {VERSION}, months present: {'const mons=(a,b)=>' in src})")
    print("check only - nothing written")
else:
    PAGE.write_text(src, encoding="utf-8")
    NOTES.write_text(notes, encoding="utf-8")
    print(f"wrote {PAGE.relative_to(ROOT)}: {len(src)} bytes")
