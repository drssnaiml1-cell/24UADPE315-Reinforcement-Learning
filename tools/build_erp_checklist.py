"""Build the animated Universal ERP checklist card (Form AIDS/ERP/SM-01) used in README.md and on GitHub Pages.
Usage (repo root): python tools/build_erp_checklist.py  ->  docs/assets/erp_checklist_animated.svg

The status of every row mirrors docs/erp/ERP_Submission_24UADPE315_Filled.tex.
Edit the MATERIALS / STANDARDS lists below and rerun when the course pack changes."""
import pathlib
from html import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "assets" / "erp_checklist_animated.svg"
FONT = "'Times New Roman', Times, 'Liberation Serif', 'TeX Gyre Termes', serif"
MONO = "'DejaVu Sans Mono', Consolas, monospace"
NAVY, NAVY2, GOLD, GOLDL, CRIM, LIGHT, MUTE = "#0B1F4B", "#1D3A75", "#C9A227", "#F6EED3", "#B23A48", "#E8ECF5", "#3F4A5A"

# code, component, count, remark, status ("done" | "lock" | "pending")
MATERIALS = [
    ("00", "Syllabus", "2", "DOCX + PDF", "done"),
    ("01", "Unit Notes", "6", "5 units + volume", "done"),
    ("02", "Presentations", "5", "Beamer + PDF", "done"),
    ("03", "Question Bank", "100", "CO + BTL L1–L6", "done"),
    ("04", "Projects", "8", "rubric + CO map", "done"),
    ("05", "Lab Manual", "10", "+ Exp 11 optional", "done"),
    ("06", "Notebooks / Code", "11", "executed + .py", "done"),
    ("07", "Interview Prep", "33", "25 Q&A + 8 coding", "done"),
    ("08", "Research Ideas", "12", "with references", "done"),
    ("09", "Assignments", "5", "CO + BTL + due dates", "done"),
    ("10", "Career Launchpad", "1", "certs · hackathons", "done"),
    ("11", "Quizzes", "5", "50 MCQs + key", "done"),
    ("12", "Lesson Plan", "15", "weeks · 45 lectures", "done"),
    ("13", "CIA Papers & Keys", "3", "HoD only · git-ignored", "lock"),
    ("14", "README & Build", "5", "MIT + CC BY 4.0", "done"),
    ("15+", "Enrichment", "8", "folders 15–22", "done"),
]
STANDARDS = [
    ("Numbered NN_Component folders", "done"),
    ("CourseCode_Component_Unit file names", "done"),
    ("Source shipped with every PDF", "done"),
    ("README links every folder", "done"),
    (".gitignore hides CIA papers & keys", "done"),
    ("No student personal data", "done"),
    ("Notebooks executed, outputs saved", "done"),
    ("Original content, sources cited", "done"),
    ("CI / validate.py all green", "done"),
    ("Release tag v1.0-2026-27-Odd", "pending"),
]
WORKFLOW = ["Prepare", "Organise", "Commit & Push", "Verify", "Tag Release", "ERP Upload"]

W, H = 1220, 700
CYCLE = 14.0  # seconds per animation loop
parts = []
add = parts.append


def kt(start, length=0.5):
    """keyTimes / values for an element that appears at `start` seconds and stays until the loop ends."""
    a = max(start / CYCLE, 0.0001)
    b = min((start + length) / CYCLE, 0.97)
    return f'keyTimes="0;{a:.4f};{b:.4f};0.97;1"'


def appear(start, length=0.45):
    return (f'<animate attributeName="opacity" values="0;0;1;1;0" {kt(start, length)} '
            f'dur="{CYCLE}s" repeatCount="indefinite"/>')


