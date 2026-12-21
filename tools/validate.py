"""Course-pack validator: checks that every component exists, compiles and is consistent.
Usage (repo root):  python tools/validate.py [--no-pdf]     -> prints a report and writes docs/VALIDATION_REPORT.md"""
import datetime
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
CHECK_PDF = "--no-pdf" not in sys.argv
results = []                       # (section, check, ok, detail)


def check(section, name, ok, detail=""):
    results.append((section, name, bool(ok), detail))


def pdf_pages(p):
    try:
        out = subprocess.run(["pdfinfo", str(p)], capture_output=True, text=True, timeout=30).stdout
        return int(re.search(r"Pages:\s+(\d+)", out).group(1))
    except Exception:
        return 0


# 1. required artefacts per component --------------------------------------------------------
REQUIRED = {
    "00 Syllabus": ["00_Syllabus/24UADPE315_Syllabus.docx", "00_Syllabus/24UADPE315_Syllabus.pdf"],
    "01 Unit notes": [f"01_Unit_Notes/24UADPE315_Notes_Unit{u}.pdf" for u in range(1, 6)] + ["01_Unit_Notes/24UADPE315_Notes_Complete.pdf"]
                     + [f"01_Unit_Notes/src/unit{u}_body.tex" for u in range(1, 6)],
    "02 Presentations": [f"02_Presentations/24UADPE315_PPT_Unit{u}.pdf" for u in range(1, 6)] + [f"02_Presentations/src/24UADPE315_PPT_Unit{u}.tex" for u in range(1, 6)] + ["common/rlbeamer.sty"],
    "03 Question bank": ["03_Question_Bank/24UADPE315_QuestionBank_BTL.pdf", "03_Question_Bank/24UADPE315_QuestionBank_BTL.tex", "03_Question_Bank/24UADPE315_QuestionBank_BTL.json"],
    "04 Projects": ["04_Projects/24UADPE315_Projects.pdf"],
    "05 Lab manual": ["05_Lab_Manual/24UADPE315_LabManual.pdf", "05_Lab_Manual/24UADPE315_LabManual.tex"],
    "06 Notebooks": [f"06_Notebooks/{p.stem}.ipynb" for p in sorted((ROOT / "06_Notebooks/scripts").glob("*.py"))],
    "07 Interview": ["07_Interview_Preparation/24UADPE315_InterviewPrep.pdf"],
    "08 Research": ["08_Research_Ideas/24UADPE315_ResearchIdeas.pdf"],
    "09 Assignments": ["09_Assignments/24UADPE315_Assignments_All_Units.pdf"],
    "10 Career": ["10_Career_Launchpad/24UADPE315_CareerLaunchpad.pdf"],
    "11 Quizzes": ["11_Quizzes/24UADPE315_Quizzes_All_Units.pdf", "11_Quizzes/24UADPE315_Quiz_All_Units.ipynb"],
    "12 Lesson plan": ["12_Lesson_Plan/24UADPE315_LessonPlan.pdf"],
    "14 README & build": ["README.md", "requirements.txt", "build.sh", "pyproject.toml"],
    "15 AI/ML/DL/RL": ["15_AI_ML_DL_RL_Differences/24UADPE315_AI_ML_DL_RL_Differences.pdf", "15_AI_ML_DL_RL_Differences/24UADPE315_PPT_AI_ML_DL_RL.pptx"],
    "16 Job roles": ["16_RL_Job_Roles/24UADPE315_RL_Job_Roles.pdf", "16_RL_Job_Roles/24UADPE315_PPT_RL_Job_Roles.pptx"],
    "17 Three-tier path": ["17_Three_Tier_Learning_Path/24UADPE315_Three_Tier_Learning_Path.pdf", "17_Three_Tier_Learning_Path/24UADPE315_PPT_Three_Tier_Learning_Path.pptx"],
    "18 Problem sets": [f"18_Problem_Sets/24UADPE315_PS{n}.pdf" for n in (1, 2, 3)] + [f"18_Problem_Sets/ps{n}/test_ps{n}.py" for n in (1, 2, 3)],
    "19 Bridge Unit VI": ["19_Bridge_Unit_VI_TD_Learning/24UADPE315_Bridge_Unit_VI_TD_Learning.pdf", "19_Bridge_Unit_VI_TD_Learning/24UADPE315_PPT_Bridge_Unit_VI_TD_Learning.pptx",
                          "19_Bridge_Unit_VI_TD_Learning/24UADPE315_PPT_Bridge_Unit_VI_TD_Learning.pdf", "rlcourse/td.py"],
    "20 Cheat sheet": ["20_Cheat_Sheet/24UADPE315_Cheat_Sheet.pdf", "20_Cheat_Sheet/24UADPE315_Cheat_Sheet.tex"],
    "21 CO attainment": ["21_CO_Attainment/24UADPE315_CO_Attainment.xlsx", "21_CO_Attainment/24UADPE315_Course_Exit_Survey.pdf"],
    "22 Lecture 01 deck": ["22_Lecture01_RL_Foundations/24UADPE315_Lecture01_RL_Foundations.pdf", "22_Lecture01_RL_Foundations/src/24UADPE315_Lecture01_RL_Foundations.tex"],
    "23 Complete RL deck": ["23_RL_Complete_Deck/24UADPE315_RL_Complete_Deck.pdf", "23_RL_Complete_Deck/24UADPE315_RL_Complete_Deck_Handout.pdf",
                            "23_RL_Complete_Deck/src/24UADPE315_RL_Complete_Deck.tex", "23_RL_Complete_Deck/src/rltheme.sty"],
    "Interactive demos": ["docs/index.html", "docs/assets/sanjivani_logo.png"],
    "GitHub Classroom": [".github/classroom/autograding.json", "docs/GITHUB_CLASSROOM.md"],
    "Universal ERP checklist": ["docs/assets/erp_checklist_animated.svg", "tools/build_erp_checklist.py",
                                "docs/erp/ERP_Subject_Material_Submission_Template.pdf", "docs/erp/ERP_Subject_Material_Submission_Template.tex",
                                "docs/erp/ERP_Submission_24UADPE315_Filled.pdf", "docs/erp/ERP_Submission_24UADPE315_Filled.tex",
                                "docs/erp/ERP_Submission_Template.md", "docs/erp/ERP_Submission_24UADPE315_Filled.md"],
    "README graphics": ["docs/assets/stats_animated.svg", "docs/assets/skill_outcome_animated.svg", "docs/assets/student_journey_animated.svg",
                        "docs/assets/syllabus_mindmap_animated.svg", "docs/assets/learning_pathway_animated.svg", "docs/assets/teaching_plan_animated.svg", "docs/assets/assessment_scheme_animated.svg", "docs/assets/ai_ml_dl_rl_animated.svg"]
                       + [f"docs/assets/animations/{g}.gif" for g in ("exp01_eps_greedy_curves", "exp02_ucb_bars", "exp05_policy_evaluation",
                                                                      "exp06_value_iteration_grid", "exp08_gambler_sweeps", "exp09_mc_prediction", "exp11_qlearning_cliff")],
    "Open-source packaging": ["LICENSE", "LICENSE-CONTENT.md", "CHANGELOG.md", "CONTRIBUTING.md", "CITATION.cff", ".zenodo.json",
                              ".github/ISSUE_TEMPLATE/content_error.yml", ".github/pull_request_template.md"],
    "Production code": ["rlcourse/__init__.py", "tests/test_rlcourse.py", ".github/workflows/ci.yml"],
    "Policies": ["docs/COURSE_POLICIES.md", "docs/24UADPE315_CoursePack_SubmissionSheet.pdf", "common/sanjivani_logo.png"],
}
for sec, files in REQUIRED.items():
    missing = [f for f in files if not (ROOT / f).exists()]
    check("Artefacts", sec, not missing, "missing: " + ", ".join(missing) if missing else f"{len(files)} files present")
    if CHECK_PDF:
        for f in files:
            if f.endswith(".pdf") and (ROOT / f).exists() and pdf_pages(ROOT / f) == 0:
                check("Artefacts", f"{f} opens", False, "PDF unreadable")

