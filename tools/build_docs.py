"""Generate LaTeX sources for components 03, 04, 05, 07-13 of the 24UADPE315 course pack.
Run from the repository root:  python tools/build_docs.py
(build.sh then compiles every .tex with XeLaTeX.)"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content_qb import QB, BTL_NAME          # noqa: E402
from content_quiz import QUIZ               # noqa: E402
from content_lab import CORE_LAB as LAB      # noqa: E402  (10 syllabus experiments)

ROOT = pathlib.Path(__file__).resolve().parent.parent
CC = "24UADPE315"
UNITS = {1: "Reinforcement Learning Primitives", 2: "Markov Decision Process", 3: r"Value Functions \& Bellman Equations",
         4: "Dynamic Programming", 5: "Monte Carlo Methods"}
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V"}


def doc(folder, name, doctype, title, subtitle, extra, body, cls="article", landscape=False):
    sec = r"\renewcommand{\thesection}{\arabic{section}}" if cls == "article" else ""
    src = rf"""\documentclass[11pt,oneside]{{{cls}}}
\usepackage{{rlpack}}
{sec}
\setdoctype{{{doctype}}}
\graphicspath{{{{../06_Notebooks/figures/}}}}
\begin{{document}}
\rltitlepage{{{title}}}{{{subtitle}}}{{{extra}}}
{body}
\end{{document}}
"""
    p = ROOT / folder / f"{CC}_{name}.tex"
    p.write_text(src)
    return p


# ---------------------------------------------------------------- 03 Question bank
def question_bank():
    out = [r"\section*{How to use this question bank}",
           r"Every question is tagged with its Course Outcome (CO), Bloom's Taxonomy Level (BTL: L1 Remember, L2 Understand, L3 Apply, L4 Analyse, L5 Evaluate, L6 Create) and indicative marks. Unit-wise coverage tables at the end confirm that every CO is assessed at every level from L1 to L6.",
           r"\tableofcontents\clearpage"]
    for u, qs in QB.items():
        out.append(rf"\section{{Unit {ROMAN[u]}: {UNITS[u]}}}")
        out.append(r"\begin{longtable}{@{}p{0.6cm}p{11.3cm}ccc@{}}\toprule")
        out.append(r"\textbf{No.} & \textbf{Question} & \textbf{CO} & \textbf{BTL} & \textbf{Marks}\\\midrule\endhead")
        for i, (q, co, b, m) in enumerate(qs, 1):
            out.append(rf"U{u}.{i} & {q} & CO{co} & L{b} & {m}\\")
        out.append(r"\bottomrule\end{longtable}")
    # coverage
    out.append(r"\section{Coverage summary}")
    out.append(r"\begin{center}\begin{tabular}{lccccccc}\toprule Unit / CO & L1 & L2 & L3 & L4 & L5 & L6 & Total\\\midrule")
    total = 0
    for u, qs in QB.items():
        cnt = [sum(1 for q in qs if q[2] == b) for b in range(1, 7)]
        total += len(qs)
        out.append(rf"Unit {ROMAN[u]} / COPE315.{u} & " + " & ".join(map(str, cnt)) + rf" & {len(qs)}\\")
    allc = [sum(1 for qs in QB.values() for q in qs if q[2] == b) for b in range(1, 7)]
    out.append(r"\midrule Total & " + " & ".join(map(str, allc)) + rf" & {total}\\\bottomrule\end{{tabular}}\end{{center}}")
    doc("03_Question_Bank", "QuestionBank_BTL", "Question Bank (BTL)", "Question Bank",
        r"Unit-wise, CO- and Bloom's-level tagged",
        rf"{total} questions \textbullet\ COPE315.1--COPE315.5 \textbullet\ Levels L1--L6", "\n".join(out))
    # machine-readable copy
    rows = [dict(id=f"U{u}.{i}", unit=u, co=f"COPE315.{co}", btl=f"L{b}", level=BTL_NAME[b], marks=m, question=q)
            for u, qs in QB.items() for i, (q, co, b, m) in enumerate(qs, 1)]
    (ROOT / "03_Question_Bank" / f"{CC}_QuestionBank_BTL.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))
    return total


# ---------------------------------------------------------------- 11 Quizzes (+ notebook)
def quizzes():
    out = [r"Ten multiple-choice questions per unit (1 mark each). Answer key with brief explanations at the end. An interactive self-check version is provided in \texttt{24UADPE315\_Quiz\_All\_Units.ipynb}.", r"\tableofcontents\clearpage"]
    for u, qs in QUIZ.items():
        out.append(rf"\section{{Quiz {u} --- Unit {ROMAN[u]}: {UNITS[u]}}}")
        out.append(rf"\textit{{CO: COPE315.{u} \textbullet\ Time: 15 minutes \textbullet\ Marks: 10}}")
        out.append(r"\begin{enumerate}[label=\textbf{Q\arabic*.},leftmargin=1.1cm]")
        for q, opts, ans, _ in qs:
            out.append(rf"\item {q}\par\nopagebreak\begin{{tabularx}}{{\linewidth}}{{@{{}}XX@{{}}}}(a) {opts[0]} & (b) {opts[1]}\\ (c) {opts[2]} & (d) {opts[3]}\end{{tabularx}}")
        out.append(r"\end{enumerate}\clearpage")
    out.append(r"\section{Answer keys}")
    for u, qs in QUIZ.items():
        out.append(rf"\subsection*{{Quiz {u}}}\begin{{tabular}}{{@{{}}cl p{{12cm}}@{{}}}}\toprule Q & Ans & Explanation\\\midrule")
        for i, (q, opts, ans, ex) in enumerate(qs, 1):
            out.append(rf"{i} & ({'abcd'[ans]}) & {ex}\\")
        out.append(r"\bottomrule\end{tabular}")
    doc("11_Quizzes", "Quizzes_All_Units", "Quizzes", "Unit Quizzes", "Five quizzes with answer key", r"50 MCQs \textbullet\ one quiz per unit", "\n".join(out))

    import nbformat
    cells = [nbformat.v4.new_markdown_cell(f"# {CC} Reinforcement Learning — Self-check quizzes\nRun the cell of a unit, answer each question with a, b, c or d, and get instant feedback.")]
    cells.append(nbformat.v4.new_code_cell(
        "QUIZ = " + json.dumps({u: [(q, o, a, e) for q, o, a, e in qs] for u, qs in QUIZ.items()}, ensure_ascii=False, indent=0) + "\n\n"
        "def run_quiz(unit, answers=None):\n"
        "    \"\"\"answers: optional string like 'bbacb...' for non-interactive checking.\"\"\"\n"
        "    qs = QUIZ[str(unit)] if str(unit) in QUIZ else QUIZ[unit]\n"
        "    score = 0\n"
        "    for i, (q, opts, ans, ex) in enumerate(qs):\n"
        "        print(f'Q{i+1}. {q}')\n"
        "        for k, o in zip('abcd', opts): print(f'   ({k}) {o}')\n"
        "        a = answers[i] if answers else input('Your answer: ').strip().lower()\n"
        "        ok = a == 'abcd'[ans]; score += ok\n"
        "        print('   ✓ correct' if ok else f\"   ✗ answer is ({'abcd'[ans]}) {ex}\")\n"
        "    print(f'Score: {score}/{len(qs)}')\n"
        "    return score"))
    for u in QUIZ:
        key = "".join("abcd"[a] for _, _, a, _ in QUIZ[u])
        cells.append(nbformat.v4.new_markdown_cell(f"## Quiz {u} — Unit {ROMAN[u]}: {UNITS[u].replace(chr(92), '')}"))
        cells.append(nbformat.v4.new_code_cell(f"# Interactive: run_quiz({u})\n# Answer-key check (instructor):\nrun_quiz({u}, answers='{key}')"))
    nb = nbformat.v4.new_notebook(cells=cells)
    nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    from nbclient import NotebookClient
    NotebookClient(nb, timeout=120, kernel_name="python3").execute()
    nbformat.write(nb, ROOT / "11_Quizzes" / f"{CC}_Quiz_All_Units.ipynb")


# ---------------------------------------------------------------- 09 Assignments
ASSIGN = {
 1: ("Week 3", [
   ("Compare reinforcement learning with supervised learning using the 10-armed bandit as an example. Discuss feedback type and the need for exploration.", 2, 5),
   ("Derive the incremental sample-average update and the constant-$\\alpha$ recency-weighted form. Compute the weights for $\\alpha=0.3$ after 5 rewards.", 3, 5),
   ("Compute UCB scores by hand for a given state of a 4-armed bandit ($t=40$, $c=2$, $(Q,N)=(0.7,20),(1.1,10),(0.3,6),(0.9,4)$) and justify the selection.", 3, 5),
   ("Programming: implement $\\varepsilon$-greedy, UCB and gradient-bandit agents on the 10-armed testbed and submit a two-page analysis of the learning curves.", 4, 5)]),
 2: ("Week 6", [
   ("Formulate a smart-thermostat controller as a finite MDP: states, actions, rewards, dynamics and $\\gamma$. Draw its transition graph.", 6, 6),
   ("For $\\gamma=0.8$ and rewards $3,-1,2,0,5$ then termination, compute all returns backwards.", 3, 4),
   ("Give two non-Markov state signals from real systems and show how to make each approximately Markov.", 4, 5),
   ("Explain the unified notation for episodic and continuing tasks with a diagram.", 2, 5)]),
 3: ("Week 9", [
   ("Derive the Bellman expectation equations for $v_\\pi$ and $q_\\pi$ and draw both backup diagrams.", 3, 6),
   ("Solve a 3-state MDP (given in class) for $v_\\pi$ using the matrix form; verify with three iterative sweeps.", 3, 6),
   ("Write the Bellman optimality equations for the recycling robot and solve them numerically for $\\alpha=0.8,\\beta=0.6,\\gamma=0.9$.", 5, 8)]),
 4: ("Week 12", [
   ("Mini-project (PBL): implement policy iteration and value iteration for Jack's Car Rental (reduced to 10 cars) and compare iterations and run time.", 4, 10),
   ("Prove the policy improvement theorem.", 4, 5),
   ("Prepare a 5-minute presentation on asynchronous DP and generalised policy iteration.", 2, 5)]),
 5: ("Week 15", [
   ("Mini-project (PBL): implement first-visit MC prediction and MC ES for a simplified card game of your design; report the learned policy.", 6, 10),
   ("Compute ordinary and weighted IS estimates by hand for three given episodes.", 3, 5),
   ("Prepare a presentation on one real-world RL application, including the MDP formulation and ethical risks.", 5, 5)]),
}


def assignments():
    out = [r"\section*{Instructions}",
           r"\begin{itemize}\item Assignments 1--3 form Capstone Model 1 (assignment-based, Units I--III); Assignments 4--5 form Capstone Model 2 (presentation / project-based learning, Units IV--V), as per the specification table for Progressive Theory Assessment.",
           r"\item Each assignment carries 20 marks; total 100 marks, scaled to 20.",
           r"\item Submission dates are given as teaching weeks of the semester (Week 1 = first week of instruction); the course coordinator announces the calendar date at the start of the semester.",
           r"\item Code must be submitted through the course's GitHub Classroom assignment (a private repository visible only to you and the course staff) with an executed notebook. Do not make your solutions public. Write in your own words; cite every source. Use of AI assistants must be disclosed.\end{itemize}"]
    for u, (due, qs) in ASSIGN.items():
        out.append(rf"\section{{Assignment {u} --- Unit {ROMAN[u]}: {UNITS[u]}}}")
        out.append(rf"\textbf{{CO:}} COPE315.{u} \quad \textbf{{Submission:}} end of {due} \quad \textbf{{Marks:}} 20 \quad \textbf{{Capstone:}} {'Model 1 (Assignment)' if u <= 3 else 'Model 2 (Presentation / PBL)'}")
        out.append(r"\begin{longtable}{@{}p{0.6cm}p{11.6cm}cc@{}}\toprule \textbf{No.} & \textbf{Task} & \textbf{BTL} & \textbf{Marks}\\\midrule")
        for i, (q, b, m) in enumerate(qs, 1):
            out.append(rf"{i} & {q} & L{b} & {m}\\")
        out.append(r"\bottomrule\end{longtable}")
    out.append(r"\section{Evaluation rubric (each assignment, 20 marks)}")
    out.append(r"\begin{tabular}{p{4cm}p{2.5cm}p{8cm}}\toprule Criterion & Marks & Excellent performance\\\midrule Conceptual correctness & 6 & Definitions, derivations and reasoning are correct and complete\\ Problem solving / code & 6 & Correct numerical answers; code runs end-to-end and is readable\\ Analysis \& interpretation & 4 & Explains results, trade-offs and limitations\\ Presentation \& integrity & 4 & Clear writing, figures labelled, sources cited, submitted on time\\\bottomrule\end{tabular}")
    doc("09_Assignments", "Assignments_All_Units", "Assignments", "Assignments", "Unit-wise, CO- and BTL-mapped, with submission weeks",
        r"Capstone (Progressive Theory Assessment) \textbullet\ 5 assignments \textbullet\ 100 marks scaled to 20", "\n".join(out))


# ---------------------------------------------------------------- 12 Lesson plan
LECTURES = {
 1: ["Course introduction; what is RL; examples; RL vs supervised/unsupervised learning", "Elements of RL: policy, reward, value function, model; tic-tac-toe example",
     "Limitations and scope; evolutionary methods; reward design and ethics", "Multi-armed bandits; the $n$-armed bandit problem; action-value methods",
     "$\\varepsilon$-greedy selection; the 10-armed testbed; incremental implementation", "Optimistic initial values; tracking a non-stationary problem; step-size conditions",
     "Upper-Confidence-Bound action selection", "Gradient bandit algorithms; baseline", "Associative search (contextual bandits); Unit I problem-solving session"],
 2: ["The agent--environment interface; examples", "Goals and rewards; the reward hypothesis; reward design", "Returns; episodic tasks",
     "Continuing tasks and discounting; recursive return", "Unified notation for episodic and continuing tasks", "The Markov property; examples and approximations",
     "Markov decision processes; dynamics function; recycling robot", "Sequential decision making with evaluative feedback; learning action values",
     "Estimating action values incrementally; Unit II problem-solving session"],
 3: ["Specifying policies: deterministic, stochastic, $\\varepsilon$-greedy, soft-max", "State-value and action-value functions; relations between them",
     "Bellman equation derivation for $v_\\pi$; backup diagrams", "Bellman equation for $q_\\pi$; matrix form; worked examples",
     "Why Bellman equations? Consistency, computation, contraction", "Optimal policies; policy ordering; existence theorem",
     "Optimal value functions; Bellman optimality equations", "Using $v_*$ and $q_*$ to obtain optimal policies; gridworld",
     "Unit III problem-solving session; limits of exact solution"],
 4: ["Policy evaluation vs control; DP assumptions", "Iterative policy evaluation; in-place updates; 4$\\times$4 gridworld",
     "Policy improvement; policy improvement theorem and proof", "Policy iteration; FrozenLake case study", "Value iteration; stopping rule; gambler's problem",
     "Asynchronous dynamic programming; prioritised and real-time DP", "Generalized policy iteration", "Efficiency of DP; curse of dimensionality",
     "Unit IV problem-solving session; PBL presentations"],
 5: ["Monte Carlo prediction; first-visit and every-visit; Blackjack", "Monte Carlo estimation of action values; maintaining exploration",
     "Monte Carlo control; exploring starts", "Control without exploring starts: $\\varepsilon$-soft on-policy control",
     "Off-policy prediction via importance sampling; ordinary vs weighted IS", "Incremental implementation of MC and weighted IS",
     "Off-policy Monte Carlo control", "Importance sampling on truncated returns: discounting-aware and per-decision IS",
     "Applications of reinforcement learning; course wrap-up; PBL presentations"],
}
ASSESS = {3: "Assignment 1 due; Quiz 1", 5: "Quiz 2", 6: "Assignment 2 due", 7: "CIA-1 (Units I, II, first half of III; 25 marks)",
          9: "Assignment 3 due; Quiz 3", 11: "Quiz 4", 12: "Assignment 4 (PBL) due", 13: "CIA-2 (second half of III, IV, V; 25 marks)",
          14: "Quiz 5", 15: "Assignment 5 (PBL) presentations; revision"}
SL = {2: "Coursera RL Specialization Course 1 (bandits)", 4: "Coursera Course 1 (MDPs)", 6: "HF Deep RL Unit 1",
      8: "Coursera Course 1 (DP)", 10: "HF Deep RL Unit 2", 12: "Coursera Course 2 (MC)", 14: "HF Deep RL Unit 2 (MC vs TD)"}


def lesson_plan():
    lec = [(u, t) for u in range(1, 6) for t in LECTURES[u]]
    out = [r"\section*{Course delivery parameters}",
           r"\begin{tabular}{ll}\toprule Course & 24UADPE315 Reinforcement Learning (Professional Elective, Theory)\\ L--T--P / Credits & 3--0--0 / 3\\ Classroom instruction & 45 hours (15 weeks $\times$ 3 lectures)\\ Self-learning & 45 hours (MOOCs and online resources)\\ Assessment & CIA 50 + Capstone 20 + End-Semester 30 = 100\\ Pedagogy & Lecture, problem-based, project-based learning, flipped classroom\\\bottomrule\end{tabular}",
           r"\section{Week-wise lecture plan}",
           r"Dates are expressed as teaching weeks; insert calendar dates from the academic calendar at the start of the semester. A demonstration of the corresponding notebook (folder \texttt{06\_Notebooks}) accompanies each unit; there is no scheduled laboratory for this theory course, so experiments run as in-class demonstrations and self-learning.",
           r"\begin{longtable}{@{}cc p{8.6cm} c p{3.1cm}@{}}\toprule Week & Lec. & Topic & CO & Method / Activity\\\midrule\endhead"]
    methods = ["Lecture + discussion", "Lecture + worked example", "Problem-based learning", "Flipped classroom (pre-read)", "Notebook demonstration"]
    for i, (u, t) in enumerate(lec):
        wk = i // 3 + 1
        out.append(rf"{wk} & {i+1} & {t} & CO{u} & {methods[i % 5] if not t.startswith('Unit') and 'session' not in t else 'Tutorial / problem solving'}\\")
        if i % 3 == 2:
            extra = "; ".join(x for x in [ASSESS.get(wk, ""), ("SL: " + SL[wk]) if wk in SL else ""] if x)
            if extra:
                out.append(rf"\rowcolor{{goldlight}} & & \textit{{{extra}}} & & \\")
            out.append(r"\midrule")
    out.append(r"\bottomrule\end{longtable}")
    out.append(r"\section{Assessment calendar}\begin{tabular}{cl}\toprule Week & Assessment\\\midrule " + "".join(rf"{w} & {a}\\" for w, a in ASSESS.items()) + r"\midrule End & End-Semester Theory Examination (60 marks, 2.5 h, scaled to 30)\\\bottomrule\end{tabular}")
    out.append(r"\section{Unit-wise hours and CO coverage}\begin{tabular}{llccc}\toprule Unit & Title & Lectures & CO & BTL\\\midrule " +
               "".join(rf"{ROMAN[u]} & {UNITS[u]} & 9 & COPE315.{u} & {'2' if u <= 2 else '3'}\\" for u in range(1, 6)) + r"\midrule & Total & 45 & & \\\bottomrule\end{tabular}")
    src = doc("12_Lesson_Plan", "LessonPlan", "Teaching / Lesson Plan", "Teaching \\& Lesson Plan", "Week-wise plan for lectures, demonstrations and assessments", r"15 weeks \textbullet\ 45 lectures \textbullet\ 5 units", "\n".join(out))
    src.write_text(src.read_text().replace(r"\usepackage{rlpack}", r"\usepackage{rlpack}" + "\n" + r"\usepackage{colortbl}"))


# ---------------------------------------------------------------- 04 Projects
PROJECTS = [
 ("Adaptive News Recommender as a Contextual Bandit", 1, "Build an $\\varepsilon$-greedy, UCB and Thompson-sampling recommender that chooses which article to show to a user segment; compare cumulative click-through.",
  "MIND (Microsoft News) dataset sample, or the Open Bandit Dataset (ZOZOTOWN).", "Regret curves for three strategies; recommendation on which to deploy under drifting popularity."),
 ("Dynamic Pricing with Non-stationary Bandits", 1, "Treat each candidate price as an arm; customer demand drifts weekly. Compare sample-average and constant-$\\alpha$ agents and sliding-window UCB.",
  "Synthetic demand simulator (provided template) calibrated on the UCI Online Retail II dataset.", "Revenue curves; sensitivity of $\\alpha$; discussion of fairness to customers."),
 ("Smart-Grid Battery Scheduling as an MDP", 2, "Formulate charging/discharging of a home battery as a finite MDP (state = charge level, price band, time slot) and simulate policies.",
  "Hourly electricity-price data (e.g.\\ Indian Energy Exchange public market data).", "MDP specification document, transition model, comparison of heuristic policies by discounted return."),
 ("Gridworld Designer and Bellman Solver", 3, "Develop a small web/Streamlit tool where users draw a gridworld (walls, rewards) and see $v_\\pi$, $v_*$ and the optimal policy update live.",
  "None (simulation).", "Interactive app, matrix and iterative solvers, user guide; screenshots for 3 designed worlds."),
 ("Inventory Control with Dynamic Programming", 4, "Model a single-product inventory with stochastic Poisson demand, holding and shortage costs; solve with policy and value iteration.",
  "Synthetic demand; optional calibration from Kaggle Store Item Demand Forecasting.", "Optimal (s, S)-type policy, cost comparison, run-time analysis versus state-space size."),
 ("Jack's Car Rental and Variants", 4, "Implement policy iteration for Jack's Car Rental (Sutton \\& Barto Ex.\\ 4.2) and the modified version with a free shuttle and parking limits.",
  "None (Poisson model).", "Policy heat-maps, iterations to convergence, discussion of how the modifications change the policy."),
 ("Monte Carlo Agent for a Card Game", 5, "Design a simplified card game (e.g.\\ Indian Teen Patti variant or Blackjack with a finite deck), and train MC ES and on-policy MC control agents.",
  "Self-implemented simulator; Gymnasium Blackjack-v1 for validation.", "Learned policy tables, win-rate against fixed strategies, effect of deck finiteness on the Markov property."),
 ("Off-policy Evaluation of Treatment Policies (Ethics-aware)", 5, "Using a public simulator of diabetes or sepsis treatment, estimate the value of a new policy from logged behaviour data via ordinary, weighted and per-decision IS.",
  "SimGlucose (UVA/Padova T1D simulator, open source) or the open sepsis MDP from Oberst \\& Sontag (2019).", "Bias/variance study of IS estimators, confidence intervals, and a one-page responsible-AI risk assessment."),
]


def projects():
    out = [r"\section*{Guidelines}",
           r"\begin{itemize}\item Teams of 2--3 students; one project per team, chosen in Week 4 and approved by the course coordinator.",
           r"\item Deliverables: GitHub repository with executed notebooks and README, a 6--8 page report (IEEE format) and a 10-minute presentation.",
           r"\item Projects are assessed under Capstone Model 2 (presentation / project-based learning) for Units IV--V, and may be used for Assignments 4--5.",
           r"\item Cite every dataset and library; follow the dataset's licence; never use private or personal data.\end{itemize}",
           r"\begin{center}\begin{tabular}{clcc}\toprule No. & Title & Unit & CO\\\midrule " +
           "".join(rf"{i} & {t} & {ROMAN[u]} & COPE315.{u}{', .4' if u==5 else ''}\\" for i, (t, u, *_ ) in enumerate(PROJECTS, 1)) + r"\bottomrule\end{tabular}\end{center}\clearpage"]
    for i, (t, u, prob, data, outc) in enumerate(PROJECTS, 1):
        out.append(rf"\section{{P{i}. {t}}}")
        out.append(rf"\textbf{{Unit / CO mapping:}} Unit {ROMAN[u]} \textbullet\ COPE315.{u} \qquad \textbf{{BTL:}} L3--L6\\[2pt]")
        out.append(rf"\textbf{{Problem statement.}} {prob}\par\textbf{{Dataset / environment.}} {data}\par\textbf{{Expected outcome.}} {outc}")
        out.append(r"\par\textbf{Milestones.} Week 5: problem formulation (MDP/bandit specification) \textbullet\ Week 8: baseline implementation \textbullet\ Week 11: experiments and analysis \textbullet\ Week 14: report and presentation.")
    out.append(r"\section*{Assessment rubric (20 marks)}\begin{tabular}{p{5cm}cp{8.5cm}}\toprule Component & Marks & Expectation\\\midrule Problem formulation & 4 & Correct states, actions, rewards, assumptions\\ Implementation & 6 & Correct, reproducible, executed notebooks\\ Experiments \& analysis & 5 & Baselines, plots, honest discussion of limitations\\ Presentation \& report & 5 & Clear communication, citations, ethics\\\bottomrule\end{tabular}")
    doc("04_Projects", "Projects", "Projects", "Mini \\& Course Projects", "Problem statements, datasets, outcomes and CO mapping", r"8 projects across Units I--V", "\n".join(out))


# ---------------------------------------------------------------- 07 Interview preparation
INTERVIEW = [
 ("What is reinforcement learning, and how is it different from supervised learning?", "RL learns a policy by interacting with an environment and receiving scalar rewards for the actions it takes (evaluative feedback), often delayed; supervised learning learns from labelled examples that say what the correct output is (instructive feedback). RL data are non-i.i.d.\\ and depend on the agent's own behaviour."),
 ("Explain the exploration--exploitation trade-off. Name three strategies.", "Exploit known good actions vs.\\ try uncertain ones to discover better actions. Strategies: $\\varepsilon$-greedy, UCB, optimistic initial values, soft-max/Boltzmann, Thompson sampling."),
 ("What is a multi-armed bandit, and where is it used in industry?", "A single-state RL problem with $k$ actions with unknown reward distributions. Used in A/B/n testing, ad and news recommendation, dynamic pricing, clinical-trial allocation."),
 ("What is regret in bandits?", "The difference between the reward of always playing the best arm and the reward actually obtained, summed over time. UCB achieves logarithmic regret."),
 ("Why do we need a constant step size in non-stationary problems?", "Sample averages weight all rewards equally and stop adapting; a constant $\\alpha$ gives an exponential recency-weighted average that tracks changes."),
 ("Define an MDP.", "A tuple $(\\mathcal S,\\mathcal A,p,r,\\gamma)$ where the dynamics $p(s',r\\mid s,a)$ satisfy the Markov property."),
 ("What is the Markov property? What if it does not hold?", "The future depends only on the current state and action. If violated (partial observability), use history/frame stacking, recurrent networks or belief states (POMDPs)."),
 ("Why discount future rewards?", "To keep infinite sums finite, to express preference for earlier rewards or uncertainty about the future, and for mathematical convenience (contraction)."),
 ("What is the difference between $v_\\pi$ and $q_\\pi$?", "$v_\\pi(s)$ is the expected return from $s$ following $\\pi$; $q_\\pi(s,a)$ is the expected return after taking $a$ in $s$ and following $\\pi$. $v_\\pi(s)=\\sum_a\\pi(a|s)q_\\pi(s,a)$."),
 ("Write the Bellman expectation and optimality equations.", "$v_\\pi(s)=\\sum_a\\pi\\sum_{s',r}p[r+\\gamma v_\\pi(s')]$; $v_*(s)=\\max_a\\sum_{s',r}p[r+\\gamma v_*(s')]$."),
 ("Why are Q-values preferred for model-free control?", "Choosing the best action from $q$ is just $\\argmax_a q(s,a)$; from $v$ one needs the transition model."),
 ("Policy iteration vs value iteration?", "PI: full evaluation then greedy improvement, few iterations but each is expensive. VI: one max-backup per sweep, cheaper iterations, more of them. Both converge to $\\pi_*$."),
 ("State the policy improvement theorem.", "If $q_\\pi(s,\\pi'(s))\\ge v_\\pi(s)$ for all $s$ then $v_{\\pi'}\\ge v_\\pi$ everywhere."),
 ("What is generalized policy iteration?", "Any interleaving of policy evaluation and improvement; almost all RL algorithms (MC control, SARSA, Q-learning, actor--critic) are instances."),
 ("What is bootstrapping?", "Updating an estimate using other estimates (DP, TD). Monte Carlo does not bootstrap; it uses complete returns."),
 ("Compare Monte Carlo, TD and DP.", "DP: model, bootstraps, expected updates. MC: no model, no bootstrapping, sample updates, high variance, unbiased. TD: no model, bootstraps, sample updates, lower variance, biased."),
 ("What is the difference between on-policy and off-policy learning?", "On-policy learns about the policy generating the data (SARSA, $\\varepsilon$-soft MC); off-policy learns about a target policy from data of a behaviour policy (Q-learning, IS-based MC)."),
 ("What is importance sampling and why is weighted IS preferred?", "Re-weighting returns by $\\rho=\\prod\\pi/b$. Weighted IS normalises by $\\sum\\rho$; it is biased but has bounded, much lower variance."),
 ("What is the coverage assumption?", "Every action that the target policy may take must have non-zero probability under the behaviour policy."),
 ("What is reward hacking? Give an example.", "Maximising the reward signal in an unintended way, e.g.\\ a boat-racing agent circling to collect bonus points instead of finishing the race."),
 ("How is RL used in training large language models?", "RLHF: a reward model learned from human preference comparisons scores outputs; the policy (LLM) is optimised (e.g.\\ PPO) with a KL penalty to stay close to the supervised model."),
 ("What is the curse of dimensionality in RL?", "The state space grows exponentially with the number of state variables, making tabular methods infeasible; motivates function approximation."),
 ("What does $\\gamma=0$ mean? $\\gamma=1$?", "$\\gamma=0$: myopic, maximises immediate reward. $\\gamma=1$: undiscounted; valid only for episodic tasks with guaranteed termination."),
 ("Why can several optimal policies exist but only one $v_*$?", "Ties in $q_*$ allow different action choices with identical value; $v_*$ is the unique fixed point of the optimality operator."),
 ("How would you evaluate a new recommendation policy without deploying it?", "Off-policy evaluation from logged data with inverse-propensity (importance) weighting, doubly-robust estimators, and confidence intervals; then a small controlled online test."),
]

CODING = [
 ("Implement $\\varepsilon$-greedy action selection with random tie-breaking.",
  "def eps_greedy(Q, eps, rng):\n    if rng.random() < eps:\n        return int(rng.integers(len(Q)))\n    best = np.flatnonzero(Q == Q.max())\n    return int(rng.choice(best))"),
 ("Compute all discounted returns of an episode in $O(T)$.",
  "def returns(rewards, gamma):\n    G, out = 0.0, [0.0] * len(rewards)\n    for t in reversed(range(len(rewards))):\n        G = rewards[t] + gamma * G\n        out[t] = G\n    return out"),
 ("Implement UCB action selection.",
  "def ucb(Q, N, t, c=2.0):\n    if (N == 0).any():\n        return int(np.argmin(N))\n    return int(np.argmax(Q + c * np.sqrt(np.log(t) / N)))"),
 ("Evaluate a policy exactly with linear algebra (P: S x A x S, R: S x A, pi: S x A).",
  "def evaluate(P, R, pi, gamma):\n    P_pi = np.einsum('sa,sat->st', pi, P)\n    r_pi = (pi * R).sum(1)\n    return np.linalg.solve(np.eye(len(r_pi)) - gamma * P_pi, r_pi)"),
 ("Value iteration (vectorised) returning $v_*$ and a greedy policy.",
  "def value_iteration(P, R, gamma, tol=1e-8):\n    V = np.zeros(P.shape[0])\n    while True:\n        Q = R + gamma * P @ V          # S x A\n        V_new = Q.max(1)\n        if np.abs(V_new - V).max() < tol:\n            return V_new, Q.argmax(1)\n        V = V_new"),
 ("Policy iteration using the evaluate() function above.",
  "def policy_iteration(P, R, gamma):\n    S, A = R.shape\n    pi = np.ones((S, A)) / A\n    while True:\n        V = evaluate(P, R, pi, gamma)\n        new = np.eye(A)[(R + gamma * P @ V).argmax(1)]\n        if np.array_equal(new, pi):\n            return V, pi.argmax(1)\n        pi = new"),
 ("First-visit MC prediction from a list of episodes [(s, r), ...].",
  "def first_visit_mc(episodes, gamma):\n    V, N = defaultdict(float), defaultdict(int)\n    for ep in episodes:\n        G, first = 0.0, {}\n        for t, (s, _) in enumerate(ep):\n            first.setdefault(s, t)\n        for t in reversed(range(len(ep))):\n            s, r = ep[t]; G = r + gamma * G\n            if first[s] == t:\n                N[s] += 1; V[s] += (G - V[s]) / N[s]\n    return V"),
 ("Weighted importance-sampling estimate from (G, rho) pairs.",
  "def weighted_is(pairs):\n    num = sum(rho * G for G, rho in pairs)\n    den = sum(rho for _, rho in pairs)\n    return num / den if den > 0 else 0.0"),
]


def interview():
    out = [r"Interview-style questions with model answers and coding problems drawn directly from the course. Practise answering aloud in 1--2 minutes; then implement the coding problems without notes and test them against the course notebooks.",
           r"\section{Concept questions and model answers}"]
    for i, (q, a) in enumerate(INTERVIEW, 1):
        out.append(rf"\begin{{infobox}}[Q{i}. {q}]{a}\end{{infobox}}")
    out.append(r"\section{Coding problems (Python / NumPy)}")
    for i, (q, code) in enumerate(CODING, 1):
        out.append(rf"\subsection*{{C{i}. {q}}}\begin{{lstlisting}}" + "\n" + code + "\n" + r"\end{lstlisting}")
    out.append(r"\section{Preparation checklist}\begin{itemize}\item Derive the Bellman equations on a whiteboard without notes.\item Explain one notebook result (e.g.\ why greedy fails on the testbed) in two minutes.\item Know the trade-offs: MC vs TD vs DP; on- vs off-policy; ordinary vs weighted IS.\item Be ready to formulate a business problem as an MDP or bandit.\item Read about RLHF, PPO and DQN at a conceptual level --- the next topics after this course.\end{itemize}")
    doc("07_Interview_Preparation", "InterviewPrep", "Interview Preparation", "Interview Preparation", "Concept Q\\&A and coding problems", rf"{len(INTERVIEW)} concept questions \textbullet\ {len(CODING)} coding problems", "\n".join(out))


# ---------------------------------------------------------------- 08 Research ideas
RESEARCH = [
 ("Non-stationary bandits for dynamic pricing in Indian e-commerce", "Sliding-window and discounted UCB; change-point detection; fairness constraints.", "Garivier \\& Moulines, ``On upper-confidence bound policies for switching bandit problems,'' ALT 2011."),
 ("Contextual bandits for agricultural advisory (crop/fertiliser recommendations)", "Linear UCB / Thompson sampling with farmer context; offline evaluation from advisory logs.", "Li et al., ``A contextual-bandit approach to personalized news article recommendation,'' WWW 2010."),
 ("Reward design and reward hacking in RL-based recommender systems", "Measuring misalignment between proxy (clicks) and true utility; constrained MDPs.", "Amodei et al., ``Concrete problems in AI safety,'' arXiv:1606.06565, 2016."),
 ("Variance reduction in off-policy evaluation for healthcare", "Weighted, per-decision and doubly-robust estimators on simulated treatment MDPs.", "Jiang \\& Li, ``Doubly robust off-policy value evaluation for reinforcement learning,'' ICML 2016."),
 ("Asynchronous and prioritised DP on GPUs for large planning problems", "Parallel value iteration; prioritisation by Bellman error; scaling studies.", "Moore \\& Atkeson, ``Prioritized sweeping,'' Machine Learning 13, 1993."),
 ("Energy-aware RL for data-centre or cloud resource scheduling", "MDP formulation with power and SLA costs; DP baselines vs deep RL.", "Mao et al., ``Resource management with deep reinforcement learning,'' HotNets 2016."),
 ("Traffic-signal control for Indian mixed-traffic junctions", "SUMO simulation; state design under partial observability; MC vs TD comparisons.", "Wei et al., ``A survey on traffic signal control methods,'' arXiv:1904.08117, 2019."),
 ("Explainable policies: extracting decision trees from tabular optimal policies", "Interpretability of $\\pi_*$ for gridworlds, inventory and Blackjack.", "Bastani et al., ``Verifiable reinforcement learning via policy extraction,'' NeurIPS 2018."),
 ("Monte Carlo tree search with learned values for board games (e.g.\\ Pallanguzhi)", "Combine MC rollouts with value estimates; self-play.", "Silver et al., ``Mastering the game of Go without human knowledge,'' Nature 550, 2017."),
 ("RL from human feedback for small language models in Indian languages", "Preference data collection, reward modelling, PPO/DPO comparison.", "Ouyang et al., ``Training language models to follow instructions with human feedback,'' NeurIPS 2022."),
 ("Safe exploration in robotic manipulation with constrained MDPs", "Lagrangian methods; shielding; sim-to-real.", "Garc\\'ia \\& Fern\\'andez, ``A comprehensive survey on safe reinforcement learning,'' JMLR 16, 2015."),
 ("Benchmarking tabular RL methods on Gymnasium toy-text environments", "Reproducibility study: seeds, hyper-parameters, statistical testing of learning curves.", "Henderson et al., ``Deep reinforcement learning that matters,'' AAAI 2018."),
]


def research():
    out = [r"Topic ideas for student projects, final-year projects and papers. Each idea lists a starting reference; students should do a literature survey of 15--20 recent papers (IEEE Xplore, ACM DL, arXiv, Google Scholar) before proposing a contribution.",
           r"\begin{longtable}{@{}p{0.5cm}p{5cm}p{5cm}p{5.3cm}@{}}\toprule No. & Topic & Possible directions & Starting reference\\\midrule\endhead"]
    for i, (t, d, r) in enumerate(RESEARCH, 1):
        out.append(rf"{i} & \textbf{{{t}}} & {d} & {r}\\")
    out.append(r"\bottomrule\end{longtable}")
    out.append(r"\section*{From idea to paper: a six-step path}\begin{enumerate}\item Formulate the problem as a bandit/MDP; state assumptions.\item Survey related work; identify the gap.\item Reproduce a baseline from a paper using the course notebooks as a starting point.\item Propose one clear change; design ablations.\item Run experiments with multiple seeds; report confidence intervals.\item Write in IEEE/Springer format; submit to a student track or a Scopus-indexed conference.\end{enumerate}")
    out.append(r"\section*{Responsible research}Cite every source and dataset, respect licences, avoid personal data, disclose AI-tool assistance, and discuss societal risks of deploying RL policies.")
    doc("08_Research_Ideas", "ResearchIdeas", "Research Ideas", "Research Ideas", "Topics for student projects and papers, with references", rf"{len(RESEARCH)} research directions", "\n".join(out))


# ---------------------------------------------------------------- 10 Career launchpad
def career():
    out = [r"\section{Certifications and MOOCs}\begin{tabular}{p{6.5cm}p{3.3cm}p{5.6cm}}\toprule Programme & Provider & Relevance\\\midrule",
           r"Reinforcement Learning Specialization (4 courses) & University of Alberta / Coursera & Mirrors Units I--V; recommended self-learning (SL1)\\",
           r"Deep Reinforcement Learning Course & Hugging Face (free) & Hands-on Gymnasium + PyTorch; certificate on completion (SL2)\\",
           r"Reinforcement Learning (NPTEL) & IIT Madras / NPTEL--SWAYAM & Credit-transfer eligible; strong theory\\",
           r"CS234 lecture videos & Stanford Online & Advanced theory and deep RL\\",
           r"AWS DeepRacer Student & Amazon Web Services & RL for autonomous racing; free student league\\",
           r"Deep Learning Specialization & DeepLearning.AI & Prerequisite for deep RL\\\bottomrule\end{tabular}",
           r"\section{Competitions and hackathons}\begin{itemize}\item AWS DeepRacer Student League (monthly virtual races).\item NeurIPS competition track (e.g.\ MineRL, Melting Pot, NetHack challenges in recent years).\item Kaggle simulation competitions (e.g.\ Lux AI, Kore, ConnectX).\item Smart India Hackathon --- problem statements in traffic, energy and agriculture suit RL.\item Flipkart GRiD, Amazon ML Challenge and similar industry challenges.\item Google Research Football and other open environments used for course projects.\end{itemize}",
           r"\section{Conferences}\begin{tabular}{p{7cm}p{8.5cm}}\toprule Conference & Note\\\midrule NeurIPS, ICML, ICLR & Premier ML venues with major RL tracks\\ AAAI, IJCAI & Broad AI venues; student abstract tracks\\ AAMAS & Autonomous agents and multi-agent systems\\ RLC (Reinforcement Learning Conference) & Dedicated RL conference\\ CoRL, ICRA, IROS & RL for robotics\\ CODS-COMAD, IEEE INDICON, ICACDS & Indian venues suitable for student papers\\\bottomrule\end{tabular}",
           r"\section{Journals}\begin{tabular}{p{8cm}p{7.5cm}}\toprule Journal & Indexing / note\\\midrule Journal of Machine Learning Research (JMLR) & Open access; top theory venue\\ Machine Learning (Springer) & SCI\\ IEEE Transactions on Neural Networks and Learning Systems & SCI, Q1\\ IEEE Transactions on Pattern Analysis and Machine Intelligence & SCI, Q1\\ Artificial Intelligence (Elsevier) & SCI\\ Transactions on Machine Learning Research (TMLR) & Open review\\ Neural Computing and Applications (Springer) & SCI\\\bottomrule\end{tabular}",
           r"\section{Career roles that use RL}\begin{itemize}\item Reinforcement Learning / Applied Scientist (recommendation, ads, pricing, supply chain).\item Robotics and autonomous-systems engineer.\item ML engineer for LLM post-training (RLHF, reward modelling, evaluation).\item Quantitative researcher (execution, market making).\item Operations-research / decision-science engineer.\end{itemize}",
           r"\section{Detailed role guide}For fourteen RL job roles with responsibilities, industry skill sets, tools, portfolio evidence and interview focus, see \texttt{16\_RL\_Job\_Roles} (notes and slides). For how AI, ML, DL and RL differ, see \texttt{15\_AI\_ML\_DL\_RL\_Differences}.",
           r"\section{Build your portfolio}\begin{enumerate}\item Fork this course repository; re-implement every experiment yourself.\item Publish one project (folder 04) with a clean README and results.\item Complete one MOOC certificate and one competition entry per semester.\item Write a short technical blog post explaining one algorithm.\item Present a poster or paper at a student conference.\end{enumerate}"]
    doc("10_Career_Launchpad", "CareerLaunchpad", "Career Launchpad", "Career Launchpad", "Certifications, hackathons, conferences and journals", r"Pathways from this course to industry and research", "\n".join(out))


# ---------------------------------------------------------------- 13 CIA papers (HoD only — git-ignored)
CIA = {
 1: dict(title="CIA-1", units=r"Unit I, Unit II and first half of Unit III", sections=[
   ("A", "Answer all (Remember \\& Understand)", [
     (r"Name the four elements of a reinforcement learning system and state the role of each.", 1, "L1", 4, r"Policy (behaviour), reward (immediate goal signal), value function (long-run desirability), model (predicts next state/reward; used for planning). 1 mark each."),
     (r"Explain the agent--environment interface with a diagram and state the Markov property.", 2, "L2", 4, r"Diagram with $S_t,A_t,R_{t+1},S_{t+1}$ (2); Markov property equation and meaning (2).")]),
   ("B", "Answer all (Apply \\& Analyse)", [
     (r"A 3-armed bandit uses sample averages from $Q=0$. Observed $(A,R)$: $(1,4),(2,1),(1,2),(3,3),(2,5)$. Compute $Q$ after each step and identify which steps could not have been greedy. Then compute the UCB score of each arm at $t=6$ with $c=1$.", 1, "L3", 6,
      r"$Q$ after steps: (4,0,0), (4,1,0), (3,1,0), (3,1,3), (3,3,3). Steps 2, 4 and 5 were not greedy (at each, another arm had a strictly larger estimate). $N=(2,2,1)$, $\ln6=1.792$: scores $3+0.947=3.947$, $3+0.947=3.947$, $3+1.339=4.339\Rightarrow$ arm 3. (Q 3 marks, exploratory 1, UCB 2.)"),
     (r"With $\gamma=0.5$ and rewards $R_1=-2,R_2=4,R_3=2,R_4=8$ followed by termination, compute $G_0,\dots,G_4$. Explain how the same episode is written as a continuing task.", 2, "L3", 6,
      r"$G_4=0$, $G_3=8$, $G_2=2+4=6$, $G_1=4+3=7$, $G_0=-2+3.5=1.5$ (4 marks). Absorbing terminal state with zero reward; unified return formula (2 marks)."),
     (r"Write the Bellman expectation equation for $v_\pi$ and use it to solve: from $X$ reward 2 then go to $Y$; from $Y$ reward 0 then go to $X$ (prob.\ 0.5) or stay (0.5); $\gamma=0.5$.", 3, "L3", 5,
      r"Equation (1). $v(X)=2+0.5v(Y)$, $v(Y)=0.25v(X)+0.25v(Y)\Rightarrow v(Y)=v(X)/3$; $v(X)=2.4$, $v(Y)=0.8$ (4).")]),
 ]),
 2: dict(title="CIA-2", units=r"Second half of Unit III, Unit IV and Unit V", sections=[
   ("A", "Answer all (Remember \\& Understand)", [
     (r"State the policy improvement theorem and explain generalised policy iteration with a diagram.", 4, "L2", 4, r"Theorem statement (2); GPI diagram and explanation (2)."),
     (r"Distinguish first-visit and every-visit Monte Carlo prediction, and on-policy vs off-policy learning.", 5, "L2", 4, r"First/every visit definitions (2); target vs behaviour policy (2).")]),
   ("B", "Answer all (Apply \\& Analyse)", [
     (r"In the 5$\times$5 gridworld ($\gamma=0.9$), $v_*(\mathrm{A}')=16.0$ and the cell left of A has $v_*=22.0$. Using the Bellman optimality equation, compute $v_*(\mathrm{A})$ and verify that moving right from the left cell is optimal.", 3, "L3", 5,
      r"$v_*(A)=10+0.9(16.0)=24.4$ (3). Moving right: $0+0.9(24.4)=21.96\approx22.0=v_*$, so the action attains the max (2)."),
     (r"For the 4$\times$4 gridworld (reward $-1$, $\gamma=1$, random policy, terminal corners), compute $v_1$, $v_2$ and $v_3$ for state 1 using two-array iterative policy evaluation. Then write the value-iteration update and state one advantage over policy iteration.", 4, "L3", 6,
      r"$v_1(1)=-1$; $v_2(1)=\tfrac14[-1+3(-2)]=-1.75$; $v_3(1)=\tfrac14[-1+(-2.75)+(-3)+(-3)]=-2.4375$ (4). VI update $v_{k+1}(s)=\max_a\sum p[r+\gamma v_k(s')]$; cheaper iterations (2)."),
     (r"Behaviour $b$ is uniform over 2 actions; target $\pi$ is deterministic. Episode 1 (3 steps) agrees with $\pi$ throughout, $G=1$. Episode 2 (2 steps) deviates at its second step, $G=-1$. Compute ordinary and weighted IS estimates of $v_\pi(s_0)$ and comment on their reliability.", 5, "L4", 6,
      r"$\rho_1=8$, $\rho_2=0$ (2). Ordinary: $(8\cdot1+0)/2=4$ (1). Weighted: $8/8=1$ (1). Ordinary IS is unbiased but here far outside $[-1,1]$ — high variance; weighted is biased but bounded (2).")]),
 ]),
}

ETA = [
 (r"\textbf{(a)} Show that a constant step size yields an exponential recency-weighted average. \textbf{(b)} For $k=3$, $H=(0,0.5,0)$, $\alpha=0.2$, $\bar R=1$, action 2 is chosen with $R=3$: compute the new preferences and probabilities.", 1, "L3", 12),
 (r"\textbf{(a)} Formulate an elevator-dispatch problem as an MDP. \textbf{(b)} With $\gamma=0.9$ compute $G_0$ for $R_1=1$ followed by an infinite sequence of $+2$. \textbf{(c)} Explain why the formulation may violate the Markov property.", 2, "L2--L4", 12),
 (r"\textbf{(a)} Derive the Bellman equation for $q_\pi$. \textbf{(b)} Write and explain the Bellman optimality equations for the recycling robot. \textbf{(c)} How is an optimal policy obtained from $q_*$?", 3, "L3", 12),
 (r"\textbf{(a)} Write the policy iteration algorithm and prove that it terminates. \textbf{(b)} Perform value iteration by hand for the gambler's problem restricted to capitals $\{1,2,3\}$ with goal 4 and $p_h=0.4$.", 4, "L2--L4", 12),
 (r"\textbf{(a)} Write the off-policy MC control algorithm with weighted importance sampling. \textbf{(b)} Compare ordinary and weighted IS. \textbf{(c)} Describe one real-world application of off-policy evaluation and its risks.", 5, "L2--L5", 12),
]


def cia():
    for n, d in CIA.items():
        out = [r"\begin{tabular}{@{}ll@{\hspace{2cm}}ll@{}}\textbf{Programme:} & B.Tech AI\&DS (TY) & \textbf{Max.\ marks:} & 25\\ \textbf{Coverage:} & " + d["units"] + r" & \textbf{Duration:} & 1 hour\\\end{tabular}\par\medskip",
               r"\textit{Instructions: All questions are compulsory. Figures to the right indicate marks, CO and Bloom's level. Assume suitable data where necessary.}"]
        q = 0
        for sec, head, qs in d["sections"]:
            out.append(rf"\section*{{Section {sec} --- {head}}}\begin{{longtable}}{{@{{}}p{{0.6cm}}p{{11.4cm}}ccc@{{}}}}\toprule Q & Question & CO & BTL & M\\\midrule")
            for text, co, btl, m, _ in qs:
                q += 1
                out.append(rf"{q} & {text} & CO{co} & {btl} & {m}\\")
            out.append(r"\bottomrule\end{longtable}")
        out.append(r"\clearpage\section*{Answer key and scheme of evaluation}")
        q = 0
        for sec, head, qs in d["sections"]:
            for text, co, btl, m, key in qs:
                q += 1
                out.append(rf"\begin{{infobox}}[Q{q} ({m} marks, CO{co}, {btl})]{key}\end{{infobox}}")
        rem = sum(m for s in d["sections"] if s[0] == "A" for *_, m, _k in s[2])
        out.append(rf"\section*{{Blueprint check}}Remember \& Understand: {rem} marks; Apply--Create: {25-rem} marks; total 25 (as per specification table A: CIA-1 + CIA-2 = 50 marks, 16 R\&U + 34 higher order).")
        doc("13_CIA_Papers", f"CIA{n}_Paper_Key", "CIA Paper --- CONFIDENTIAL", f"{d['title']} Question Paper", "Question paper, answer key and scheme of evaluation",
            r"\textcolor{crimson}{\textbf{CONFIDENTIAL --- for HoD / Examination Cell only. Not for the public repository.}}", "\n".join(out))
    out = [r"\begin{tabular}{@{}ll@{\hspace{2cm}}ll@{}}\textbf{Max.\ marks:} & 60 (scaled to 30) & \textbf{Duration:} & 2.5 hours\\\end{tabular}\par\medskip",
           r"\textit{Answer all five questions. Each question carries 12 marks and corresponds to one unit (specification table C).}",
           r"\begin{longtable}{@{}p{0.6cm}p{11.4cm}ccc@{}}\toprule Q & Question & CO & BTL & M\\\midrule"]
    for i, (t, co, b, m) in enumerate(ETA, 1):
        out.append(rf"{i} & {t} & CO{co} & {b} & {m}\\")
    out.append(r"\bottomrule\end{longtable}")
    doc("13_CIA_Papers", "ETA_Model_Paper", "Model End-Semester Paper --- CONFIDENTIAL", "Model End-Semester Paper", "End Theory Assessment (60 marks, scaled to 30)",
        r"\textcolor{crimson}{\textbf{CONFIDENTIAL --- for HoD / Examination Cell only.}}", "\n".join(out))


# ---------------------------------------------------------------- 13 extra model papers (private)
EXTRA_ETA = {
 "B": [(r"\textbf{(a)} Explain the exploration--exploitation dilemma with an example. \textbf{(b)} Arms have $(Q,N)=(1.0,8),(0.7,2),(0.9,5)$ at $t=15$; compute UCB scores for $c=1$ and select an arm. \textbf{(c)} Why can greedy action selection fail?", 1, "L2--L4", 12),
       (r"\textbf{(a)} Define a finite MDP and the Markov property. \textbf{(b)} With $\gamma=0.8$ compute $G_0,\dots,G_3$ for rewards $2,0,-1,4$. \textbf{(c)} Formulate an inventory problem as an MDP.", 2, "L1--L6", 12),
       (r"\textbf{(a)} Derive $v_\pi(s)=\sum_a\pi(a|s)\sum_{s',r}p(s',r|s,a)[r+\gamma v_\pi(s')]$. \textbf{(b)} Solve a two-state MDP of your choice exactly. \textbf{(c)} Why is greedy action selection w.r.t.\ $q_*$ optimal?", 3, "L3--L5", 12),
       (r"\textbf{(a)} Compare policy iteration and value iteration. \textbf{(b)} Perform two value-iteration sweeps for the machine-maintenance MDP (run/repair). \textbf{(c)} Explain asynchronous DP.", 4, "L2--L4", 12),
       (r"\textbf{(a)} Explain Monte Carlo ES. \textbf{(b)} Compute ordinary and weighted IS estimates for weights $(2,0,4)$ and returns $(1,0,0)$, and the effective sample size. \textbf{(c)} When is off-policy evaluation unsafe?", 5, "L2--L5", 12)],
 "C": [(r"\textbf{(a)} Compare RL with supervised learning (any four points). \textbf{(b)} Derive the incremental update for sample averages. \textbf{(c)} Design an exploration strategy for a drifting recommendation problem.", 1, "L2--L6", 12),
       (r"\textbf{(a)} Explain the unified notation for episodic and continuing tasks. \textbf{(b)} Show $|G_t|\le R_{\max}/(1-\gamma)$. \textbf{(c)} Is a single camera frame a Markov state for driving? Justify.", 2, "L2--L4", 12),
       (r"\textbf{(a)} Write the Bellman optimality equations for $v_*$ and $q_*$. \textbf{(b)} Verify $v_*(\text{A})=24.4$ in the $5\times5$ gridworld. \textbf{(c)} Compute the lifetime value $v_A$ of the subscription example.", 3, "L1--L3", 12),
       (r"\textbf{(a)} State and prove the policy improvement theorem. \textbf{(b)} Explain generalised policy iteration with a diagram. \textbf{(c)} Discuss the efficiency of DP.", 4, "L2--L5", 12),
       (r"\textbf{(a)} Compute first-visit and every-visit estimates for two given episodes. \textbf{(b)} Write the off-policy MC control algorithm. \textbf{(c)} Explain discounting-aware importance sampling.", 5, "L2--L4", 12)],
}
EXTRA_KEYS = {
 "B": [r"(b) $\ln15=2.708$: $1.0+0.582=1.58$; $0.7+1.164=1.86$; $0.9+0.736=1.64\Rightarrow$ arm 2.",
       r"(b) $G_3=4$, $G_2=-1+3.2=2.2$, $G_1=0+1.76=1.76$, $G_0=2+1.408=3.408$.",
       r"(b) Any correct two-equation solve. (c) $q_*$ already contains all future consequences.",
       r"(b) Sweep 1: $(10,4)$; sweep 2: $(17.92,7.6)$; converged $v_*=(77.12,64.41)$, repair when worn.",
       r"(b) OIS $0.67$, WIS $0.33$, ESS $=36/20=1.8$. (c) Coverage violated, low ESS, confounding."],
 "C": [r"(b) $Q_{n+1}=\frac1n(R_n+(n-1)Q_n)=Q_n+\frac1n(R_n-Q_n)$.",
       r"(b) $|G_t|\le\sum_k\gamma^kR_{\max}=R_{\max}/(1-\gamma)$. (c) No --- velocities are missing; stack frames.",
       r"(b) $10+0.9\times16.0=24.4$. (c) $v_A\approx36.67$, $v_D\approx19.82$.",
       r"(a) As in Unit IV notes; (c) polynomial in $|S|,|A|$ vs $|A|^{|S|}$ policies.",
       r"(a) Use the method of the notes; check by \texttt{rlcourse.mc}."],
}
MOCK = {
 1: ("Mock CIA-1", r"Unit I, Unit II and first half of Unit III", [
   ("A", "Answer all (Remember \& Understand)", [(r"Define reward, value function and policy, and state how they differ.", 1, "L1", 4), (r"State the reward hypothesis and give an example of a badly designed reward.", 2, "L2", 4)]),
   ("B", "Answer all (Apply \& Analyse)", [(r"$\varepsilon$-greedy with $\varepsilon=0.2$ and 5 arms: give the probability of selecting the greedy arm and each other arm. Then perform three sample-average updates for rewards $3,1,2$ on one arm.", 1, "L3", 6),
      (r"For $\gamma=0.9$ and rewards $1,2,3$ then termination, compute all returns; then compute $G_0$ for $R_1=1$ followed by infinite $+1$ rewards.", 2, "L3", 6),
      (r"Write $v_\pi$ in terms of $q_\pi$ and $q_\pi$ in terms of $v_\pi$; draw both backup diagrams.", 3, "L3", 5)])]),
 2: ("Mock CIA-2", r"Second half of Unit III, Unit IV and Unit V", [
   ("A", "Answer all (Remember \& Understand)", [(r"Distinguish prediction and control; name the DP algorithm for each.", 4, "L2", 4), (r"Define target policy, behaviour policy and coverage.", 5, "L1", 4)]),
   ("B", "Answer all (Apply \& Analyse)", [(r"Show that greedy action selection w.r.t.\ $v_*$ is optimal, using the gridworld cell next to A as an example.", 3, "L3", 5),
      (r"Perform two sweeps of value iteration for the machine-maintenance MDP and state the greedy policy after each sweep.", 4, "L3", 6),
      (r"Compute first-visit MC estimates for the episodes $A\xrightarrow{1}B\xrightarrow{2}$T and $B\xrightarrow{0}A\xrightarrow{3}$T ($\gamma=1$).", 5, "L3", 6)])]),
}
MOCK_KEYS = {1: [r"Policy: behaviour; reward: immediate goal signal; value: expected long-run reward.", r"Any sound example (e.g.\ rewarding captures in chess).",
                 r"Greedy $0.8+0.04=0.84$, each other arm $0.04$. Updates: $3$, $2$, $2$.", r"$G_2=3$, $G_1=2+2.7=4.7$, $G_0=1+4.23=5.23$; infinite: $1/(1-0.9)=10$.", r"As in the Unit III notes."],
             2: [r"Prediction: iterative policy evaluation; control: policy/value iteration.", r"As in Unit V notes.", r"$0.9\times24.4=21.96\approx22.0=v_*$.",
                 r"Sweep 1 $v_1=(10,4)$, greedy w.r.t.\ $v_1$: run in W ($7.6>4$); sweep 2 $v_2=(17.92,7.6)$, greedy w.r.t.\ $v_2$: repair in W ($11.13>10.84$), run in G.",
                 r"Episode 1: $G=(3,2)$ for $(A,B)$; episode 2: $G=(3,3)$ for $(B,A)$. $V(A)=(3+3)/2=3$, $V(B)=(2+3)/2=2.5$."]}


def extra_papers():
    for set_id, qs in EXTRA_ETA.items():
        out = [r"\begin{tabular}{@{}ll@{\hspace{2cm}}ll@{}}\textbf{Max.\ marks:} & 60 (scaled to 30) & \textbf{Duration:} & 2.5 hours\\\end{tabular}\par\medskip",
               r"\textit{Answer all five questions. Each carries 12 marks and corresponds to one unit.}",
               r"\begin{longtable}{@{}p{0.6cm}p{11.4cm}ccc@{}}\toprule Q & Question & CO & BTL & M\\\midrule "]
        out += [rf"{i} & {q} & CO{co} & {b} & {m}\\" for i, (q, co, b, m) in enumerate(qs, 1)]
        out += [r"\bottomrule\end{longtable}\section*{Key points for evaluation}\begin{enumerate}"] + [rf"\item {k}" for k in EXTRA_KEYS[set_id]] + [r"\end{enumerate}"]
        doc("13_CIA_Papers", f"ETA_Model_Paper_Set{set_id}", "Model End-Semester Paper --- CONFIDENTIAL", f"Model End-Semester Paper (Set {set_id})",
            "End Theory Assessment (60 marks, scaled to 30) with key points", r"\textcolor{crimson}{\textbf{CONFIDENTIAL --- for HoD / Examination Cell only.}}", "\n".join(out))
    for n, (ttl, units, secs) in MOCK.items():
        out = [r"\begin{tabular}{@{}ll@{\hspace{2cm}}ll@{}}\textbf{Max.\ marks:} & 25 & \textbf{Duration:} & 1 hour\\ \textbf{Coverage:} & " + units + r" & & \\\end{tabular}\par\medskip"]
        q = 0
        for s, head, items in secs:
            out.append(rf"\section*{{Section {s} --- {head}}}\begin{{longtable}}{{@{{}}p{{0.6cm}}p{{11.4cm}}ccc@{{}}}}\toprule Q & Question & CO & BTL & M\\\midrule ")
            for text, co, b, m in items:
                q += 1; out.append(rf"{q} & {text} & CO{co} & {b} & {m}\\")
            out.append(r"\bottomrule\end{longtable}")
        out += [r"\section*{Answer key}\begin{enumerate}"] + [rf"\item {k}" for k in MOCK_KEYS[n]] + [r"\end{enumerate}"]
        doc("13_CIA_Papers", f"Mock_CIA{n}_Paper_Key", "Mock CIA --- CONFIDENTIAL", ttl, "Practice paper with answer key (25 marks)",
            r"\textcolor{crimson}{\textbf{CONFIDENTIAL --- for HoD / course professor.}}", "\n".join(out))


# ---------------------------------------------------------------- 05 Lab manual
def lab_manual():
    import nbformat
    out = [r"\chapter*{Preface}\addcontentsline{toc}{chapter}{Preface}",
           r"This manual accompanies the theory course 24UADPE315 Reinforcement Learning. Each experiment is a self-contained Python program (folder \texttt{06\_Notebooks/scripts}) and an executed Jupyter notebook. The outputs reproduced here were generated by running those notebooks end-to-end with fixed random seeds, so students can check their own results against them.",
           r"\section*{Software setup}\begin{lstlisting}[language=bash]" + "\npython -m venv .venv && source .venv/bin/activate\npip install -r requirements.txt\njupyter lab 06_Notebooks/\n" + r"\end{lstlisting}",
           r"\section*{List of experiments}\begin{tabularx}{\textwidth}{cXcc}\toprule No. & Title & Unit & CO\\\midrule " +
           "".join(rf"{e['no']} & {e['title']} & {ROMAN[e['unit']]} & COPE315.{e['co']}\\" for e in LAB) + r"\bottomrule\end{tabularx}",
           r"\section*{Experiment--CO mapping}\begin{tabular}{l" + "c" * 10 + r"}\toprule CO & " + " & ".join(f"E{e['no']}" for e in LAB) + r"\\\midrule " +
           "".join(rf"COPE315.{c} & " + " & ".join(r"\checkmark" if e["co"] == c else "" for e in LAB) + r"\\" for c in range(1, 6)) + r"\bottomrule\end{tabular}",
           r"\tableofcontents"]
    for e in LAB:
        nb = nbformat.read(ROOT / "06_Notebooks" / f"{e['stem']}.ipynb", as_version=4)
        text = []
        for c in nb.cells:
            if c.cell_type == "code":
                for o in c.get("outputs", []):
                    if o.output_type == "stream" and o.name == "stdout":
                        text.append(o.text)
        output = "".join(text).strip()
        lines = output.splitlines()
        if len(lines) > 40:
            lines = lines[:40] + ["... (truncated; see the notebook for the full output)"]
        output = "\n".join(lines)
        out.append(rf"\chapter{{{e['title']}}}")
        out.append(rf"\begin{{infobox}}[Experiment {e['no']} \quad Unit {ROMAN[e['unit']]} \textbullet\ COPE315.{e['co']} \textbullet\ BTL {e['btl']}]Notebook: \texttt{{06\_Notebooks/{e['stem'].replace('_', chr(92) + '_')}.ipynb}}\end{{infobox}}")
        out.append(rf"\section*{{Aim}}{e['aim']}")
        out.append(rf"\section*{{Theory}}{e['theory']}")
        out.append(r"\section*{Algorithm}\begin{enumerate}" + "".join(rf"\item {s}" for s in e["algo"]) + r"\end{enumerate}")
        out.append(rf"\section*{{Program}}\lstinputlisting{{../06_Notebooks/scripts/{e['stem']}.py}}")
        out.append(r"\section*{Output}\begin{lstlisting}[language={},basicstyle=\ttfamily\footnotesize,backgroundcolor=\color{goldlight!60}]" + "\n" + output + "\n" + r"\end{lstlisting}")
        for f in e["figs"]:
            out.append(rf"\begin{{center}}\includegraphics[width=.8\textwidth,height=.38\textheight,keepaspectratio]{{{f}}}\end{{center}}")
        out.append(rf"\section*{{Conclusion}}{e['conclusion']}")
        out.append(r"\section*{Viva-voce questions}\begin{enumerate}" + "".join(rf"\item {v}" for v in e["viva"]) + r"\end{enumerate}")
    doc("05_Lab_Manual", "LabManual", "Lab Manual", "Laboratory Manual", "Ten experiments: aim, theory, algorithm, code, output, conclusion, viva",
        r"Python \textbullet\ NumPy \textbullet\ Matplotlib \textbullet\ Gymnasium", "\n".join(out), cls="report")


if __name__ == "__main__":
    n = question_bank(); quizzes(); assignments(); lesson_plan(); projects(); interview(); research(); career(); cia(); extra_papers()
    import build_labmanual; build_labmanual.build()   # department lab-manual format (Times New Roman)
    print(f"Generated LaTeX sources (question bank: {n} questions).")
