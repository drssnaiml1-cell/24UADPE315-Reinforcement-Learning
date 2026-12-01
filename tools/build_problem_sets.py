"""Problem sets in the style of leading RL courses: a typeset WRITTEN part (Foundation: derivations and
proofs; Application: calculations and modelling) and an autograded PROGRAMMING part (Production).
Writes 18_Problem_Sets/24UADPE315_PS{n}.tex (public) and 18_Problem_Sets/solutions/*_Solutions.tex
(git-ignored; for the course professor only)."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "18_Problem_Sets"

POLICY = r"""\begin{infobox}[Submission and honour code]
\begin{itemize}[leftmargin=12pt]
\item \textbf{Written part:} typeset in \LaTeX\ (template: this file) and submit one PDF. Show every step.
\item \textbf{Programming part:} complete \texttt{ps\NUM/\FILE}; run \texttt{python -m pytest 18\_Problem\_Sets/ps\NUM} until every test passes. Use only Python and NumPy --- no RL libraries and no import of \texttt{rlcourse} algorithms. Code that crashes or reads external files is not graded.
\item \textbf{Collaboration:} you may discuss ideas, but write every answer and every line of code yourself and list the people you discussed with. Do not post solutions publicly (for example in a public Git repository).
\item \textbf{AI assistants:} allowed for explaining concepts; not allowed for producing answers or code you submit. Disclose any use.
\end{itemize}\end{infobox}"""

PS = {
1: dict(units="Units I--II", cos="COPE315.1, COPE315.2", file="bandit\\_agents.py", due="end of Week 5",
  written=[
   ("Foundation", 4, r"Prove that the sample average $Q_{n+1}=\frac1n\sum_{i=1}^nR_i$ satisfies $Q_{n+1}=Q_n+\frac1n(R_n-Q_n)$."),
   ("Foundation", 6, r"For constant step size $\alpha\in(0,1]$ show $Q_{n+1}=(1-\alpha)^nQ_1+\sum_{i=1}^n\alpha(1-\alpha)^{n-i}R_i$ and that the weights sum to 1. Which step-size condition fails, and why is that desirable for non-stationary problems?"),
   ("Foundation", 4, r"Show that the baseline $\bar R$ does not change the expected gradient-bandit update, i.e.\ $\sum_a\partial\pi(a)/\partial H(b)=0$."),
   ("Application", 6, r"At $t=20$ with $c=1$, arms have $(Q,N)=(0.8,10),(0.5,6),(0.6,4)$. Compute every UCB score and the selected arm. Repeat with $c=0.1$ and explain the difference."),
   ("Application", 6, r"Formulate a hospital bed-allocation problem as a finite MDP: give states, actions, reward, $\gamma$, and argue whether your state is Markov."),
   ("Application", 4, r"With $\gamma=0.9$ and rewards $1,0,0,5$ then termination, compute $G_0,\dots,G_3$; then compute $G_0$ when $R_1=2$ is followed by an infinite sequence of 7s."),
  ]),
2: dict(units="Units III--IV", cos="COPE315.3, COPE315.4", file="dp\\_agents.py", due="end of Week 10",
  written=[
   ("Foundation", 5, r"Derive the Bellman expectation equation for $q_\pi$ from the definition $q_\pi(s,a)=\E_\pi[G_t\mid S_t=s,A_t=a]$."),
   ("Foundation", 6, r"Prove that the Bellman operator $T^\pi v=r_\pi+\gamma P_\pi v$ is a $\gamma$-contraction in the max-norm, and conclude that iterative policy evaluation converges for $\gamma<1$."),
   ("Foundation", 6, r"State and prove the policy improvement theorem."),
   ("Application", 5, r"Solve the two-state MDP of the notes (X: reward 2, go to Y; Y: reward 0, go to X or stay with probability 0.5) for $\gamma=0.9$ using the matrix form."),
   ("Application", 4, r"Perform two sweeps of in-place value iteration on the 3-state chain (\texttt{go}: right, $-1$; \texttt{stay}: $-2$; $\gamma=1$) and give $\pi_*$."),
   ("Application", 4, r"Explain why the optimal slippery-FrozenLake policy moves left from the start state."),
  ]),
3: dict(units="Unit V", cos="COPE315.5", file="mc\\_agents.py", due="end of Week 14",
  written=[
   ("Foundation", 6, r"Show that the first-visit ordinary importance-sampling estimator is unbiased for $v_\pi(s)$, assuming coverage."),
   ("Foundation", 5, r"Show that the weighted IS estimate after a single return equals that return, and explain why the estimator is biased yet consistent."),
   ("Foundation", 5, r"Show that $\E_b[\rho_{t:T-1}R_{t+k+1}]=\E_b[\rho_{t:t+k}R_{t+k+1}]$ and use it to justify per-decision importance sampling."),
   ("Application", 6, r"For the two episodes $A\xrightarrow{2}B\xrightarrow{-1}A\xrightarrow{3}$T and $B\xrightarrow{1}B\xrightarrow{2}A\xrightarrow{0}$T ($\gamma=1$), compute first-visit and every-visit estimates of $V(A)$ and $V(B)$."),
   ("Application", 8, r"A hospital wants to evaluate a new dosing policy from historical records without deploying it. Propose an off-policy evaluation plan, the data you need, and two risks."),
  ]),
}

SOLUTIONS = {
1: [r"$Q_{n+1}=\frac1n\big(R_n+(n-1)Q_n\big)=Q_n+\frac1n(R_n-Q_n)$.",
    r"Unroll $Q_{n+1}=\alpha R_n+(1-\alpha)Q_n$ repeatedly. Weights: $(1-\alpha)^n+\alpha\sum_{i=1}^n(1-\alpha)^{n-i}=(1-\alpha)^n+1-(1-\alpha)^n=1$. $\sum\alpha_n^2<\infty$ fails, so estimates keep moving --- they continue to track changing values.",
    r"The baseline contributes $\E_{A\sim\pi}\big[\bar R(\mathbb 1_{a=A}-\pi(a))\big]=\bar R\big(\pi(a)-\pi(a)\big)=0$ to the expected update of every $H(a)$, because $\bar R$ does not depend on the action taken. Equivalently $\sum_x\partial\pi(x)/\partial H(a)=\partial(\sum_x\pi(x))/\partial H(a)=0$.",
    r"$\ln20=2.996$. $c=1$: $0.8+0.547=1.347$, $0.5+0.707=1.207$, $0.6+0.865=1.465$ $\Rightarrow$ arm 3. $c=0.1$: $0.855,0.571,0.687\Rightarrow$ arm 1: a small $c$ makes UCB nearly greedy.",
    r"Example: state = (beds free, queue by severity, hour); actions = admit/defer/transfer; reward = $-$(waiting cost) $-$ penalty for overflow; $\gamma\approx0.99$. Markov only if arrivals depend on the current state alone; include hour and recent arrival rate to approximate.",
    r"$G_3=5$, $G_2=4.5$, $G_1=4.05$, $G_0=1+0.9(4.05)=4.645$. Infinite 7s: $G_1=7/(1-0.9)=70$, $G_0=2+0.9\cdot70=65$."],
2: [r"$q_\pi(s,a)=\E[R_{t+1}+\gamma G_{t+1}\mid s,a]=\sum_{s',r}p(s',r|s,a)[r+\gamma\sum_{a'}\pi(a'|s')q_\pi(s',a')]$.",
    r"$\|T^\pi u-T^\pi v\|_\infty=\gamma\|P_\pi(u-v)\|_\infty\le\gamma\|u-v\|_\infty$ since rows of $P_\pi$ are probability vectors. Banach's fixed-point theorem gives a unique fixed point $v_\pi$ and geometric convergence.",
    r"Statement as in the notes. Proof: $v_\pi(s)\le q_\pi(s,\pi'(s))=\E[R_{t+1}+\gamma v_\pi(S_{t+1})|S_t=s,A_t=\pi'(s)]\le\E_{\pi'}[R_{t+1}+\gamma q_\pi(S_{t+1},\pi'(S_{t+1}))|S_t=s]\le\dots\le v_{\pi'}(s)$.",
    r"$v(X)=2+0.9v(Y)$, $v(Y)=0.45v(X)+0.45v(Y)\Rightarrow v(Y)=\frac{0.45}{0.55}v(X)$. Then $v(X)=2+0.9\cdot0.818v(X)\Rightarrow v(X)=2/0.2636=7.586$, $v(Y)=6.207$.",
    r"Sweep 1: $V=(-1,-1)$. Sweep 2: $V(s_1)=\max(-2,-3)=-2$, $V(s_2)=-1$. $\pi_*=$ \texttt{go} in both states.",
    r"Each intended move succeeds with probability $1/3$; moving left from the start keeps the agent against the wall, so the sideways slips are towards safe cells rather than towards the hole at (1,1)."],
3: [r"$\E_b[\rho_{t:T-1}G_t|S_t=s]=\sum_\tau\Pr_b(\tau)\frac{\Pr_\pi(\tau)}{\Pr_b(\tau)}G(\tau)=\E_\pi[G_t|S_t=s]=v_\pi(s)$; averaging i.i.d.\ unbiased terms stays unbiased.",
    r"One return: $\rho G/\rho=G$ (if $\rho\neq0$), whose expectation is $v_b(s)$, not $v_\pi(s)$: biased. As $n\to\infty$ numerator and denominator converge to $\E_b[\rho G]$ and $\E_b[\rho]=1$, so the ratio $\to v_\pi(s)$: consistent.",
    r"Factors $\pi(A_j|S_j)/b(A_j|S_j)$ for $j>t+k$ are independent of $R_{t+k+1}$ given the history and have expectation 1, so they drop out. Weight each reward by its own truncated ratio $\Rightarrow$ same mean, lower variance.",
    r"Ep.\ 1 returns: $G=(4,2,3)$ for $(A,B,A)$. Ep.\ 2: $G=(3,2,0)$ for $(B,B,A)$. First-visit: $V(A)=(4+0)/2=2$, $V(B)=(2+3)/2=2.5$. Every-visit: $V(A)=(4+3+0)/3=2.33$, $V(B)=(2+3+2)/3=2.33$.",
    r"Need logged states, actions, outcomes and the behaviour (clinician) action probabilities; estimate $b$ if not logged; use weighted / doubly-robust IS with confidence intervals; check coverage. Risks: unmeasured confounding; high variance where the new policy differs from practice; reward mis-specification."],
}


def ps_tex(n, ps, solutions=False):
    rows = []
    for i, (lvl, pts, q) in enumerate(ps["written"], 1):
        rows.append(rf"\item[\textbf{{Q{i}}}] \textsf{{\small\color{{{'navy' if lvl == 'Foundation' else 'gold!60!black'}}}[{lvl} \textbullet\ {pts} pts]}}\ {q}")
        if solutions:
            rows.append(rf"\begin{{keyidea}}[Solution]{SOLUTIONS[n][i-1]}\end{{keyidea}}")
    wpts = sum(p for _, p, _ in ps["written"])
    body = [rf"\section*{{Problem Set {n} --- {ps['units']}}}",
            rf"\textbf{{Course outcomes:}} {ps['cos']} \quad \textbf{{Due:}} {ps['due']} \quad \textbf{{Marks:}} written {wpts} + programming 30",
            "" if solutions else POLICY.replace(r"\NUM", str(n)).replace(r"\FILE", ps["file"]),
            r"\section*{Part A --- Written (Foundation \& Application)}",
            r"\begin{enumerate}[leftmargin=1.2cm]" + "\n".join(rows) + r"\end{enumerate}",
            r"\section*{Part B --- Programming (Production)}",
            rf"Implement every function in \texttt{{18\_Problem\_Sets/ps{n}/{ps['file']}}}. Each function's docstring is its specification. The autograder \texttt{{test\_ps{n}.py}} awards the points shown in each test name; a function that is not implemented yet is reported as \emph{{skipped}}. Production expectations: clear names, docstrings, no global state, deterministic results for a given random generator, and no modification of input arrays unless specified.",
            r"\begin{lstlisting}[language=bash]" + f"\npython -m pytest 18_Problem_Sets/ps{n} -v\n" + r"\end{lstlisting}"]
    title = f"Problem Set {n}" + (" --- Solutions" if solutions else "")
    tag = r"\textcolor{crimson}{\textbf{CONFIDENTIAL --- course professor only}}" if solutions else f"{ps['units']} \\textbullet\\ written + autograded programming"
    return rf"""\documentclass[11pt,oneside]{{article}}
\usepackage{{rlpack}}
\setdoctype{{Problem Set {n}}}
\begin{{document}}
\rltitlepage{{{title}}}{{{ps['units']}: written and programming assignment}}{{{tag}}}
{chr(10).join(body)}
\end{{document}}
"""


if __name__ == "__main__":
    for n, ps in PS.items():
        (D / f"24UADPE315_PS{n}.tex").write_text(ps_tex(n, ps))
        (D / "solutions" / f"24UADPE315_PS{n}_Solutions.tex").write_text(ps_tex(n, ps, True))
    print("problem sets written")