# 2. confidential material not tracked --------------------------------------------------------
tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.splitlines()
leak = [f for f in tracked if (f.startswith("13_CIA_Papers/") and not f.endswith("README.md")) or f.startswith("18_Problem_Sets/solutions/")]
check("Confidentiality", "CIA papers and PS solutions are not in git", not leak, ", ".join(leak))

# 3. OBE coverage --------------------------------------------------------------------------------
qb = json.loads((ROOT / "03_Question_Bank/24UADPE315_QuestionBank_BTL.json").read_text())
for co in range(1, 6):
    lv = {q["btl"] for q in qb if q["co"] == f"COPE315.{co}"}
    check("OBE coverage", f"QB covers COPE315.{co} at L1-L6", lv == {f"L{i}" for i in range(1, 7)}, f"levels {sorted(lv)}")
from content_quiz import QUIZ          # noqa: E402
from content_lab import LAB            # noqa: E402
check("OBE coverage", "10 quiz questions per unit, each with a valid key", all(len(q) == 10 and all(0 <= x[2] < len(x[1]) for x in q) for q in QUIZ.values()))
check("OBE coverage", "every lab experiment mapped to a CO", all(1 <= e["co"] <= 5 for e in LAB) and {e["co"] for e in LAB} == {1, 2, 3, 4, 5})