def tick(cx, cy, start, status, r=10):
    """Animated status mark: drawn check (done), padlock (lock) or hourglass (pending)."""
    if status == "done":
        fill, stroke = NAVY, GOLD
    elif status == "lock":
        fill, stroke = CRIM, "#FFFFFF"
    else:
        fill, stroke = GOLDL, GOLD
    g = [f'<g opacity="0">{appear(start, 0.25)}',
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>']
    if status == "done":
        path = f"M{cx-5},{cy} L{cx-1.5},{cy+4} L{cx+5.5},{cy-4.5}"
        g.append(f'<path d="{path}" fill="none" stroke="{GOLD}" stroke-width="2.6" stroke-linecap="round" '
                 f'stroke-linejoin="round" stroke-dasharray="20" stroke-dashoffset="20">'
                 f'<animate attributeName="stroke-dashoffset" values="20;20;0;0;20" {kt(start + 0.1, 0.35)} '
                 f'dur="{CYCLE}s" repeatCount="indefinite"/></path>')
    elif status == "lock":
        g.append(f'<rect x="{cx-4.5}" y="{cy-1}" width="9" height="6.5" rx="1.2" fill="#fff"/>'
                 f'<path d="M{cx-3},{cy-1} v-2.5 a3,3 0 0 1 6,0 v2.5" fill="none" stroke="#fff" stroke-width="1.6"/>')
    else:
        g.append(f'<path d="M{cx-4},{cy-5} h8 l-8,10 h8 z" fill="none" stroke="{NAVY}" stroke-width="1.5" '
                 f'stroke-linejoin="round"><animateTransform attributeName="transform" type="rotate" '
                 f'values="0 {cx} {cy};0 {cx} {cy};180 {cx} {cy}" keyTimes="0;0.8;1" dur="2s" '
                 f'repeatCount="indefinite"/></path>')
    g.append("</g>")
    return "".join(g)


add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
    f'aria-label="Universal ERP checklist, Form AIDS/ERP/SM-01: 16 material rows, 10 GitHub standards and a six-step submission workflow for 24UADPE315">')
add(f"""<defs>
  <linearGradient id="hdr" x1="0" x2="1"><stop offset="0" stop-color="{NAVY}"/><stop offset="1" stop-color="{NAVY2}"/></linearGradient>
  <linearGradient id="bar" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}"/><stop offset="1" stop-color="#F3D774"/></linearGradient>
</defs>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="#FFFFFF" stroke="#D5DAE6" stroke-width="2"/>
<rect x="1" y="1" width="{W-2}" height="74" rx="16" fill="url(#hdr)"/><rect x="1" y="50" width="{W-2}" height="25" fill="url(#hdr)"/>
<text x="30" y="36" font-family="{FONT}" font-size="27" font-weight="700" fill="#FFFFFF">Universal ERP Checklist · Subject Material Submission (GitHub)</text>
<text x="30" y="61" font-family="{FONT}" font-size="15" fill="#F3D774" letter-spacing="1.5">FORM AIDS/ERP/SM-01 · 24UADPE315 REINFORCEMENT LEARNING · A.Y. 2026–27 ODD · DR S. SATYANARAYANA</text>
<rect x="0" y="74" width="{W}" height="3" fill="{GOLD}"/>""")

# ---------------- section headings
def heading(x, y, letter, text, start):
    return (f'<g opacity="0">{appear(start)}<rect x="{x}" y="{y-15}" width="24" height="20" rx="3" fill="{NAVY}"/>'
            f'<text x="{x+12}" y="{y}" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="700" fill="#fff">{letter}</text>'
            f'<text x="{x+32}" y="{y}" font-family="{FONT}" font-size="16" font-weight="700" fill="{NAVY}" letter-spacing="1">{escape(text)}</text></g>')

add(heading(30, 108, "B", "MATERIAL REGISTER — 16 FOLDERS", 0.2))
add(heading(830, 108, "C", "GITHUB STANDARDS", 0.2))

# ---------------- material register: two columns of 8
t0, dt = 0.5, 0.28
for i, (code, name, count, remark, status) in enumerate(MATERIALS):
    col, row = divmod(i, 8)
    x, y = 30 + col * 395, 124 + row * 46
    start = t0 + i * dt
    bg = GOLDL if status == "lock" else (LIGHT if row % 2 == 0 else "#FFFFFF")
    add(f'<g opacity="0">{appear(start, 0.3)}'
        f'<rect x="{x}" y="{y}" width="380" height="40" rx="7" fill="{bg}" stroke="#D5DAE6"/>'
        f'<rect x="{x+8}" y="{y+9}" width="38" height="22" rx="4" fill="{NAVY}"/>'
        f'<text x="{x+27}" y="{y+25}" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="700" fill="{GOLD}">{code}</text>'
        f'<text x="{x+56}" y="{y+18}" font-family="{FONT}" font-size="15" font-weight="700" fill="{NAVY}">{escape(name)}</text>'
        f'<text x="{x+56}" y="{y+34}" font-family="{FONT}" font-size="12.5" fill="{MUTE}">{escape(remark)}</text>'
        f'<text x="{x+322}" y="{y+26}" text-anchor="end" font-family="{FONT}" font-size="19" font-weight="700" fill="{NAVY2}">{count}</text>'
        f'</g>')
    add(tick(x + 352, y + 20, start + 0.15, status, r=11))

