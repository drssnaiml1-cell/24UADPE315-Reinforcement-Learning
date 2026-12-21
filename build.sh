#!/usr/bin/env bash
# =====================================================================
#  24UADPE315 Reinforcement Learning — course-pack build script
#  Rebuilds every compiled output in the repository from its sources.
#
#  Usage:  ./build.sh            # everything
#          ./build.sh --no-nb    # skip re-executing notebooks (fast)
#
#  Requires: Python 3.10+ (pip install -r requirements.txt), XeLaTeX + latexmk
#  (TeX Live with tcolorbox, pgf, algorithmicx, mathpazo), Node 18+ with
#  npm packages `docx` and `pptxgenjs`, and LibreOffice (soffice) for PDF export.
# =====================================================================
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"
export TEXINPUTS=".:$ROOT/common//:"
export MPLBACKEND=Agg
RUN_NB=1
[[ "${1:-}" == "--no-nb" ]] && RUN_NB=0

latex() {   # latex <dir> <file.tex>
  (cd "$1" && latexmk -xelatex -interaction=nonstopmode -halt-on-error "$2" >/dev/null && latexmk -c "$2" >/dev/null 2>&1 || true)
  [[ -f "$1/${2%.tex}.pdf" ]] || { echo "  !! LaTeX failed: $1/$2"; exit 1; }
  echo "  ok  $1/${2%.tex}.pdf"
}

echo "[1/6] Notebooks (06) — convert scripts to .ipynb and execute"
if [[ $RUN_NB -eq 1 ]]; then python3 tools/py2nb.py 06_Notebooks/scripts/*.py; else echo "  skipped"; fi

echo "[2/6] Generate LaTeX for question bank, quizzes, assignments, lesson plan, projects, interview, research, career, CIA, lab manual"
python3 tools/build_docs.py

echo "[3/6] Unit notes (01)"
for f in 01_Unit_Notes/src/24UADPE315_Notes_*.tex; do latex 01_Unit_Notes/src "$(basename "$f")"; done
mv -f 01_Unit_Notes/src/*.pdf 01_Unit_Notes/

echo "[4/6] Other LaTeX documents (03, 04, 05, 07–13, 20 cheat sheet, 21 exit survey, docs)"
for d in 03_Question_Bank 04_Projects 05_Lab_Manual 07_Interview_Preparation 08_Research_Ideas 09_Assignments 10_Career_Launchpad 11_Quizzes 12_Lesson_Plan 13_CIA_Papers 20_Cheat_Sheet 21_CO_Attainment docs; do
  for f in "$d"/*.tex; do [[ -e "$f" ]] && latex "$d" "$(basename "$f")"; done
done

echo "[4b] Problem sets (18), then modules 15, 16, 17 and Bridge Unit VI (19)"
python3 tools/build_problem_sets.py
for d in 18_Problem_Sets 18_Problem_Sets/solutions; do
  for f in "$d"/*.tex; do [[ -e "$f" ]] && latex "$d" "$(basename "$f")"; done
done

for d in 15_AI_ML_DL_RL_Differences 16_RL_Job_Roles 17_Three_Tier_Learning_Path 19_Bridge_Unit_VI_TD_Learning; do
  for f in "$d"/src/diagrams/*.tex; do
    [[ -e "$f" ]] || continue
    (cd "$d/src/diagrams" && xelatex -interaction=nonstopmode -halt-on-error "$(basename "$f")" >/dev/null)
    pdftoppm -r 220 -png -singlefile "${f%.tex}.pdf" "${f%.tex}"
  done
  for f in "$d"/src/24UADPE315_*.tex; do latex "$d/src" "$(basename "$f")"; done
  mv -f "$d"/src/*.pdf "$d"/
done

echo "[4c] Lecture 01 Beamer deck (22) — pdfLaTeX (Times via mathptmx)"
(cd 22_Lecture01_RL_Foundations/src && latexmk -pdf -interaction=nonstopmode -halt-on-error 24UADPE315_Lecture01_RL_Foundations.tex >/dev/null && latexmk -c >/dev/null 2>&1; rm -f *.nav *.snm *.vrb)
mv -f 22_Lecture01_RL_Foundations/src/24UADPE315_Lecture01_RL_Foundations.pdf 22_Lecture01_RL_Foundations/
echo "  ok  22_Lecture01_RL_Foundations/24UADPE315_Lecture01_RL_Foundations.pdf"

echo "[4d] Complete RL deck (23) — pdfLaTeX, animated slides and one-page-per-slide handout"
(cd 23_RL_Complete_Deck/src
 latexmk -pdf -interaction=nonstopmode -halt-on-error 24UADPE315_RL_Complete_Deck.tex >/dev/null
 latexmk -pdf -jobname=24UADPE315_RL_Complete_Deck_Handout -pdflatex='pdflatex -interaction=nonstopmode -halt-on-error %O "\def\HANDOUT{1}\input{%S}"' 24UADPE315_RL_Complete_Deck.tex >/dev/null
 rm -f *.aux *.log *.out *.toc *.fls *.fdb_latexmk *.nav *.snm *.vrb)
mv -f 23_RL_Complete_Deck/src/24UADPE315_RL_Complete_Deck*.pdf 23_RL_Complete_Deck/
echo "  ok  23_RL_Complete_Deck/24UADPE315_RL_Complete_Deck.pdf (+ handout)"

echo "[5/6] Syllabus (00) DOCX + PDF"
node tools/build_syllabus.js
(cd 00_Syllabus && soffice --headless --convert-to pdf 24UADPE315_Syllabus.docx >/dev/null)

echo "[6a] Unit decks (02) — LaTeX Beamer, Times, tricolour theme (common/rlbeamer.sty)"
for u in 1 2 3 4 5; do
  (cd 02_Presentations/src && latexmk -pdf -interaction=nonstopmode -halt-on-error 24UADPE315_PPT_Unit$u.tex >/dev/null && latexmk -c >/dev/null 2>&1; rm -f *.nav *.snm *.vrb)
  mv -f 02_Presentations/src/24UADPE315_PPT_Unit$u.pdf 02_Presentations/
  echo "  ok  02_Presentations/24UADPE315_PPT_Unit$u.pdf"
done

echo "[6b] Presentations (15, 16, 17, 19) PPTX + PDF"
node tools/build_ppts.js
for d in 15_AI_ML_DL_RL_Differences 16_RL_Job_Roles 17_Three_Tier_Learning_Path 19_Bridge_Unit_VI_TD_Learning; do
  (cd "$d" && for f in *.pptx; do zip -dq "$f" '*/' 2>/dev/null || true; soffice --headless --convert-to pdf "$f" >/dev/null; done)
done

echo "[7] CO attainment workbook, Classroom autograding, README graphics and animations"
python3 tools/build_co_attainment.py      # open once in Excel/LibreOffice to refresh cached formula values
python3 tools/build_classroom.py
python3 tools/build_readme_svgs.py
python3 tools/build_animations.py

echo "[8] Tests and validation"
python3 -m pytest -q
python3 tools/validate.py || true
echo "Done. CIA papers in 13_CIA_Papers/ are git-ignored: submit them to the HoD only."