# 4. notebooks executed without errors ------------------------------------------------------------
import nbformat                      # noqa: E402
for nbp in sorted((ROOT / "06_Notebooks").glob("*.ipynb")):
    nb = nbformat.read(nbp, as_version=4)
    code = [c for c in nb.cells if c.cell_type == "code"]
    errors = [o for c in code for o in c.get("outputs", []) if o.output_type == "error"]
    executed = all(c.get("execution_count") for c in code)
    check("Notebooks", nbp.name, executed and not errors, "executed, no errors" if executed and not errors else "not executed or has errors")

# 5. README links resolve ---------------------------------------------------------------------------
readme = (ROOT / "README.md").read_text()
links = [l for l in re.findall(r"\]\(([^)#]+)\)", readme) + re.findall(r'src="([^"]+)"', readme) if not l.startswith("http")]
bad = [l for l in links if not (ROOT / l).exists()]
check("README", f"{len(links)} relative links resolve", not bad, ", ".join(bad))

# 6. tests --------------------------------------------------------------------------------------------
for label, env in (("reference implementations (tests/)", {}), ("problem-set autograder vs reference", {"PS_REFERENCE": "1"})):
    import os
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "tests" if not env else "18_Problem_Sets"], cwd=ROOT,
                       capture_output=True, text=True, env={**os.environ, **env})
    last = (r.stdout.strip().splitlines() or [""])[-1]
    check("Tests", label, r.returncode == 0, last)

# report ----------------------------------------------------------------------------------------------
ok = sum(r[2] for r in results)
lines = [f"# Validation Report — 24UADPE315 Reinforcement Learning", "",
         f"Generated by `tools/validate.py` on {datetime.date.today().isoformat()}: **{ok} / {len(results)} checks passed**.", "",
         "| Area | Check | Result | Detail |", "|---|---|---|---|"]
lines += [f"| {s} | {n} | {'PASS' if k else 'FAIL'} | {d} |" for s, n, k, d in results]
(ROOT / "docs" / "VALIDATION_REPORT.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines[2:3]))
for s, n, k, d in results:
    if not k:
        print("FAIL:", s, "-", n, "-", d)
sys.exit(0 if ok == len(results) else 1)
