<p align="center"><img src="../assets/sanjivani_logo.png" alt="Sanjivani University" height="60"></p>

<h3 align="center">Sanjivani University, Kopargaon · Department of AI &amp; Data Science</h3>
<h2 align="center">Subject Material Submission — Universal ERP Format (GitHub)</h2>
<p align="center"><b>Filled for 24UADPE315 Reinforcement Learning</b></p>
<p align="center"><b>Form AIDS/ERP/SM-01 · Rev. 1.0</b> · One form per course per semester</p>

---

### A · ERP header & course record

| Field | Entry | Field | Entry |
|---|---|---|---|
| **ERP Ref. No.** | `________` | **Academic Year / Sem** | 2026-27 / ☒ Odd ☐ Even · Date 11-12-2026 |
| **Faculty Name** | Dr S. Satyanarayana, Ph.D., PDF (AI), FARSC | **Employee ID** | `________` |
| **Designation** | Professor & Research Supervisor, AI & Data Science | **Official Email** | ssatyanarayanaset@sanjivani.edu.in |
| **Course Code** | **24UADPE315** | **Course Title** | **Reinforcement Learning** |
| **Scheme** | ☒ 24U ☐ 26U ☐ Other | **L–T–P / Credits** | 3-0-0 / 3 |
| **Category** | ☐ PCC ☒ PEC ☐ OEC ☐ BSC ☐ ESC ☐ MDM ☐ VSEC | **Course Type** | ☒ Theory ☐ Theory+Lab ☐ Lab |
| **Class / Div** | ☐ FY ☐ SY ☐ DSY ☒ TY ☐ Final · Div `_` | **Programme** | ☒ B.Tech AI&DS ☐ B.Tech AI&ML ☐ Other |
| **GitHub Repo** | https://github.com/drssnaiml1-cell/24UADPE315-Reinforcement-Learning (☒ Public) | **Release Tag / Commit** | `v1.0-2026-27-Odd` / `7cf24c3` · Co-faculty: Nil |

### B · Material register (one row per folder)

| Code | Component | Folder | Minimum content | Format | Count | Status | Remarks |
|:-:|---|---|---|---|:-:|:-:|---|
| 00 | Syllabus | `00_Syllabus` | Official template, COs + BTL, CO–PO/PSO | DOCX + PDF | 2 | ☒ Done | Official format |
| 01 | Unit Notes | `01_Unit_Notes` | Per unit + complete volume | PDF + source | 6 | ☒ Done | 5 units + full volume (53 pp.) |
| 02 | Presentations | `02_Presentations` | One deck per unit | Beamer (LaTeX) + PDF | 5 | ☒ Done | Beamer source + PDF |
| 03 | Question Bank | `03_Question_Bank` | Unit-wise, CO, BTL L1–L6, marks | PDF + source | 100 | ☒ Done | 20 per unit; .tex + .json |
| 04 | Projects | `04_Projects` | Problem, dataset, outcome, rubric | PDF | 8 | ☒ Done | Rubric + CO map |
| 05 | Lab Manual | `05_Lab_Manual` | Aim, theory, algorithm, code, output, viva | PDF + source | 10 | ☒ Done | + Exp 11 (optional) |
| 06 | Notebooks / Code | `06_Notebooks` | One executed file per experiment | IPYNB / PY | 11 | ☒ Done | Executed + .py scripts |
| 07 | Interview Prep | `07_Interview_Preparation` | Concept Q&A + coding problems | PDF | 33 | ☒ Done | 25 Q&A + 8 coding |
| 08 | Research Ideas | `08_Research_Ideas` | Topics with references | PDF | 12 | ☒ Done | With references |
| 09 | Assignments | `09_Assignments` | Unit-wise, CO + BTL, due dates | PDF | 5 | ☒ Done | Due Wk 3, 6, 9, 12, 15 |
| 10 | Career Launchpad | `10_Career_Launchpad` | Certifications, hackathons, journals | PDF | 1 | ☒ Done | Single guide |
| 11 | Quizzes | `11_Quizzes` | Unit quizzes + answer key | PDF / IPYNB | 5 | ☒ Done | 50 MCQs + key |
| 12 | Lesson Plan | `12_Lesson_Plan` | Week-wise lectures + assessments | PDF | 15 | ☒ Done | 15 weeks, 45 lectures |
| 13 | CIA Papers & Keys 🔒 | `13_CIA_Papers` (README only) | **HoD / Exam Cell only — never pushed** | PDF | 3 | ☒ Done | CIA-1, CIA-2, ETA model — to HoD |
| 14 | README & Build | repository root | README, LICENSE, requirements, build script | MD / SH | 5 | ☒ Done | MIT + CC BY 4.0 |
| 15+ | Enrichment (optional) | `15_…` onward | Cheat sheet, CO attainment, job roles … | Any | 8 | ☒ Done | Folders 15–22 |

### C · GitHub standards checklist

- [x] Folders numbered `NN_Component` exactly as in Section B
- [x] File names `CourseCode_Component_Unit.ext`, e.g. `24UADPE315_Notes_Unit3.pdf` (no spaces)
- [x] Every compiled file ships with its source (`.tex` / `.pptx` / `.docx` / `.py`)
- [x] `README.md` links every folder; logo and course header at the top
- [x] `.gitignore` excludes CIA papers, keys, solutions and build files
- [x] No student names, roll numbers, marks or other personal data
- [x] Notebooks executed with outputs saved; `requirements.txt` provided
- [x] Content original; books, datasets and images cited; licence stated
- [x] CI / validation passes (`tools/validate.py`: 49 / 49 checks, 11-12-2026)
- [ ] Release tagged `v1.0-2026-27-Odd` (tag at submission); release ZIP kept as backup

### D · Submission workflow — the proper way

```
1 Prepare ─► 2 Organise ─► 3 Commit & Push ─► 4 Verify ─► 5 Tag Release ─► 6 ERP Upload
```

```bash
git add 01_Unit_Notes/ && git commit -m "Add Unit 3 notes (PDF + LaTeX source)"
git push origin main                                   # 3 · push
git tag -a v1.0-2026-27-Odd -m "Course pack submitted to HoD" && git push --tags   # 5 · tag
```

Step 6: enter the repo URL and release tag in ERP, attach the signed PDF form, and the HoD approves it.
To make changes after approval, commit them, add a line to `CHANGELOG.md`, tag `v1.1`, and resubmit this form with the new tag.

### E · Declaration & approval

I declare that the subject material listed above is original and complete, prepared to the prescribed syllabus and department OBE guidelines, and pushed to the repository and release stated in Section A, and that confidential assessment material has been given only to the HoD / Examination Cell.

**HoD decision:** ☐ Approved ☐ Approved with minor changes ☐ Revise and resubmit by `______` · Remarks: `________`

| Faculty | Course Coordinator | Head of Department | ERP / IQAC Entry |
|:-:|:-:|:-:|:-:|
| Dr S. Satyanarayana · sign & date | Sign & date | Sign, seal & date | Entered by, ERP ID & date |
