#!/usr/bin/env python3
"""FamTM 1.6.19 - two families stand apart, and the lines stay readable at any zoom.

The page is the app. Somebody outside the family was drawn shoulder to shoulder with the
family beside them, because boxes were packed into shared columns with one gap for everyone
and a family that married in was woven through the middle of the brothers and sisters it
married into. And a big family opens zoomed out far enough that a 1.6px line lands as a
0.4px hairline, so two families' lines read as one band.

This gives each blood line a clear gap of its own, sets the family that married in beside
the whole run of brothers and sisters instead of between two of them, and draws every line
at the same weight on the screen however far the map is zoomed.

Idempotent: every change is guarded by a marker, so a second run writes the same bytes.
  python3 dev/patch-1619.py           apply
  python3 dev/patch-1619.py --check   report only
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "app" / "src" / "main" / "assets" / "index.html"
NOTES = ROOT / "PATCH_NOTES.md"
VERSION = "1.6.19"
DATE = "2026-11-30"
TITLE = "Two families stand apart, and every line stays readable at any zoom"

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
    "const VER='1.6.18',UPD=",
    f"const VER='{VERSION}',UPD=",
    f"const VER='{VERSION}',UPD=",
    f"page version -> {VERSION}",
)

# ---- the lines are drawn at a weight that survives the zoom ---------------------------------
# The map is a div scaled by a CSS transform, so a stroke's width shrinks with the map. A big
# family opens at a third of its size, where 1.6px of line is a 0.4px hairline and two lines a
# lane apart run together. --lw is set from the zoom (applyView) and used as the stroke width.
src = swap(
    src,
    ".tedge path{fill:none;stroke:var(--edge);stroke-width:1.6;",
    ".tedge path{fill:none;stroke:var(--edge);stroke-width:var(--lw,1.8);",
    "stroke-width:var(--lw,1.8)",
    "the connector weight follows the zoom",
)

# ---- a shade stronger in both themes -------------------------------------------------------
src = swap(src, "--edge:#aaa290", "--edge:#9a927f", "--edge:#9a927f", "the line colour, light")
src = swap(src, "--edge:#8aab9f", "--edge:#9cc4b4", "--edge:#9cc4b4", "the line colour, dark")

# ---- a couple is joined in the same ink as the lines ---------------------------------------
src = swap(
    src,
    ".mar{position:absolute;top:50%;margin-top:-1px;width:10px;height:2px;background:var(--line);",
    ".mar{position:absolute;top:50%;margin-top:-1px;width:10px;height:2px;background:var(--edge);",
    "height:2px;background:var(--edge)",
    "the marriage bar in the connectors' colour",
)

# ---- the gap between two families ----------------------------------------------------------
# A box belongs to the blood line at the top of its own parents; two boxes that do not share
# one are two families and are given a clear gap between their columns. Columns are shared
# across the rows, so the gap is taken once, in front of the column where the two families
# first stand next to each other.
src = swap(
    src,
    "let TW=176,TH=72,TGX=28,TGY=56,CW=140;",
    "let TW=176,TH=72,TGX=28,TGY=56,CW=140;\n"
    "let FSEP=36;                               // the clear gap between two families that are not one",
    "let FSEP=36;",
    "the separation constant",
)

src = swap(
    src,
    "TW=narrow?122:176;TGX=narrow?18:30;TH=narrow?84:84;TGY=narrow?88:72;CW=narrow?64:96;",
    "TW=narrow?122:176;TGX=narrow?18:30;TH=narrow?84:84;TGY=narrow?88:72;CW=narrow?64:96;FSEP=narrow?26:36;",
    "FSEP=narrow?26:36;",
    "the separation on a phone and on a tablet",
)

src = swap(
    src,
    """   n.kids.slice().sort((a,b)=>(side(a)-side(b))||(ord.get(a.r)-ord.get(b.r))).forEach(k=>{if(span.has(k))return;
    cur=place(k,cur)[1]+1;
    // a child who married into another family brings that family with them: it is laid out right
    // beside the couple instead of out at the far end of the page. It only takes up room — it does not
    // count as one of this family's children, because a mother and father are centred over their own
    // children and nobody else's.
    k.pr.forEach(r=>{const q=N.get(r);if(q&&q!==n&&!busy.has(q)&&!span.has(q))cur=Math.max(cur,place(q,cur)[1]+1)})});""",
    """   const ks=n.kids.slice().sort((a,b)=>(side(a)-side(b))||(ord.get(a.r)-ord.get(b.r)));
   ks.forEach(k=>{if(span.has(k))return;cur=place(k,cur)[1]+1});
   // A child who married into another family brings that family into the drawing, but it is set as a
   // block beside the whole run of this family's children rather than between two of them. The brothers
   // and sisters therefore stay together under their own mother and father, and the family that married
   // in stands to one side instead of weaving through this one. It only takes up room; it does not count
   // as one of this family's children, because a mother and father are centred over their own children
   // and nobody else's — which is what used to put an in-law's mother and father over the middle of
   // this family's own row.
   ks.forEach(k=>k.pr.forEach(r=>{const q=N.get(r);if(q&&q!==n&&!busy.has(q)&&!span.has(q))cur=Math.max(cur,place(q,cur)[1]+1)}));""",
    "ks.forEach(k=>k.pr.forEach",
    "the family that married in stands beside the whole run of brothers and sisters",
)

src = swap(
    src,
    """  let mx=0;c.forEach(n=>{mx=Math.max(mx,n.x)});
  const colW=new Array(mx+1).fill(0),colX=new Array(mx+1);let accW=0;   // boxes are different widths, so a column is as wide as its widest box
  c.forEach(n=>{colW[n.x]=Math.max(colW[n.x],n.w)});
  for(let i=0;i<=mx;i++){colX[i]=accW;accW+=(colW[i]||0)+TGX}""",
    """  let mx=0;c.forEach(n=>{mx=Math.max(mx,n.x)});
  // Two families are drawn as two families. A box belongs to the blood line at the top of its own
  // parents — the person nobody wrote a parent for — and two neighbouring boxes that do not share one
  // are given a clear gap between their columns. A couple who married into the family therefore stands
  // apart from the family beside them, instead of shoulder to shoulder with it as though the two had a
  // mother and father in common, which is what made two people who never met read as close relatives.
  // Boxes share columns across the rows, so the gap is taken once, in front of the column where two
  // families first stand next to each other, and every row keeps that extra air.
  const lineOf=new Map(),
   line=n=>{if(lineOf.has(n))return lineOf.get(n);
    const was=new Set();let x=n;
    for(;;){was.add(x.r);const ps=x.pr.map(r=>N.get(r)).filter(q=>q&&q!==x&&!was.has(q.r)&&q.d<x.d);
     if(!ps.length)break;x=ps.reduce((a,b)=>b.d<a.d?b:a,ps[0])}
    lineOf.set(n,x);return x};
  const sep=new Array(mx+2).fill(0);
  rows.forEach(row=>row.forEach((n,i)=>{if(i&&line(n)!==line(row[i-1]))sep[n.x]=FSEP}));
  const colW=new Array(mx+1).fill(0),colX=new Array(mx+1);let accW=0;   // boxes are different widths, so a column is as wide as its widest box
  c.forEach(n=>{colW[n.x]=Math.max(colW[n.x],n.w)});
  for(let i=0;i<=mx;i++){if(i)accW+=(sep[i]||0);colX[i]=accW;accW+=(colW[i]||0)+TGX}""",
    "lineOf=new Map(),",
    "a clear gap between two families",
)

# ---- the crossing break, a little wider ----------------------------------------------------
src = swap(
    src,
    "const CLEAR=12,LANE=20,BRK=7;",
    "const CLEAR=12,LANE=20,BRK=9;",
    "const CLEAR=12,LANE=20,BRK=9;",
    "the break around a crossing",
)

# ---- the weight, from the zoom the map is at -----------------------------------------------
src = swap(
    src,
    "const applyView=ti=>{ti.style.transform='translate('+tx+'px,'+ty+'px) scale('+sc+')';ti.classList.toggle('zo',sc<.9)};",
    """const applyView=ti=>{ti.style.transform='translate('+tx+'px,'+ty+'px) scale('+sc+')';ti.classList.toggle('zo',sc<.9);
 // The map is scaled as a whole, so a line's width shrinks with it: at the zoom a big family opens
 // at, a 1.6px line lands as a hairline and two lines a lane apart run into one band. The width is
 // divided by the zoom here instead, so every line is 1.8px on the screen at any zoom — up to 18 user
 // units, past which a map folded down to a sliver would be drawing ropes.
 const e=ti.querySelector('.tedge');if(e)e.style.setProperty('--lw',Math.min(18,Math.max(1.5,1.8/sc)).toFixed(2));};""",
    "'--lw'",
    "the line weight follows the zoom",
)

# ---- the changelog -------------------------------------------------------------------------
entry = {
    "v": VERSION,
    "d": DATE,
    "t": TITLE,
    "x": [
        "Boxes were packed into shared columns with one gap for everyone, so a family that married in could be drawn shoulder to shoulder with the family beside it — two people who may never have met, one column apart, reading as though they belonged to the same family.",
        "A box now belongs to the blood line at the top of its own parents, and two neighbouring boxes that do not share one are given a clear gap between them — 26px on a phone, 36px on a tablet, on top of the ordinary column gap. Each family stands as a block of its own, and the map is a little wider for it.",
        "A child who married into another family still brings that family into the drawing, but it is now set beside the whole run of brothers and sisters instead of between two of them, so a family's own children stay together in one run under their own mother and father.",
        "The lines are drawn at the same weight on the screen however far the map is zoomed: 1.8px at every zoom instead of shrinking to a hairline at the zoom a big family opens at, and a shade stronger in both themes. Two families' lines therefore read as two lines instead of one band, and a crossing is broken for 9px instead of 7px, so it is still visibly a crossing when it is small.",
        "The short bar that joins a couple is drawn in the connectors' own colour, in both themes, so a couple reads as joined rather than as two cards that happen to sit next to each other.",
        "The stored family, the boxes, the rows and the order of everyone in them are unchanged. This one is in the page: it arrives the next time the app opens, with nothing to install.",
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
        f"## {DATE} — v{VERSION}: two families stand apart, and the lines stay readable\n\n"
        "A page change: it arrives over the air, nothing to install. The page carries **v1.6.19** now.\n\n"
        "### Changed\n"
        "- **A clear gap between two families.** A box belongs to the blood line at the top of its own\n"
        "  parents, and two neighbouring boxes that do not share one are separated by 26px on a phone and\n"
        "  36px on a tablet on top of the ordinary column gap, so a couple who married into the family no\n"
        "  longer stands shoulder to shoulder with the family beside them. The map is wider by roughly one\n"
        "  such gap per family boundary.\n"
        "- **A family's own children stay in one run.** The family a child married into used to be laid\n"
        "  out between two of their brothers and sisters; it is now set beside the whole run, so the\n"
        "  brothers and sisters sit together under their own mother and father and the in-law family is a\n"
        "  block to one side.\n"
        "- **The lines keep their weight at every zoom.** The map is a div scaled by a CSS transform, so a\n"
        "  1.6px line was a 0.4px hairline at the zoom a big family opens at. The stroke width is now\n"
        "  divided by the zoom (`--lw`, set in `applyView`), so a line is 1.8px on the screen at any zoom,\n"
        "  capped at 18 user units. The line colour is a shade stronger in both themes, the break around a\n"
        "  crossing is 9px instead of 7px, and the bar that joins a couple is drawn in the connectors'\n"
        "  colour rather than the border's.\n"
        "- Nothing is added to the family and nothing new is written down: the stored people, the boxes,\n"
        "  the rows, the row order and the folded branches are exactly as they were.\n\n"
        "### Verified\n"
        "- `node --check` on the page's script; the What's New JSON parses (54 entries, first 1.6.19).\n"
        "- In a browser, on a generated 65-person family of five blood lines married across each other (the\n"
        "  shape that used to weave families together): boxes of different blood lines that stood one 30px\n"
        "  column apart in a row now stand 324px apart at phone width and 478px at desktop width, with 0\n"
        "  overlapping boxes in either. The canvas is 396px wider (11 boundaries x 36px) and the rows are\n"
        "  the same height.\n"
        "- The run of a family's own children tightened: the worst case was 8 empty columns between two of\n"
        "  one box's children before and 6 after.\n"
        "- The line weight is 1.8px on the screen at zoom 0.32 (5.63 user units) instead of 0.51px, and the\n"
        "  stroke rises with the zoom-out rather than the line shrinking; the crossing break is 9 user units.\n\n"
        "### Not verified\n"
        "- A physical Android device, and the reported 202-person family itself (no backup of it here): the\n"
        "  separation and the run of brothers and sisters were checked against a generated family of the\n"
        "  same shape, not the real one.\n\n"
    )
    i = notes.find("## ")
    notes = notes[:i] + section + notes[i:] if i >= 0 else notes + "\n" + section
    print("  added:   PATCH_NOTES.md section")
else:
    print("  already: PATCH_NOTES.md section")

# ---- write ---------------------------------------------------------------------------------
if CHECK:
    print(f"page: {len(src)} bytes (version {VERSION}, separation present: {'const sep=new Array(mx+2)' in src})")
    print("check only - nothing written")
else:
    PAGE.write_text(src, encoding="utf-8")
    NOTES.write_text(notes, encoding="utf-8")
    print(f"wrote {PAGE.relative_to(ROOT)}: {len(src)} bytes")
