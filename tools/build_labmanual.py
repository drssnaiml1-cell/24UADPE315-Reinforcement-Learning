"""Generate the laboratory manual in the department format (Times New Roman, colour-coded boxes).
Called from build_docs.py; writes 05_Lab_Manual/24UADPE315_LabManual.tex."""
import pathlib
import nbformat

from content_lab import LAB
from content_lab_ext import EXT

ROOT = pathlib.Path(__file__).resolve().parent.parent
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V"}

COS = [("COPE315.1", "Understand the importance of Reinforcement Learning primitives."),
       ("COPE315.2", "Understand the RL Framework and Markov Decision Process."),
       ("COPE315.3", "Illustrate the value functions for optimal decision-making."),
       ("COPE315.4", "Implement dynamic programming to solve complex problems."),
       ("COPE315.5", "Apply the Monte Carlo methods to solve the real-world problems.")]

COVER = r"""
\begin{titlepage}
\begin{tikzpicture}[remember picture,overlay]
\fill[navy] (current page.south west) rectangle (current page.north east);
\node[fill=white,rounded corners=6pt,inner sep=8pt] at ([yshift=-3.0cm]current page.north) {\includegraphics[width=6.2cm]{sanjivani_logo.png}};
\node[text=white,font=\sffamily\bfseries\LARGE] at ([yshift=-5.0cm]current page.north) {SANJIVANI UNIVERSITY};
\node[text=gold,font=\sffamily] at ([yshift=-5.75cm]current page.north) {Department of Artificial Intelligence \& Data Science};
% agent-environment emblem
\begin{scope}[shift={([yshift=-8.1cm]current page.north)}]
\draw[gold,line width=1.2pt,rounded corners=3pt] (-2.2,-0.45) rectangle (-0.6,0.45); \node[gold,font=\sffamily\small\bfseries] at (-1.4,0) {Agent};
\draw[gold,line width=1.2pt,rounded corners=3pt] (0.6,-0.45) rectangle (2.6,0.45); \node[gold,font=\sffamily\small\bfseries] at (1.6,0) {Environment};
\draw[->,gold,line width=1.2pt] (-1.4,0.45) -- (-1.4,0.9) -- (1.6,0.9) node[midway,above,font=\sffamily\scriptsize]{action $A_t$} -- (1.6,0.45);
\draw[->,gold,line width=1.2pt] (1.6,-0.45) -- (1.6,-0.9) -- (-1.4,-0.9) node[midway,below,font=\sffamily\scriptsize]{state $S_{t+1}$, reward $R_{t+1}$} -- (-1.4,-0.45);
\end{scope}
\node[text=gold,font=\sffamily\large,align=center] at ([yshift=-10.4cm]current page.north) {L\,A\,B\,O\,R\,A\,T\,O\,R\,Y\quad M\,A\,N\,U\,A\,L};
\node[text=white,font=\sffamily\bfseries\fontsize{34}{40}\selectfont,align=center] at ([yshift=-12.2cm]current page.north) {Reinforcement\\Learning};
\node[draw=gold,line width=1pt,rounded corners=3pt,text=white,font=\sffamily,inner sep=7pt] at ([yshift=-14.6cm]current page.north) {Course Code: \textbf{24UADPE315}\quad\textbar\quad L--T--P: 3--0--0\quad\textbar\quad Credits: 3};
\node[fill=gold,rounded corners=3pt,text=navy,font=\sffamily\bfseries,inner sep=6pt] at ([yshift=-15.8cm]current page.north) {For TY B.Tech -- Artificial Intelligence \& Data Science Students};
\node[text=gold,font=\sffamily\footnotesize] at ([yshift=-17.3cm]current page.north) {PREPARED BY};
\node[text=white,font=\sffamily\bfseries\Large] at ([yshift=-18.0cm]current page.north) {Dr.\ S.\ Satyanarayana, Ph.D., PDF (AI)};
\node[text=white,font=\sffamily\small,align=center] at ([yshift=-18.85cm]current page.north) {Professor \& Research Supervisor, Department of AI \& DS\\Sanjivani University, Kopargaon};
\node[fill=white,rounded corners=4pt,text width=11cm,inner sep=10pt,font=\sffamily\small,anchor=north] at ([yshift=-20.4cm]current page.north) {%
\textbf{\color{navy}STUDENT DETAILS}\par\medskip
\begin{tabular}{@{}p{3.2cm}p{7.2cm}@{}}
Name & \rule{7cm}{.4pt}\\[8pt] Roll No.\ \textbar\ PRN & \rule{7cm}{.4pt}\\[8pt] Division \textbar\ Batch & \rule{7cm}{.4pt}\\[8pt] Academic Year & \rule{7cm}{.4pt}\\
\end{tabular}};
\end{tikzpicture}
\end{titlepage}
"""