# ---------------- standards
s0 = t0 + len(MATERIALS) * dt + 0.2
for j, (text, status) in enumerate(STANDARDS):
    y = 124 + j * 36.8
    start = s0 + j * 0.22
    add(f'<g opacity="0">{appear(start, 0.3)}'
        f'<rect x="830" y="{y}" width="360" height="31" rx="6" fill="{GOLDL if status == "pending" else LIGHT}" stroke="#D5DAE6"/>'
        f'<text x="862" y="{y+21}" font-family="{FONT}" font-size="14.5" fill="{NAVY}">{escape(text)}</text></g>')
    add(tick(846, y + 15.5, start + 0.1, status, r=9.5))

# ---------------- workflow strip
w0 = s0 + len(STANDARDS) * 0.22 + 0.2
add(heading(30, 520, "D", "SUBMISSION WORKFLOW — THE PROPER WAY", w0))
bw, gap, wy = 172, 25.6, 536
for k, step in enumerate(WORKFLOW):
    x = 30 + k * (bw + gap)
    start = w0 + 0.2 + k * 0.3
    pending = step == "Tag Release"
    dash = ' stroke-dasharray="6 4"' if pending else ""
    add(f'<g opacity="0">{appear(start, 0.3)}'
        f'<rect x="{x}" y="{wy}" width="{bw}" height="52" rx="10" fill="{GOLDL if pending else NAVY}" stroke="{GOLD}" stroke-width="2"'
        f'{dash}/>'
        f'<circle cx="{x+22}" cy="{wy+26}" r="13" fill="{GOLD}"/>'
        f'<text x="{x+22}" y="{wy+31}" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="700" fill="{NAVY}">{k+1}</text>'
        f'<text x="{x+44}" y="{wy+32}" font-family="{FONT}" font-size="16" font-weight="700" fill="{NAVY if pending else "#FFFFFF"}">{escape(step)}</text>'
        f'</g>')
    if k < len(WORKFLOW) - 1:
        ax = x + bw
        add(f'<g opacity="0">{appear(start + 0.2, 0.2)}<path d="M{ax+3},{wy+26} h{gap-8}" stroke="{GOLD}" stroke-width="3"/>'
            f'<path d="M{ax+gap-6},{wy+20} l6,6 l-6,6 z" fill="{GOLD}"/></g>')
# ---------------- progress bar
done = sum(1 for m in MATERIALS if m[4] != "pending") + sum(1 for s in STANDARDS if s[1] == "done")
total = len(MATERIALS) + len(STANDARDS)
pct = round(100 * done / total)
p0, py = s0 - 0.6, 620
add(f'<text x="30" y="{py-8}" font-family="{FONT}" font-size="15" font-weight="700" fill="{NAVY}">Submission readiness</text>')
add(f'<rect x="30" y="{py}" width="1160" height="22" rx="11" fill="{LIGHT}" stroke="#D5DAE6"/>')
add(f'<rect x="30" y="{py}" height="22" rx="11" fill="url(#bar)" width="0">'
    f'<animate attributeName="width" values="0;0;{1160*done/total:.0f};{1160*done/total:.0f};0" '
    f'keyTimes="0;{0.5/CYCLE:.4f};{(w0+1.0)/CYCLE:.4f};0.97;1" dur="{CYCLE}s" repeatCount="indefinite"/></rect>')
add(f'<g opacity="0">{appear(w0 + 1.0)}<text x="1190" y="{py-8}" text-anchor="end" font-family="{FONT}" font-size="15" '
    f'font-weight="700" fill="{NAVY2}">{done} / {total} items · {pct}% · CIA papers held by HoD · release tag at submission</text></g>')

# ---------------- legend & footer
ly = 668
legend = [(NAVY, GOLD, "Done"), (CRIM, "#fff", "Confidential (HoD / Exam Cell)"), (GOLDL, GOLD, "Pending at submission")]
lx = 30
for fill, stroke, label in legend:
    add(f'<circle cx="{lx+8}" cy="{ly}" r="7" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
        f'<text x="{lx+21}" y="{ly+5}" font-family="{FONT}" font-size="13.5" fill="{MUTE}">{label}</text>')
    lx += 60 + 7.2 * len(label)
add(f'<text x="1190" y="{ly+5}" text-anchor="end" font-family="{FONT}" font-size="13.5" fill="{MUTE}">'
    f'Validated by tools/validate.py · Sanjivani University · Dept. of AI &amp; DS</text>')
add("</svg>")

OUT.write_text("\n".join(parts), encoding="utf-8")
print(f"wrote {OUT.relative_to(ROOT)}  ({done}/{total} items, {pct}%)")

# AlgoProfessor letterhead style: ivory paper, gold waves and 3D blocks (tools/letterhead_style.py)
from letterhead_style import restyle  # noqa: E402

restyle(str(OUT))
