from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# ── Page margins ──────────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Cm(2)
    section.bottom_margin = Cm(2)
    section.left_margin   = Cm(2.5)
    section.right_margin  = Cm(2.5)

# ── Helpers ───────────────────────────────────────────────────────────────────
def add_title(doc, text):
    p = doc.add_heading(text, level=0)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.runs[0]
    run.font.size = Pt(24)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)

def add_h1(doc, text):
    p = doc.add_heading(text, level=1)
    run = p.runs[0]
    run.font.size = Pt(16)
    run.font.color.rgb = RGBColor(0x16, 0x21, 0x3E)

def add_h2(doc, text):
    p = doc.add_heading(text, level=2)
    run = p.runs[0]
    run.font.size = Pt(13)
    run.font.color.rgb = RGBColor(0x0F, 0x3D, 0x6B)

def add_body(doc, text):
    p = doc.add_paragraph(text)
    p.runs[0].font.size = Pt(11) if p.runs else None

def add_code(doc, text):
    """Monospace block."""
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = "Courier New"
    run.font.size = Pt(9)
    p.paragraph_format.left_indent = Inches(0.4)
    # light grey shading
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'),   'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'),  'F2F2F2')
    pPr.append(shd)

def add_colored_cell(cell, text, bg_hex, fg_hex="FFFFFF", bold=False):
    cell.text = text
    run = cell.paragraphs[0].runs[0]
    run.font.bold = bold
    run.font.color.rgb = RGBColor(
        int(fg_hex[0:2], 16), int(fg_hex[2:4], 16), int(fg_hex[4:6], 16))
    run.font.size = Pt(10)
    cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd  = OxmlElement('w:shd')
    shd.set(qn('w:val'),   'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'),  bg_hex)
    tcPr.append(shd)

def add_bullet(doc, text, bold_prefix=None):
    p = doc.add_paragraph(style='List Bullet')
    if bold_prefix:
        run = p.add_run(bold_prefix)
        run.bold = True
        run.font.size = Pt(11)
        p.add_run(text).font.size = Pt(11)
    else:
        run = p.add_run(text)
        run.font.size = Pt(11)

def divider(doc):
    doc.add_paragraph("─" * 70)

# ══════════════════════════════════════════════════════════════════════════════
# TITLE
# ══════════════════════════════════════════════════════════════════════════════
add_title(doc, "3×3 Rubik's Cube — Complete Solving Guide")
p = doc.add_paragraph("From beginner to confident solver — with colour patterns, diagrams & algorithms")
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.runs[0].font.italic = True
p.runs[0].font.color.rgb = RGBColor(0x55, 0x55, 0x55)
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 1 — UNDERSTANDING THE CUBE
# ══════════════════════════════════════════════════════════════════════════════
add_h1(doc, "PART 1 — Understanding the Cube")

add_h2(doc, "Standard Face Colors")

# Color reference table
table = doc.add_table(rows=7, cols=3)
table.style = 'Table Grid'
headers = ["Face", "Abbreviation", "Color"]
hdr_cells = table.rows[0].cells
for i, h in enumerate(headers):
    add_colored_cell(hdr_cells[i], h, "1A1A2E", bold=True)