def colour_legend():
    items = [("cAim", "Aim", "what you will implement"), ("cDesc", "Description", "the idea in plain words"),
             ("cEx", "Example", "a small case solved by hand"), ("cMath", "Mathematics", "formulas and theory"),
             ("cDiag", "Diagram", "the picture to remember"), ("cAlg", "Algorithm", "step-by-step procedure"),
             ("cCode", "Python Code", "complete tested program"), ("cIn", "Input", "data and parameters"),
             ("cOut", "Output", "what the program prints"), ("cViva", "Viva", "questions for self-check")]
    rows = []
    for i in range(0, 10, 2):
        (c1, h1, d1), (c2, h2, d2) = items[i], items[i + 1]
        rows.append(rf"\textcolor{{{c1}}}{{\rule[-2pt]{{4pt}}{{11pt}}}}\ \textbf{{\color{{{c1}}}{h1}}} & {{\small {d1}}} & "
                    rf"\textcolor{{{c2}}}{{\rule[-2pt]{{4pt}}{{11pt}}}}\ \textbf{{\color{{{c2}}}{h2}}} & {{\small {d2}}}\\")
    return r"\begin{tabularx}{\textwidth}{@{}p{3cm}Xp{3cm}X@{}}" + "\n".join(rows) + r"\end{tabularx}"


def front_matter():
    out = [r"\renewcommand{\currentexp}{Course Information}", r"\section*{\color{navy}Course Information}",
           r"\begin{tabularx}{\textwidth}{@{}>{\raggedright\arraybackslash\bfseries\leavevmode\color{navy}}p{3.4cm}X@{}}\toprule",
           r"Course Code & 24UADPE315\\ Course Title & Reinforcement Learning\\ Class & TY B.Tech -- Artificial Intelligence \& Data Science\\",
           r"Category & Professional Elective Course (PEC)\\ Type & Theory (laboratory demonstrations and self-learning)\\ L--T--P & 3--0--0 \quad (Credits: 3)\\",
           r"Prerequisites & Basic programming (Python); probability and linear algebra at first-year level\\",
           r"Software & Python 3.10 or later with NumPy, Matplotlib and Gymnasium (\texttt{pip install -r requirements.txt}). Every program runs end-to-end with fixed random seeds.\\\bottomrule\end{tabularx}",
           r"\subsection*{\color{navy}Course Outcomes}",
           r"\begin{tabularx}{\textwidth}{@{}>{\bfseries}p{2.2cm}X@{}}\rowcolor{navy}\color{white}CO & \color{white}\textbf{After completing the course, the student will be able to}\\"]
    out += [rf"{c} & {d}\\" for c, d in COS]
    out += [r"\end{tabularx}", r"\subsection*{\color{navy}How Each Experiment Is Organised (Colour Code)}", colour_legend(), r"\clearpage",
            r"\renewcommand{\currentexp}{List of Experiments}", r"\section*{\color{navy}List of Experiments}",
            r"\begin{tabularx}{\textwidth}{@{}c>{\raggedright\arraybackslash}Xcccc c@{}}\rowcolor{navy}\color{white}\textbf{No.} & \color{white}\textbf{Laboratory Experiment / Practical Title} & \color{white}\textbf{CO} & \color{white}\textbf{Page} & \color{white}\textbf{Date} & \color{white}\textbf{Marks} & \color{white}\textbf{Sign}\\"]
    for e in LAB:
        out.append(rf"{e['no']} & {e['title']} & {e.get('co_label', 'CO315.' + str(e['co']))} & \pageref{{exp:{e['no']}}} & & & \\\midrule")
    out += [r"\end{tabularx}", r"\subsection*{\color{navy}Roadmap of the Laboratory}", r"\begin{center}\begin{tikzpicture}"]
    road = [("navy", "Bandits", "Exp. 1--2"), ("cDesc", "MDPs", "Exp. 3--4"), ("cEx", "Bellman", "Exp. 5--6"),
            ("cMath", "Dynamic Prog.", "Exp. 7--8"), ("cDiag", "Monte Carlo", "Exp. 9"), ("cViva", "Off-policy MC", "Exp. 10"), ("gray", "TD bridge", "Exp. 11")]
    for i, (c, h, s) in enumerate(road):
        out.append(rf"\node[fill={c},text=white,rounded corners=2pt,minimum width=2.25cm,minimum height=0.95cm,align=center,font=\sffamily\footnotesize] at ({i*2.4},0) {{\textbf{{{h}}}\\{s}}};")
    out += [r"\end{tikzpicture}\end{center}",
            r"\subsection*{\color{navy}General Instructions}",
            r"\begin{tcolorbox}[labbox,colframe=navy,colbacktitle=navy,title={BEFORE, DURING AND AFTER EACH SESSION}]\begin{enumerate}",
            r"\item Read the Aim, Description and Mathematics of the experiment before coming to the laboratory.",
            r"\item Solve the worked example by hand first; a program is easy to debug only when you know the expected answer.",
            r"\item Type the program yourself, save it with the file name shown on the code box, and run it with \texttt{python filename.py} (or open the matching notebook in \texttt{06\_Notebooks}).",
            r"\item Compare your output with the Output box. Then change the input (see the Input box) and explain the new output.",
            r"\item Record the aim, algorithm, program, input, output and result in your journal and prepare the viva questions.",
            r"\end{enumerate}\end{tcolorbox}"]
    return "\n".join(out)


