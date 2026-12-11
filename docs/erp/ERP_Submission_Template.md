<p align="center"><img src="../assets/sanjivani_logo.png" alt="Sanjivani University" height="60"></p>

<h3 align="center">Sanjivani University, Kopargaon · Department of AI &amp; Data Science</h3>
<h2 align="center">Subject Material Submission — Universal ERP Format (GitHub)</h2>
<p align="center"><b>Form AIDS/ERP/SM-01 · Rev. 1.0</b> · One form per course per semester</p>

---

### A · ERP header & course record

| Field | Entry | Field | Entry |
|---|---|---|---|
| **ERP Ref. No.** | `________` | **Academic Year / Sem** | `2026-27` / ☐ Odd ☐ Even |
| **Faculty Name** | `________` | **Employee ID** | `________` |
| **Designation** | `________` | **Official Email** | `________` |
| **Course Code** | `________` | **Course Title** | `________` |
| **Scheme** | ☐ 24U ☐ 26U ☐ Other | **L–T–P / Credits** | `_-_-_` / `_` |
| **Category** | ☐ PCC ☐ PEC ☐ OEC ☐ BSC ☐ ESC ☐ MDM ☐ VSEC | **Course Type** | ☐ Theory ☐ Theory+Lab ☐ Lab |
| **Class / Div** | ☐ FY ☐ SY ☐ DSY ☐ TY ☐ Final · Div `_` | **Programme** | ☐ B.Tech AI&DS ☐ B.Tech AI&ML ☐ Other |
| **GitHub Repo** | `https://github.com/<user>/<CourseCode>-<Course-Title>` | **Release Tag / Commit** | `v1.0-2026-27-Odd` / `_______` |

### B · Material register (one row per folder)

| Code | Component | Folder | Minimum content | Format | Count | Status |
|:-:|---|---|---|---|:-:|:-:|
| 00 | Syllabus | `00_Syllabus` | Official template, COs + BTL, CO–PO/PSO | DOCX + PDF | | ☐ |
| 01 | Unit Notes | `01_Unit_Notes` | Per unit + complete volume | PDF + source | | ☐ |
| 02 | Presentations | `02_Presentations` | One deck per unit | PPTX + PDF | | ☐ |
| 03 | Question Bank | `03_Question_Bank` | Unit-wise, CO, BTL L1–L6, marks | PDF + source | | ☐ |
| 04 | Projects | `04_Projects` | Problem, dataset, outcome, rubric | PDF | | ☐ |
| 05 | Lab Manual | `05_Lab_Manual` | Aim, theory, algorithm, code, output, viva | PDF + source | | ☐ |
| 06 | Notebooks / Code | `06_Notebooks` | One executed file per experiment | IPYNB / PY | | ☐ |
| 07 | Interview Prep | `07_Interview_Preparation` | Concept Q&A + coding problems | PDF | | ☐ |
| 08 | Research Ideas | `08_Research_Ideas` | Topics with references | PDF | | ☐ |
| 09 | Assignments | `09_Assignments` | Unit-wise, CO + BTL, due dates | PDF | | ☐ |
| 10 | Career Launchpad | `10_Career_Launchpad` | Certifications, hackathons, journals | PDF | | ☐ |
| 11 | Quizzes | `11_Quizzes` | Unit quizzes + answer key | PDF / IPYNB | | ☐ |
| 12 | Lesson Plan | `12_Lesson_Plan` | Week-wise lectures + assessments | PDF | | ☐ |
| 13 | CIA Papers & Keys 🔒 | `13_CIA_Papers` (README only) | **HoD / Exam Cell only — never pushed** | PDF | | ☐ |
| 14 | README & Build | repository root | README, LICENSE, requirements, build script | MD / SH | | ☐ |
| 15+ | Enrichment (optional) | `15_…` onward | Cheat sheet, CO attainment, job roles … | Any | | ☐ |

### C · GitHub standards checklist

- [ ] Folders numbered `NN_Component` exactly as in Section B
- [ ] File names `CourseCode_Component_Unit.ext`, e.g. `24UADPE315_Notes_Unit3.pdf` (no spaces)
- [ ] Every compiled file ships with its source (`.tex` / `.pptx` / `.docx` / `.py`)
- [ ] `README.md` links every folder; logo and course header at the top
- [ ] `.gitignore` excludes CIA papers, keys, solutions and build files
- [ ] No student names, roll numbers, marks or other personal data
- [ ] Notebooks executed with outputs saved; `requirements.txt` provided
- [ ] Content original; books, datasets and images cited; licence stated
- [ ] CI / validation passes (green tick on the last commit)
- [ ] Release tagged `v1.0-<AY>-<Sem>`; release ZIP kept as backup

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
| Sign & date | Sign & date | Sign, seal & date | Entered by, ERP ID & date |
