"""Build the CO-attainment workbook (NBA/NAAC) for 24UADPE315.
Direct attainment from CIA, capstone and end-semester marks; indirect from the course exit survey;
PO/PSO attainment through the CO-PO matrix. Every result is a live Excel formula.
Usage: python tools/build_co_attainment.py  ->  21_CO_Attainment/24UADPE315_CO_Attainment.xlsx"""
import pathlib
import numpy as np
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "21_CO_Attainment" / "24UADPE315_CO_Attainment.xlsx"
F = "Times New Roman"
NAVY, GOLD, LIGHT, CREAM = "0B1F4B", "C9A227", "E8ECF5", "F6EED3"
thin = Side(style="thin", color="9AA3B5"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
HEAD = dict(font=Font(name=F, bold=True, color="FFFFFF"), fill=PatternFill("solid", fgColor=NAVY),
            alignment=Alignment(horizontal="center", vertical="center", wrap_text=True), border=BOX)
INPUT = dict(font=Font(name=F, color="0000FF"), fill=PatternFill("solid", fgColor="FFFF99"), border=BOX,
             alignment=Alignment(horizontal="center"))
CALC = dict(font=Font(name=F, color="000000"), border=BOX, alignment=Alignment(horizontal="center"))
LINK = dict(font=Font(name=F, color="008000"), border=BOX, alignment=Alignment(horizontal="center"))


def style(c, s):
    for k, v in s.items():
        setattr(c, k, v)


def title(ws, text, sub):
    ws["A1"] = text; ws["A1"].font = Font(name=F, bold=True, size=15, color=NAVY)
    ws["A2"] = sub; ws["A2"].font = Font(name=F, italic=True, size=10, color="3F4A5A")


ITEMS = ([("CIA1-Q1", "CIA", 1, 4), ("CIA1-Q2", "CIA", 2, 4), ("CIA1-Q3", "CIA", 1, 6), ("CIA1-Q4", "CIA", 2, 6), ("CIA1-Q5", "CIA", 3, 5),
          ("CIA2-Q1", "CIA", 4, 4), ("CIA2-Q2", "CIA", 5, 4), ("CIA2-Q3", "CIA", 3, 5), ("CIA2-Q4", "CIA", 4, 6), ("CIA2-Q5", "CIA", 5, 6)]
         + [(f"Capstone-A{u}", "Capstone", u, 20) for u in range(1, 6)]
         + [(f"ETA-Q{u}", "ETA", u, 12) for u in range(1, 6)])
COPO = [[3, 2, 1, 1, 1, 0, 0, 0, 2, 3, 1, 3, 2, 1, 3], [3, 1, 2, 2, 1, 0, 0, 0, 1, 2, 1, 3, 2, 2, 1], [2, 3, 2, 3, 1, 0, 0, 0, 3, 1, 1, 3, 1, 1, 1],
        [1, 2, 3, 3, 3, 0, 0, 0, 3, 3, 1, 2, 1, 3, 3], [2, 3, 3, 1, 3, 0, 0, 0, 2, 2, 1, 2, 2, 2, 3]]
POS = [f"PO{i}" for i in range(1, 13)] + ["PSO1", "PSO2", "PSO3"]
NSTU, FIRST = 120, 6                      # capacity and first student row on the Marks sheet

wb = Workbook()
# ---------------------------------------------------------------- Instructions
ws = wb.active; ws.title = "Instructions"
title(ws, "24UADPE315 Reinforcement Learning — CO Attainment Workbook", "Department of AI & DS, Sanjivani University · Course Professor: Dr S. Satyanarayana, Ph.D., PDF (AI), FARSC")
lines = [
 ("How to use", ""),
 ("1", "Settings: check the threshold, attainment levels, weights and targets (yellow cells)."),
 ("2", "Question Map: confirm each assessment item's CO and maximum marks (taken from the CIA blueprint, capstone scheme and end-semester paper)."),
 ("3", "Marks: replace the 10 DEMO rows with your class (up to 120 students). Leave a cell blank if the student was absent for that item."),
 ("4", "Exit Survey: enter the number of students who chose each rating (1–5) for every CO question."),
 ("5", "Read the results on Item Analysis, CO Attainment and PO Attainment — all cells there are formulas."),
 ("", ""),
 ("Colour code", "Blue text on yellow = input you edit · Black = formula · Green = value linked from another sheet."),
 ("Method", "A student 'achieves' an item when marks ≥ threshold × maximum. For each CO the % of students achieving is averaged over the items mapped to it, separately for internal (CIA + capstone) and external (end-semester) assessment."),
 ("", "Each % is converted to a level 0–3 using the Settings bands. Direct level = internal weight × internal level + external weight × external level."),
 ("", "Indirect level = mean exit-survey rating ÷ 5 × 3. Final CO attainment = direct weight × direct + indirect weight × indirect."),
 ("", "PO/PSO attainment = Σ(CO–PO mapping × CO attainment) ÷ Σ(mapping) over the COs that map to the PO (CO–PO matrix from the syllabus)."),
 ("Assumptions", "Default values (60% threshold; 70/60/50% bands; 70:30 internal:external, matching the syllabus mark split 70:30; 80:20 direct:indirect; target level 2.0) are common NBA practice — change them to your department's policy."),
]
for i, (a, b) in enumerate(lines, start=4):
    ws.cell(i, 1, a).font = Font(name=F, bold=True, color=NAVY); c = ws.cell(i, 2, b); c.font = Font(name=F); c.alignment = Alignment(wrap_text=True, vertical="top")
ws.column_dimensions["A"].width = 14; ws.column_dimensions["B"].width = 120

# ---------------------------------------------------------------- Settings
st = wb.create_sheet("Settings")
title(st, "Settings", "Edit the yellow cells only.")
settings = [("Threshold (fraction of maximum marks)", 0.6, "0%"), ("Level 3 if % students achieving ≥", 0.7, "0%"),
            ("Level 2 if ≥", 0.6, "0%"), ("Level 1 if ≥", 0.5, "0%"), ("Internal weight (CIA + capstone)", 0.7, "0%"),
            ("External weight (end-semester)", 0.3, "0%"), ("Direct weight", 0.8, "0%"), ("Indirect weight", 0.2, "0%"),
            ("Target CO attainment level", 2.0, "0.00")]
for r, (k, v, fmt) in enumerate(settings, start=4):
    st.cell(r, 1, k).font = Font(name=F); c = st.cell(r, 2, v); style(c, INPUT); c.number_format = fmt
st.cell(13, 1, "Check: internal + external weights").font = Font(name=F, italic=True)
c = st.cell(13, 2, "=B8+B9"); style(c, CALC); c.number_format = "0%"
st.cell(14, 1, "Check: direct + indirect weights").font = Font(name=F, italic=True)
c = st.cell(14, 2, "=B10+B11"); style(c, CALC); c.number_format = "0%"
st["B4"].comment = Comment("Common NBA practice: 60% of maximum marks. Change to department policy.", "Course pack")
st.column_dimensions["A"].width = 42; st.column_dimensions["B"].width = 14
S = {k: f"Settings!$B${r}" for r, k in enumerate(["thr", "l3", "l2", "l1", "wint", "wext", "wdir", "wind", "target"], start=4)}

# ---------------------------------------------------------------- Question Map
qm = wb.create_sheet("Question Map")
title(qm, "Question Map", "Assessment items, their CO and maximum marks (from the CIA blueprint, capstone scheme and end-semester paper).")
for j, h in enumerate(["Item", "Assessment", "CO", "Max marks"], start=1):
    style(qm.cell(4, j, h), HEAD)
dv = DataValidation(type="list", formula1='"CIA,Capstone,ETA"', allow_blank=False); qm.add_data_validation(dv)
for i, (name, kind, co, mx) in enumerate(ITEMS, start=5):
    style(qm.cell(i, 1, name), CALC)
    for j, v in ((2, kind), (3, co), (4, mx)):
        c = qm.cell(i, j, v); style(c, INPUT)
    dv.add(qm.cell(i, 2))
for col, w in zip("ABCD", (16, 14, 8, 12)):
    qm.column_dimensions[col].width = w
QFIRST, QLAST = 5, 4 + len(ITEMS)

# ---------------------------------------------------------------- Marks
mk = wb.create_sheet("Marks")
title(mk, "Marks", "One row per student; blank = absent. Item headers, COs and maxima come from Question Map.")
style(mk.cell(3, 1, "CO →"), HEAD); style(mk.cell(4, 1, "Max →"), HEAD); style(mk.cell(5, 1, "Roll No."), HEAD); style(mk.cell(5, 2, "Student name"), HEAD)
mk.cell(3, 2).fill = PatternFill("solid", fgColor=NAVY); mk.cell(4, 2).fill = PatternFill("solid", fgColor=NAVY)
for k in range(len(ITEMS)):
    col = 3 + k; q = QFIRST + k
    c = mk.cell(5, col, f"='Question Map'!A{q}"); style(c, HEAD)
    c = mk.cell(3, col, f"='Question Map'!C{q}"); style(c, LINK)
    c = mk.cell(4, col, f"='Question Map'!D{q}"); style(c, LINK)
rng = np.random.default_rng(315)
for s in range(NSTU):
    r = FIRST + s
    if s < 10:
        style(mk.cell(r, 1, f"DEMO-{s+1:03d}"), INPUT); style(mk.cell(r, 2, f"Demo Student {s+1}"), INPUT)
        ability = rng.uniform(0.45, 0.95)
        for k, (_, _, _, mx) in enumerate(ITEMS):
            val = float(np.clip(np.round(rng.normal(ability, 0.12) * mx * 2) / 2, 0, mx))
            style(mk.cell(r, 3 + k, val), INPUT)
    else:
        for j in range(1, 3 + len(ITEMS)):
            style(mk.cell(r, j), INPUT)
mk.column_dimensions["A"].width = 12; mk.column_dimensions["B"].width = 22
for k in range(len(ITEMS)):
    mk.column_dimensions[L(3 + k)].width = 11
mk.freeze_panes = "C6"
MLAST = FIRST + NSTU - 1

# ---------------------------------------------------------------- Item Analysis
ia = wb.create_sheet("Item Analysis")
title(ia, "Item Analysis", "Students attempting each item and the % achieving the threshold. All formulas.")
for j, h in enumerate(["Item", "Assessment", "CO", "Max", "Attempted", "Achieved", "% achieving"], start=1):
    style(ia.cell(4, j, h), HEAD)
for k in range(len(ITEMS)):
    r = 5 + k; q = QFIRST + k; colL = L(3 + k)
    for j, src in ((1, "A"), (2, "B"), (3, "C"), (4, "D")):
        style(ia.cell(r, j, f"='Question Map'!{src}{q}"), LINK)
    rngm = f"Marks!${colL}${FIRST}:${colL}${MLAST}"
    style(ia.cell(r, 5, f"=COUNT({rngm})"), CALC)
    style(ia.cell(r, 6, f'=COUNTIF({rngm},">="&{S["thr"]}*D{r})'), CALC)
    c = ia.cell(r, 7, f"=IF(E{r}=0,\"\",F{r}/E{r})"); style(c, CALC); c.number_format = "0.0%"
IAF, IAL = 5, 4 + len(ITEMS)
for col, w in zip("ABCDEFG", (16, 13, 7, 8, 11, 11, 13)):
    ia.column_dimensions[col].width = w

# ---------------------------------------------------------------- Exit Survey
es = wb.create_sheet("Exit Survey")
title(es, "Course Exit Survey (indirect assessment)", "Enter how many students chose each rating: 1 = strongly disagree … 5 = strongly agree.")
for j, h in enumerate(["CO", "Statement", "1", "2", "3", "4", "5", "Responses", "Mean rating", "Indirect level (0–3)"], start=1):
    style(es.cell(4, j, h), HEAD)
STATEMENTS = ["I can explain RL primitives and solve multi-armed bandit problems.",
              "I can formulate a decision problem as a Markov decision process.",
              "I can derive and use value functions and Bellman equations.",
              "I can implement dynamic programming to find optimal policies.",
              "I can apply Monte Carlo methods, including off-policy evaluation."]
demo_counts = [[0, 2, 8, 25, 25], [1, 3, 10, 24, 22], [1, 5, 14, 22, 18], [2, 4, 12, 24, 18], [2, 6, 15, 20, 17]]
for u in range(5):
    r = 5 + u
    style(es.cell(r, 1, f"COPE315.{u+1}"), CALC)
    c = es.cell(r, 2, STATEMENTS[u]); c.font = Font(name=F); c.border = BOX; c.alignment = Alignment(wrap_text=True)
    for k in range(5):
        style(es.cell(r, 3 + k, demo_counts[u][k]), INPUT)
    style(es.cell(r, 8, f"=SUM(C{r}:G{r})"), CALC)
    c = es.cell(r, 9, f"=IF(H{r}=0,\"\",SUMPRODUCT(C{r}:G{r},{{1,2,3,4,5}})/H{r})"); style(c, CALC); c.number_format = "0.00"
    c = es.cell(r, 10, f"=IF(H{r}=0,\"\",I{r}/5*3)"); style(c, CALC); c.number_format = "0.00"
es.column_dimensions["A"].width = 12; es.column_dimensions["B"].width = 58
for col in "CDEFGHIJ":
    es.column_dimensions[col].width = 10 if col < "H" else 13
es.cell(11, 1, "Demo counts shown (60 students). Replace with your survey results (see 21_CO_Attainment/…Exit_Survey.pdf).").font = Font(name=F, italic=True, color="3F4A5A")

# ---------------------------------------------------------------- CO Attainment
co = wb.create_sheet("CO Attainment")
title(co, "CO Attainment", "Direct (internal + external) and indirect attainment per course outcome. All formulas.")
hdr = ["CO", "Internal % achieving", "Internal level", "External % achieving", "External level", "Direct level",
       "Indirect level", "Final attainment", "Target", "Attained?", "Gap"]
for j, h in enumerate(hdr, start=1):
    style(co.cell(4, j, h), HEAD)
A = f"'Item Analysis'!$B${IAF}:$B${IAL}"; C = f"'Item Analysis'!$C${IAF}:$C${IAL}"; P = f"'Item Analysis'!$G${IAF}:$G${IAL}"
lvl = lambda x: f'=IF({x}="","",IF({x}>={S["l3"]},3,IF({x}>={S["l2"]},2,IF({x}>={S["l1"]},1,0))))'
for u in range(5):
    r = 5 + u
    style(co.cell(r, 1, f"COPE315.{u+1}"), CALC)
    num = f"SUMPRODUCT(({C}={u+1})*(({A}=\"CIA\")+({A}=\"Capstone\"))*{P})"
    den = f"SUMPRODUCT(({C}={u+1})*(({A}=\"CIA\")+({A}=\"Capstone\"))*({P}<>\"\"))"
    c = co.cell(r, 2, f'=IF({den}=0,"",{num}/{den})'); style(c, CALC); c.number_format = "0.0%"
    c = co.cell(r, 3, lvl(f"B{r}")); style(c, CALC)
    c = co.cell(r, 4, f'=IFERROR(AVERAGEIFS({P},{C},{u+1},{A},"ETA"),"")'); style(c, CALC); c.number_format = "0.0%"
    c = co.cell(r, 5, lvl(f"D{r}")); style(c, CALC)
    c = co.cell(r, 6, f'=IF(OR(C{r}="",E{r}=""),"",{S["wint"]}*C{r}+{S["wext"]}*E{r})'); style(c, CALC); c.number_format = "0.00"
    c = co.cell(r, 7, f"='Exit Survey'!J{5+u}"); style(c, LINK); c.number_format = "0.00"
    c = co.cell(r, 8, f'=IF(OR(F{r}="",G{r}=""),"",{S["wdir"]}*F{r}+{S["wind"]}*G{r})'); style(c, CALC); c.number_format = "0.00"
    c = co.cell(r, 9, f"={S['target']}"); style(c, LINK); c.number_format = "0.00"
    c = co.cell(r, 10, f'=IF(H{r}="","",IF(H{r}>=I{r},"Yes","No"))'); style(c, CALC)
    c = co.cell(r, 11, f'=IF(H{r}="","",H{r}-I{r})'); style(c, CALC); c.number_format = "+0.00;-0.00;0.00"
style(co.cell(11, 1, "Course"), HEAD)
c = co.cell(11, 8, "=IFERROR(AVERAGE(H5:H9),\"\")"); style(c, CALC); c.number_format = "0.00"; c.font = Font(name=F, bold=True)
co.cell(13, 1, "Action plan for any CO not attained (record before the next offering):").font = Font(name=F, bold=True, color=NAVY)
for i in range(5):
    c = co.cell(14 + i, 1, f"COPE315.{i+1}"); c.font = Font(name=F)
    co.merge_cells(start_row=14 + i, start_column=2, end_row=14 + i, end_column=11); style(co.cell(14 + i, 2), INPUT)
    co.cell(14 + i, 2).alignment = Alignment(horizontal="left")
for col, w in zip("ABCDEFGHIJK", (12, 14, 10, 14, 10, 10, 10, 12, 8, 10, 8)):
    co.column_dimensions[col].width = w

# ---------------------------------------------------------------- PO Attainment
po = wb.create_sheet("PO Attainment")
title(po, "PO / PSO Attainment", "CO–PO mapping from the syllabus (3 high, 2 medium, 1 low, blank none) and resulting PO attainment.")
style(po.cell(4, 1, "CO"), HEAD); style(po.cell(4, 2, "CO attainment"), HEAD)
for j, name in enumerate(POS, start=3):
    style(po.cell(4, j, name), HEAD)
for u in range(5):
    r = 5 + u
    style(po.cell(r, 1, f"COPE315.{u+1}"), CALC)
    c = po.cell(r, 2, f"='CO Attainment'!H{r}"); style(c, LINK); c.number_format = "0.00"
    for j, v in enumerate(COPO[u], start=3):
        style(po.cell(r, j, v if v else None), INPUT)
style(po.cell(10, 1, "Attainment"), HEAD); po.cell(10, 2).fill = PatternFill("solid", fgColor=NAVY)
for j in range(3, 3 + len(POS)):
    col = L(j)
    c = po.cell(10, j, f'=IF(SUM({col}5:{col}9)=0,"-",SUMPRODUCT({col}5:{col}9,$B$5:$B$9)/SUM({col}5:{col}9))')
    style(c, CALC); c.number_format = "0.00"; c.font = Font(name=F, bold=True)
po.column_dimensions["A"].width = 12; po.column_dimensions["B"].width = 14
for j in range(3, 3 + len(POS)):
    po.column_dimensions[L(j)].width = 8

for sh in wb.worksheets:
    sh.sheet_view.showGridLines = False
wb.save(OUT)
print("wrote", OUT)