def program_output(stem):
    nb = nbformat.read(ROOT / "06_Notebooks" / f"{stem}.ipynb", as_version=4)
    text = "".join(o.text for c in nb.cells if c.cell_type == "code" for o in c.get("outputs", [])
                   if o.output_type == "stream" and o.name == "stdout").strip()
    lines = text.splitlines()
    if len(lines) > 42:
        lines = lines[:42] + ["... (see the notebook for the complete output)"]
    return "\n".join(lines)


def experiment(e):
    x = EXT[e["no"]]
    fname = f"{e['stem']}.py"
    co = e.get("co_label", f"CO315.{e['co']}")
    out = [rf"\experiment{{{e['no']}}}{{{e['title']}}}{{{co}}}{{{x['short']}}}",
           rf"\begin{{AIM}}{e['aim']}\end{{AIM}}",
           rf"\begin{{DESC}}{x['desc']}\end{{DESC}}",
           rf"\begin{{DIAG}}{{{x['diag_title']}}}\centering{x['diag']}\end{{DIAG}}",
           rf"\begin{{EXAMPLE}}{x['example']}\end{{EXAMPLE}}",
           rf"\begin{{MATHS}}{x['maths']}\par\smallskip\textbf{{Theory in brief.}} {e['theory']}\end{{MATHS}}",
           r"\begin{ALGO}\begin{enumerate}" + "".join(rf"\item {s}" for s in e["algo"]) + r"\end{enumerate}\end{ALGO}",
           rf"\begin{{CODE}}{{{fname.replace('_', chr(92) + '_')}}}\lstinputlisting[style=lab]{{../06_Notebooks/scripts/{fname}}}\end{{CODE}}",
           rf"\begin{{INPUT}}{x['inp']}\end{{INPUT}}",
           r"\begin{OUTPUT}\begin{lstlisting}[style=out]" + "\n" + program_output(e["stem"]) + "\n" + r"\end{lstlisting}"]
    for f in e["figs"]:
        out.append(rf"\begin{{center}}\includegraphics[width=.78\linewidth,height=.32\textheight,keepaspectratio]{{{f}}}\end{{center}}")
    out += [r"\end{OUTPUT}",
            rf"\begin{{RESULT}}{e['conclusion']}\end{{RESULT}}",
            r"\begin{VIVA}\begin{enumerate}" + "".join(rf"\item {v}" for v in e["viva"]) + r"\end{enumerate}\end{VIVA}"]
    return "\n".join(out)


def build():
    body = [r"\documentclass[11pt,oneside]{article}", r"\usepackage{labmanual}",
            r"\graphicspath{{../06_Notebooks/figures/}}", r"\hypersetup{pdftitle={Laboratory Manual - 24UADPE315 Reinforcement Learning}}",
            r"\begin{document}", COVER, r"\setcounter{page}{1}", front_matter()]
    body += [experiment(e) for e in LAB]
    body += [r"\end{document}"]
    p = ROOT / "05_Lab_Manual" / "24UADPE315_LabManual.tex"
    p.write_text("\n".join(body))
    return p


if __name__ == "__main__":
    print(build())