face_data = [
    ("Up (Top)",    "U", "WHITE",  "FFFFFF", "000000"),
    ("Down (Bottom)","D","YELLOW", "FFD700", "000000"),
    ("Front",       "F", "GREEN",  "009B48", "FFFFFF"),
    ("Back",        "B", "BLUE",   "0046AD", "FFFFFF"),
    ("Left",        "L", "ORANGE", "FF5800", "FFFFFF"),
    ("Right",       "R", "RED",    "B71234", "FFFFFF"),
]
for i, (face, abbr, color_name, bg, fg) in enumerate(face_data, start=1):
    cells = table.rows[i].cells
    cells[0].text = face
    cells[0].paragraphs[0].runs[0].font.size = Pt(10)
    cells[1].text = abbr
    cells[1].paragraphs[0].runs[0].font.bold = True
    cells[1].paragraphs[0].runs[0].font.size = Pt(10)
    cells[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_colored_cell(cells[2], color_name, bg, fg, bold=True)

doc.add_paragraph()

add_h2(doc, "Cube Net (Unfolded View)")
add_code(doc, """
               +-------+
               | W W W |
               | W W W |    <-- TOP (White)
               | W W W |
  +----------+----------+----------+----------+
  | O  O  O  | G  G  G  | R  R  R  | B  B  B  |
  | O  O  O  | G  G  G  | R  R  R  | B  B  B  |   <-- Middle Band
  | O  O  O  | G  G  G  | R  R  R  | B  B  B  |
  +----------+----------+----------+----------+
               | Y  Y  Y |
               | Y  Y  Y |    <-- BOTTOM (Yellow)
               | Y  Y  Y |
               +-------+

  O=Orange  G=Green  R=Red  B=Blue  W=White  Y=Yellow
""")

add_h2(doc, "Move Notation")
# Notation table
nt = doc.add_table(rows=4, cols=2)
nt.style = 'Table Grid'
add_colored_cell(nt.rows[0].cells[0], "Notation", "2C3E50", bold=True)
add_colored_cell(nt.rows[0].cells[1], "Meaning",  "2C3E50", bold=True)
notation_data = [
    ("R  (letter alone)",   "Clockwise 90° turn"),
    ("R' (letter + ')",     "Counter-clockwise 90° turn"),
    ("R2 (letter + 2)",     "180° double turn"),
]
for i, (n, m) in enumerate(notation_data, start=1):
    nt.rows[i].cells[0].text = n
    nt.rows[i].cells[0].paragraphs[0].runs[0].font.name = "Courier New"
    nt.rows[i].cells[1].text = m
doc.add_paragraph()

add_h2(doc, "Piece Types")
add_bullet(doc, "6 Center pieces — 1 color each. They NEVER move relative to each other. They define face color.", "Centers:  ")
add_bullet(doc, "12 Edge pieces — 2 colors each. Sit between two faces.", "Edges:    ")
add_bullet(doc, "8 Corner pieces — 3 colors each. Sit at the intersection of three faces.", "Corners:  ")
add_body(doc, "Total: 6 + 12 + 8 = 26 visible pieces  (+1 hidden internal core)")

# Opposite colors
doc.add_paragraph()
add_h2(doc, "Opposite Face Colors")
opp = doc.add_table(rows=4, cols=2)
opp.style = 'Table Grid'
add_colored_cell(opp.rows[0].cells[0], "Face",     "1A1A2E", bold=True)
add_colored_cell(opp.rows[0].cells[1], "Opposite", "1A1A2E", bold=True)
opp_data = [
    ("WHITE  (U)", "FFFFFF", "000000", "YELLOW (D)", "FFD700", "000000"),
    ("GREEN  (F)", "009B48", "FFFFFF", "BLUE   (B)", "0046AD", "FFFFFF"),
    ("RED    (R)", "B71234", "FFFFFF", "ORANGE (L)", "FF5800", "FFFFFF"),
]
for i, (a, abg, afg, b, bbg, bfg) in enumerate(opp_data, start=1):
    add_colored_cell(opp.rows[i].cells[0], a, abg, afg, bold=True)
    add_colored_cell(opp.rows[i].cells[1], b, bbg, bfg, bold=True)

doc.add_paragraph()
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 2 — THE 7 STEPS
# ══════════════════════════════════════════════════════════════════════════════
add_h1(doc, "PART 2 — The 7-Step Beginner Method")

# ── Step 1 ────────────────────────────────────────────────────────────────────
add_h2(doc, "STEP 1 — White Cross")
add_body(doc, "Goal: Form a white cross on the top face. Each cross edge must also match the centre colour of its adjacent side.")
add_code(doc, """
  Top view (target):          Side check — edges match centres:

       +-------+               G G G   R R R   B B B   O O O
       | . W . |               . G .   . R .   . B .   . O .
       | W W W |               . . .   . . .   . . .   . . .
       | . W . |
       +-------+

  Tip: Find white edge pieces and bring them to the top one by one.

  Useful move — flip an edge from bottom layer:
       F  U  R  U'  R'  F'
""")

# ── Step 2 ────────────────────────────────────────────────────────────────────
add_h2(doc, "STEP 2 — Complete White Face (Corners)")
add_body(doc, "Goal: Insert all 4 white corners so the entire top face is white and each corner's side colours match.")
add_code(doc, """
  Target (top view):             Side view:

       +-------+               G G G   R R R   B B B   O O O
       | W W W |               G G G   R R R   B B B   O O O
       | W W W |               . . .   . . .   . . .   . . .
       | W W W |
       +-------+

  Algorithm — hold unsolved corner at Front-Right-Bottom, repeat until solved:

       R  U  R'  U'    (repeat up to 5 times)

  If corner is stuck in top layer, do R U R' once to pop it out first.
""")

# ── Step 3 ────────────────────────────────────────────────────────────────────
add_h2(doc, "STEP 3 — Middle Layer Edges")
add_body(doc, "Goal: Place the 4 middle-layer edge pieces (they have no yellow sticker).")
add_code(doc, """
  Find a middle edge in the top (U) layer — no yellow on it.
  Rotate U until its front colour matches the front centre.

  Edge goes RIGHT:                Edge goes LEFT:
  ┌───────────────────┐           ┌───────────────────┐
  │   . G .           │           │   . R .           │
  │   . U .           │           │   . U .           │
  └───────────────────┘           └───────────────────┘
   U  R  U'  R'  U'  F'  U  F     U'  L'  U  L  U  F  U'  F'
""")

# ── Step 4 ────────────────────────────────────────────────────────────────────
add_h2(doc, "STEP 4 — Yellow Cross")
add_body(doc, "Goal: Form a yellow cross on the bottom face (colour match not needed yet).")
add_code(doc, """
  Possible starting states (bottom face, looking up at it):

   Dot          L-Shape       Line         Cross (done!)
   . . .        . . .         . . .        . Y .
   . Y .        . Y Y         Y Y Y        Y Y Y
   . . .        . Y .         . . .        . Y .

  Algorithm:   F  R  U  R'  U'  F'

  Dot     → run 3 times
  L-Shape → run 2 times  (orient L so open corner faces top-left: ┘)
  Line    → run 1 time   (orient line horizontally)
  Cross   → skip this step!
""")

# ── Step 5 ────────────────────────────────────────────────────────────────────
add_h2(doc, "STEP 5 — Orient Yellow Cross (Align Edges)")
add_body(doc, "Goal: Rotate the yellow cross edges so each side colour matches its centre.")
add_code(doc, """
  Example — cross edges not aligned:     After fix:

       . Y .                               . Y .
       G Y .           →                  G Y G
       . Y .                               . Y .

  Rotate U layer until 2 adjacent edges match their centres, then:

  Algorithm:   R  U  R'  U  R  U2  R'

  Run once or twice until all 4 cross edges match.
""")

# ── Step 6 ────────────────────────────────────────────────────────────────────
add_h2(doc, "STEP 6 — Position Yellow Corners")
add_body(doc, "Goal: Move yellow corners to their correct positions (they can still be twisted — that's fine).")
add_code(doc, """
  Find a corner that is already in its correct spot (all 3 colours match).
  Hold it at the Front-Right-Top position.

  Algorithm:   U  R  U'  L'  U  R'  U'  L

  Repeat until all 4 corners are in the correct position.
  If no corner is correct to start, run the algorithm once from any position.
""")

# ── Step 7 ────────────────────────────────────────────────────────────────────
add_h2(doc, "STEP 7 — Orient Yellow Corners  (Solve!)")
add_body(doc, "Goal: Twist each yellow corner so yellow faces down. This completes the cube!")
add_code(doc, """
  Hold cube with an unsolved corner at Front-Right-Bottom.

  Algorithm:   R'  D'  R  D    (repeat 2 or 4 times until yellow faces down)

  Then rotate ONLY the D (bottom) layer to bring next unsolved corner
  to Front-Right-Bottom. Repeat.

  !! NEVER rotate the whole cube between corners — only turn the D layer. !!

  Corner twisted:      After x2:        After x4 (solved):

    . . Y               . . .             Y . .
    . . .      →        . . .    →        . . .
    . . .               . . Y             . . .

  When the last corner is done, turn D (or D' or D2) to align the bottom.
  THE CUBE IS NOW SOLVED!
""")

doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 3 — CHEAT SHEET
# ══════════════════════════════════════════════════════════════════════════════
add_h1(doc, "PART 3 — Algorithm Cheat Sheet")

cs = doc.add_table(rows=9, cols=3)
cs.style = 'Table Grid'
add_colored_cell(cs.rows[0].cells[0], "Step",      "1A1A2E", bold=True)
add_colored_cell(cs.rows[0].cells[1], "Goal",      "1A1A2E", bold=True)
add_colored_cell(cs.rows[0].cells[2], "Algorithm", "1A1A2E", bold=True)

cheat = [
    ("Step 1", "White Cross edge flip",     "F  U  R  U'  R'  F'"),
    ("Step 2", "White Corners",             "R  U  R'  U'   ×2–5"),
    ("Step 3", "Middle Edge → Right",       "U  R  U'  R'  U'  F'  U  F"),
    ("Step 3", "Middle Edge → Left",        "U'  L'  U  L  U  F  U'  F'"),
    ("Step 4", "Yellow Cross",              "F  R  U  R'  U'  F'   ×1–3"),
    ("Step 5", "Align Cross Edges",         "R  U  R'  U  R  U2  R'"),
    ("Step 6", "Position Corners",          "U  R  U'  L'  U  R'  U'  L"),
    ("Step 7", "Orient Corners",            "R'  D'  R  D   ×2 or ×4"),
]
for i, (step, goal, alg) in enumerate(cheat, start=1):
    cs.rows[i].cells[0].text = step
    cs.rows[i].cells[0].paragraphs[0].runs[0].font.bold = True
    cs.rows[i].cells[0].paragraphs[0].runs[0].font.size = Pt(10)
    cs.rows[i].cells[1].text = goal
    cs.rows[i].cells[1].paragraphs[0].runs[0].font.size = Pt(10)
    r = cs.rows[i].cells[2].paragraphs[0].add_run(alg)
    r.font.name = "Courier New"
    r.font.size = Pt(10)
    r.font.bold = True

doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 4 — TIPS & PRACTICE PLAN
# ══════════════════════════════════════════════════════════════════════════════
add_h1(doc, "PART 4 — Tips & Practice Plan")

add_h2(doc, "Key Tips")
tips = [
    "Always solve White on TOP — it's easier to track progress visually.",
    "Centres are fixed — they tell you what colour each face is.",
    "If the cube gets scrambled mid-solve, undo your last moves in reverse order.",
    "Practice Steps 1–2 without algorithms first — building intuition is faster long-term.",
    "Average beginner solve: ~2–3 minutes.  With practice: under 1 minute.",
    "Never force a piece — if it won't go in cleanly, you're using the wrong algorithm.",
]
for t in tips:
    add_bullet(doc, t)

doc.add_paragraph()
add_h2(doc, "Practice Plan")

pp = doc.add_table(rows=6, cols=2)
pp.style = 'Table Grid'
add_colored_cell(pp.rows[0].cells[0], "Period",   "2C3E50", bold=True)
add_colored_cell(pp.rows[0].cells[1], "Focus",    "2C3E50", bold=True)
plan = [
    ("Week 1",   "Learn Steps 1–2 (White face) from memory — no peeking"),
    ("Week 2",   "Add Steps 3–4 (Middle layer + Yellow cross)"),
    ("Week 3",   "Complete all 7 steps without looking at the guide"),
    ("Week 4",   "Speed up — aim for under 3 minutes consistently"),
    ("Month 2+", "Learn the CFOP method for advanced, sub-30-second solves"),
]
for i, (period, focus) in enumerate(plan, start=1):
    pp.rows[i].cells[0].text = period
    pp.rows[i].cells[0].paragraphs[0].runs[0].font.bold = True
    pp.rows[i].cells[0].paragraphs[0].runs[0].font.size = Pt(10)
    pp.rows[i].cells[1].text = focus
    pp.rows[i].cells[1].paragraphs[0].runs[0].font.size = Pt(10)

doc.add_paragraph()
divider(doc)
p = doc.add_paragraph("Good luck — and enjoy the solve!")
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.runs[0].font.italic = True
p.runs[0].font.size = Pt(12)
p.runs[0].font.color.rgb = RGBColor(0x0F, 0x3D, 0x6B)

# ── Save ──────────────────────────────────────────────────────────────────────
doc.save("/Users/lana/claude_remote/rubiks_cube_3x3_guide.docx")
print("Done — rubiks_cube_3x3_guide.docx created.")
