r"""Extra lab-manual content in the department format: short title, description, diagram,
worked example, mathematics and input, for each experiment (keys = experiment number)."""

EXT = {
1: dict(short="Multi-armed Bandits",
 desc=r"""A $k$-armed bandit is a slot machine with $k$ levers. Pulling lever $a$ pays a random reward whose mean $q_*(a)$ is unknown. The learner must earn as much as possible in 1000 pulls, so it has to balance \emph{exploitation} (pull the lever that looks best) and \emph{exploration} (try other levers to learn more).
\begin{itemize}
\item \textbf{Greedy} always pulls $\arg\max_a Q(a)$ --- it can lock on to a poor lever after one lucky reward.
\item \textbf{$\varepsilon$-greedy} explores a random lever with probability $\varepsilon$.
\item \textbf{Optimistic initial values} ($Q_1=+5$) make every early reward disappointing, so even a greedy agent tries all levers.
\end{itemize}
The 10-armed testbed averages 2000 random problems so that the learning curves are smooth.""",
 diag_title="the 10-armed testbed and $\\varepsilon$-greedy choice",
 diag=r"""\begin{tikzpicture}
\node[bx,minimum width=2.2cm,minimum height=1cm] (ag) at (0,0) {Agent\\$Q(a),\,N(a)$};
\node[draw=cDiag,fill=cDiag!10,diamond,aspect=2,align=center,font=\scriptsize,inner sep=1pt] (d) at (3.6,0) {random\\$<\varepsilon$?};
\draw[->,thick] (ag) -- (d);
\node[gx,font=\scriptsize] (ex) at (6.6,0.9) {explore: random arm};
\node[gx,font=\scriptsize] (gr) at (6.6,-0.9) {exploit: $\arg\max_a Q(a)$};
\draw[->,thick] (d) -- node[above,lb]{yes} (ex); \draw[->,thick] (d) -- node[below,lb]{no} (gr);
\foreach \i/\h in {1/0.5,2/0.95,3/0.45,4/0.1,5/1.15,6/0.6,7/0.3,8/0.75,9/0.5,10/0.4}{
  \fill[navy!70] (8.6+0.38*\i,-0.9) rectangle ++(0.28,\h);
  \node[font=\tiny] at (8.74+0.38*\i,-1.1) {\i};}
\node[lb] at (10.7,0.65) {true values $q_*(a)$ (unknown)};
\draw[->,thick] (ex.east) -- (8.85,0.4); \draw[->,thick] (gr.east) -- (8.85,-0.5);
\draw[->,thick,cDiag] (10.7,-1.35) -- ++(0,-0.35) -| node[pos=.25,below,lb]{reward $R\sim\mathcal N(q_*(A),1)$, update $Q(A)$} (ag.south);
\end{tikzpicture}""",
 example=r"""A 3-armed bandit, $\varepsilon=0.1$, all $Q_1=0$. Observed (action, reward): $(1,2),(2,0),(1,4),(3,1),(1,3)$.
\begin{center}\small\begin{tabular}{cccccl}\toprule Step & $A$ & $R$ & $N(1..3)$ & $Q(1..3)$ & Greedy?\\\midrule
1&1&2&1,0,0&2,0,0&tie --- random\\2&2&0&1,1,0&2,0,0&no (exploratory)\\3&1&4&2,1,0&3,0,0&yes\\4&3&1&2,1,1&3,0,1&no (exploratory)\\5&1&3&3,1,1&3,0,1&yes\\\bottomrule\end{tabular}\end{center}
At step 3: $Q(1)=2+\tfrac12(4-2)=3$. Steps 2 and 4 must have been exploratory because arm 1 was strictly best.""",
 maths=r"""Action value: $q_*(a)=\mathbb E[R_t\mid A_t=a]$.\quad Incremental sample average:
\[ Q_{n+1}=Q_n+\frac1n\,[R_n-Q_n]\qquad(\text{memory }O(1)\text{ per arm}). \]
Constant step size (optimistic agent): $Q_{n+1}=Q_n+\alpha[R_n-Q_n]$.\quad $\varepsilon$-greedy selects the greedy arm with probability $1-\varepsilon+\varepsilon/k$.""",
 inp=r"""Set at the top of the program: \texttt{K = 10} arms, \texttt{STEPS = 1000}, \texttt{RUNS = 2000}; $\varepsilon\in\{0,0.01,0.1\}$; optimistic agent \texttt{q0 = 5.0, alpha = 0.1}. Try $\varepsilon=0.2$, or $Q_1=+2$, and explain the change in the curves."""),

2: dict(short="UCB, Gradient Bandits, Non-stationarity",
 desc=r"""Three refinements of the basic bandit agent:
\begin{itemize}
\item \textbf{Upper-Confidence-Bound (UCB)} adds an uncertainty bonus, so rarely tried arms are explored systematically instead of at random.
\item \textbf{Gradient bandit} learns a \emph{preference} $H(a)$ for each arm and chooses by soft-max; a baseline $\bar R$ tells the agent whether a reward was better or worse than usual.
\item \textbf{Non-stationary tracking}: when true values drift, a constant step size $\alpha$ forgets old rewards and keeps tracking, whereas the sample average $1/n$ stops adapting.
\end{itemize}""",
 diag_title="UCB bonus and soft-max preferences",
 diag=r"""\begin{tikzpicture}
\foreach \i/\q/\b in {1/1.2/0.6,2/0.9/0.85,3/0.4/1.5}{
  \fill[navy!70] (\i*1.3,0) rectangle ++(0.6,\q);
  \fill[cDiag!70] (\i*1.3,\q) rectangle ++(0.6,\b);
  \node[font=\scriptsize] at (\i*1.3+0.3,-0.25) {arm \i};}
\node[lb,anchor=west] at (5.0,1.9) {\textcolor{navy}{\rule{7pt}{7pt}} estimate $Q_t(a)$};
\node[lb,anchor=west] at (5.0,1.5) {\textcolor{cDiag}{\rule{7pt}{7pt}} bonus $c\sqrt{\ln t/N_t(a)}$};
\node[lb,anchor=west] at (5.0,1.1) {pick the tallest bar: arm 3};
\node[bx] (h) at (10.2,1.3) {preferences\\$H(1),H(2),H(3)$};
\node[gx] (p) at (10.2,-0.2) {$\pi(a)=\dfrac{e^{H(a)}}{\sum_b e^{H(b)}}$};
\draw[->,thick] (h) -- node[right,lb]{soft-max} (p);
\draw[->,thick,cDiag] (p.east) -- ++(0.6,0) |- node[pos=.25,right,lb]{$H\mathrel{+}=\alpha(R-\bar R)(\mathbb 1-\pi)$} (h.east);
\end{tikzpicture}""",
 example=r"""\textbf{UCB} at $t=10$, $c=2$, $\ln 10=2.303$: arm 1 $(Q=1.2,N=6)$ scores $1.2+2\sqrt{2.303/6}=2.44$; arm 2 $(0.9,3)$ scores $0.9+1.75=2.65$; arm 3 $(0.4,1)$ scores $0.4+3.03=3.43$ $\Rightarrow$ pick arm 3, the most uncertain.\par
\textbf{Gradient bandit}: $H=(0,0,0)$, $\pi=(\tfrac13,\tfrac13,\tfrac13)$, $\alpha=0.3$, $\bar R=1$; arm 2 chosen with $R=3$. Then $H(2)=0.3\cdot2\cdot\tfrac23=0.4$, $H(1)=H(3)=-0.3\cdot2\cdot\tfrac13=-0.2$, new $\pi=(0.262,0.477,0.262)$.""",
 maths=r"""\[ A_t=\arg\max_a\Big[Q_t(a)+c\sqrt{\tfrac{\ln t}{N_t(a)}}\Big],\qquad H_{t+1}(a)=H_t(a)+\alpha(R_t-\bar R_t)\big(\mathbb 1_{a=A_t}-\pi_t(a)\big). \]
Constant-$\alpha$ estimate $=(1-\alpha)^nQ_1+\sum_i\alpha(1-\alpha)^{n-i}R_i$ (exponential recency weighting). Convergence of step sizes requires $\sum\alpha_n=\infty$ and $\sum\alpha_n^2<\infty$.""",
 inp=r"""UCB \texttt{c = 2.0}; gradient bandit \texttt{alpha} $\in\{0.1,0.4\}$ with true values centred at $+4$; non-stationary walk $\sigma=0.01$, \texttt{steps = 10000}, \texttt{alpha = 0.1}. Try $c=0.5$ and $c=5$; try $\alpha=0.05$ on the drifting bandit."""),

3: dict(short="Gridworld MDP and Returns",
 desc=r"""A Markov decision process (MDP) is defined by states, actions, rewards and the dynamics $p(s',r\mid s,a)$. We build the $4\times4$ gridworld of Sutton \& Barto: the two shaded corners are terminal, every move costs $-1$, and moving into a wall leaves the agent where it is. The agent--environment loop is run with a random policy and the \emph{return} of each episode is computed, showing how the discount factor $\gamma$ changes what the agent values.""",
 diag_title="the $4\\times4$ gridworld and one episode",
 diag=r"""\begin{tikzpicture}[scale=0.85]
\foreach \s in {0,...,15}{ \pgfmathtruncatemacro{\r}{\s/4} \pgfmathtruncatemacro{\c}{mod(\s,4)}
  \ifnum\s=0 \def\f{goldlight}\else\ifnum\s=15 \def\f{goldlight}\else\def\f{white}\fi\fi
  \draw[navy,fill=\f] (\c,-\r) rectangle ++(1,1); \node[font=\tiny,text=black!50] at (\c+0.18,-\r+0.82) {\s};}
\draw[->,very thick,cDiag] (1.5,-1.5) -- (0.5,-1.5) -- (0.5,-0.5) -- (0.5,0.45);
\node[circle,fill=cDesc,inner sep=2pt] at (1.5,-1.5) {};
\node[lb,anchor=west] at (4.4,-0.2) {$S_0=5\xrightarrow{\leftarrow,\,-1}4\xrightarrow{\uparrow,\,-1}0$ (terminal)};
\node[lb,anchor=west] at (4.4,-0.8) {return $G_0=-1-1=-2$ (with $\gamma=1$)};
\node[lb,anchor=west] at (4.4,-1.6) {Actions: $\uparrow\ \rightarrow\ \downarrow\ \leftarrow$; reward $-1$ per move;};
\node[lb,anchor=west] at (4.4,-2.0) {walls leave the state unchanged.};
\end{tikzpicture}""",
 example=r"""$\gamma=0.5$, rewards $R_1=-1,R_2=2,R_3=6,R_4=3,R_5=2$, then terminal. Compute backwards with $G_t=R_{t+1}+\gamma G_{t+1}$, $G_5=0$:
\[ G_4=2,\quad G_3=3+0.5(2)=4,\quad G_2=6+0.5(4)=8,\quad G_1=2+0.5(8)=6,\quad G_0=-1+0.5(6)=2. \]""",
 maths=r"""Dynamics: $\sum_{s'}\sum_r p(s',r\mid s,a)=1$.\quad Return: $G_t=\sum_{k=0}^{\infty}\gamma^kR_{t+k+1}=R_{t+1}+\gamma G_{t+1}$.\quad Bound: $|G_t|\le R_{\max}/(1-\gamma)$ for $\gamma<1$.\quad Episodic tasks are continuing tasks that enter an absorbing state with zero reward.""",
 inp=r"""\texttt{GridWorld(n=4)}; random policy; start state 9; $\gamma\in\{1,0.9,0.5\}$ and $\{1,0.9,0.7\}$ for the histogram; 3000 episodes. Try a $5\times5$ grid (\texttt{n=5}) and start state 12."""),

4: dict(short="Recycling Robot: Action Values",
 desc=r"""The recycling robot has a battery that is \texttt{high} or \texttt{low}. It can \texttt{search} for cans, \texttt{wait}, or (when low) \texttt{recharge}. Searching on a low battery may run it flat ($-3$, the robot is rescued). We encode the dynamics table, check the \emph{Markov property} empirically, and estimate the long-run value $q_\pi(s,a)$ of every action \emph{incrementally} from sampled returns, comparing with the exact solution.""",
 diag_title="transition graph of the recycling robot",
 diag=r"""\begin{tikzpicture}[font=\scriptsize]
\node[st,minimum size=13mm,font=\small\bfseries] (h) at (0,0) {high}; \node[st,minimum size=13mm,font=\small\bfseries] (l) at (7,0) {low};
\draw[->,thick] (h) to[bend left=18] node[above]{search: $1-\alpha$, $r_s$} (l);
\draw[->,thick] (h) to[loop left] node[left,align=center]{search: $\alpha$, $r_s$\\wait: $1$, $r_w$} (h);
\draw[->,thick] (l) to[loop right] node[right,align=center]{search: $\beta$, $r_s$\\wait: $1$, $r_w$} (l);
\draw[->,thick,cViva] (l) to[bend left=18] node[below]{search: $1-\beta$, $-3$ (rescued)} (h);
\draw[->,thick,cDesc] (l) to[bend right=40] node[above]{recharge: $1$, $0$} (h);
\end{tikzpicture}""",
 example=r"""With $\alpha=0.8,\beta=0.6,r_s=2,r_w=1$: expected immediate reward of searching when low $=0.6(2)+0.4(-3)=0$, of waiting $=1$ --- a short-sighted agent would wait.\par
Incremental average of returns $12.8,14.1,12.4,13.5$ after $(\texttt{low},\texttt{recharge})$: $Q=12.8\to13.45\to13.10\to13.20$, equal to the batch mean $52.8/4$.""",
 maths=r"""$q_\pi(s,a)=\mathbb E_\pi[G_t\mid S_t=s,A_t=a]$;\quad exact values solve $q=r+\gamma P^\pi q$.\quad Incremental estimate $Q_{n+1}=Q_n+\frac1n(G_n-Q_n)$.\quad Markov property: $\Pr\{S_{t+1}\mid S_t,A_t,S_{t-1},\dots\}=\Pr\{S_{t+1}\mid S_t,A_t\}$.""",
 inp=r"""\texttt{alpha\_ = 0.8, beta\_ = 0.6, r\_search = 2, r\_wait = 1, GAMMA = 0.9}; policy \texttt{PI}; horizon \texttt{H = 80}; \texttt{N\_EP = 3000} returns per pair. Try \texttt{beta\_ = 0.3}: which action becomes best in \texttt{low}?"""),

5: dict(short="Bellman Expectation Equation",
 desc=r"""The value of a state under a policy satisfies the \emph{Bellman expectation equation}: value now = expected immediate reward + discounted value of the next state. For a fixed policy this is a set of linear equations. We solve it exactly for the $5\times5$ gridworld (moves off the grid cost $-1$; every action in A gives $+10$ and jumps to A$'$; in B $+5$ and jumps to B$'$) and also by repeating the backup until convergence.""",
 diag_title="backup diagram for $v_\\pi$",
 diag=r"""\begin{tikzpicture}[ac/.style={circle,fill=navy,minimum size=3mm,inner sep=0}]
\node[st] (s) at (0,0) {$s$};
\foreach \x/\n in {-1.5/a1,1.5/a2}{\node[ac] (\n) at (\x,-1.2) {}; \draw[thick] (s)--(\n);}
\foreach \x/\p [count=\i] in {-2.2/a1,-0.8/a1,0.8/a2,2.2/a2}{\node[st] (n\i) at (\x,-2.5) {$s'$}; \draw[thick] (\p)--(n\i);}
\node[lb] at (-1.1,-0.45) {$\pi(a|s)$}; \node[lb] at (-2.3,-1.75) {$p(s',r|s,a)$};
\node[lb,anchor=west,text width=7.2cm] at (3.3,-1.2) {Open circles = states, filled circles = actions. The value of $s$ is backed up from all actions (weighted by $\pi$) and all successor states (weighted by $p$), each contributing $r+\gamma v_\pi(s')$.};
\end{tikzpicture}""",
 example=r"""Two-state MDP, $\gamma=0.5$: from X reward 2, go to Y; from Y reward 0, go to X or stay (prob.\ 0.5 each).
\[ v(X)=2+0.5v(Y),\qquad v(Y)=0.25v(X)+0.25v(Y)\;\Rightarrow\;v(Y)=v(X)/3,\;v(X)=2.4,\;v(Y)=0.8. \]
Gridworld check at the centre cell: $0.9\times\tfrac14(2.25+0.36-0.36+0.74)=0.673=v(2,2)$.""",
 maths=r"""\[ v_\pi(s)=\sum_a\pi(a|s)\sum_{s',r}p(s',r|s,a)\big[r+\gamma v_\pi(s')\big]\iff v_\pi=r_\pi+\gamma P_\pi v_\pi\Rightarrow v_\pi=(I-\gamma P_\pi)^{-1}r_\pi. \]
The backup $T^\pi v=r_\pi+\gamma P_\pi v$ is a $\gamma$-contraction: $\|T^\pi u-T^\pi v\|_\infty\le\gamma\|u-v\|_\infty$. Direct solution costs $O(|S|^3)$.""",
 inp=r"""\texttt{N = 5, GAMMA = 0.9}; A $=(0,1)\to$ A$'=(4,1)$, $+10$; B $=(0,3)\to$ B$'=(2,3)$, $+5$; equiprobable random policy. Try $\gamma=0.5$ and $\gamma=0.99$ and compare the values of A and B."""),

6: dict(short="Optimal Values and Policies",
 desc=r"""The \emph{optimal} value $v_*$ is the best value achievable by any policy. It satisfies the Bellman \emph{optimality} equation, which replaces the average over actions with a maximum. We solve it for the same $5\times5$ gridworld by repeated max-backups, read off the optimal (greedy) policy, and verify that it is at least as good as the random policy in every state.""",
 diag_title="the $5\\times5$ gridworld with special states",
 diag=r"""\begin{tikzpicture}[scale=0.75]
\foreach \r in {0,...,4} \foreach \c in {0,...,4} \draw[navy] (\c,-\r) rectangle ++(1,1);
\node[font=\bfseries\small,text=cViva] at (1.5,0.5) {A}; \node[font=\bfseries\small,text=cViva] at (1.5,-3.5) {A$'$};
\node[font=\bfseries\small,text=cDesc] at (3.5,0.5) {B}; \node[font=\bfseries\small,text=cDesc] at (3.5,-1.5) {B$'$};
\draw[->,thick,cViva] (1.5,0.2) to[bend right=30] node[left,lb]{$+10$} (1.5,-3.2);
\draw[->,thick,cDesc] (3.5,0.2) to[bend left=30] node[right,lb]{$+5$} (3.5,-1.2);
\node[lb,anchor=west,text width=6.6cm] at (5.8,-1.5) {Moving off the grid: reward $-1$, state unchanged. All other moves: reward 0. $\gamma=0.9$. The optimal policy heads for A because $+10$ every 5 steps beats $+5$ every 3 steps.};
\end{tikzpicture}""",
 example=r"""Given $v_*(\text{A}')=16.0$: $v_*(\text{A})=10+0.9\times16.0=24.4$.\par
From the top-left cell, moving right into A gives $0+0.9\times24.4=21.96\approx22.0=v_*(0,0)$, so ``$\rightarrow$'' attains the maximum and is optimal there.""",
 maths=r"""\[ v_*(s)=\max_a\sum_{s',r}p(s',r|s,a)\big[r+\gamma v_*(s')\big],\qquad q_*(s,a)=\sum_{s',r}p\big[r+\gamma\max_{a'}q_*(s',a')\big],\qquad \pi_*(s)\in\arg\max_a q_*(s,a). \]
Policy ordering: $\pi\ge\pi'\iff v_\pi(s)\ge v_{\pi'}(s)\ \forall s$.""",
 inp=r"""Same gridworld as Experiment 5; convergence threshold $10^{-10}$; $\gamma\in\{0.5,0.9,0.99\}$ for the sensitivity study. Try making B worth $+8$: does the optimal policy change?"""),

7: dict(short="Policy Iteration on FrozenLake",
 desc=r"""FrozenLake is a $4\times4$ (or $8\times8$) icy lake: S start, F frozen, H hole, G goal. Because the ice is slippery, the agent moves in the intended direction only with probability $1/3$ and slides sideways otherwise. Gymnasium exposes the full model as \texttt{env.unwrapped.P}. \emph{Policy iteration} alternates (i) policy evaluation --- compute $v_\pi$ --- and (ii) policy improvement --- act greedily with respect to $v_\pi$ --- until the policy stops changing.""",
 diag_title="the policy-iteration cycle",
 diag=r"""\begin{tikzpicture}
\node[bx,minimum width=3cm] (e) at (0,0) {Policy evaluation\\$v_{k+1}=T^\pi v_k$ until $\Delta<\theta$};
\node[gx,minimum width=3cm] (i) at (6,0) {Policy improvement\\$\pi'(s)=\arg\max_a q_\pi(s,a)$};
\draw[->,very thick,navy] (e) to[bend left=20] node[above,lb]{$v_\pi$} (i);
\draw[->,very thick,cDiag] (i) to[bend left=20] node[below,lb]{$\pi'$ (if changed)} (e);
\node[draw=cEx,fill=cEx!10,rounded corners,font=\footnotesize,align=center] at (10.2,0) {stable policy\\$\Rightarrow\pi=\pi_*$};
\draw[->,thick,cEx] (i.east) -- (8.95,0);
\node[font=\ttfamily\scriptsize,align=left] at (3,-1.6) {SFFF\ \ FHFH\ \ FFFH\ \ HFFG\quad(4$\times$4 map)};
\end{tikzpicture}""",
 example=r"""For the deterministic $4\times4$ gridworld (reward $-1$, $\gamma=1$, random policy), two-array evaluation of state 1:
$v_1(1)=-1$;\quad $v_2(1)=\tfrac14[(-1+0)+3(-1-1)]=-1.75$;\quad $v_3(1)=\tfrac14[(-1)+(-1-1.75)+(-1-2)+(-1-2)]=-2.4375$.
The greedy policy w.r.t.\ $v_3$ is already optimal --- long before the values converge to $v_\pi(1)=-14$.""",
 maths=r"""Policy improvement theorem: if $q_\pi(s,\pi'(s))\ge v_\pi(s)$ for all $s$ then $v_{\pi'}(s)\ge v_\pi(s)$ for all $s$. With finitely many deterministic policies ($|A|^{|S|}$), policy iteration terminates. With $\gamma=1$ the value of the start state equals the probability of reaching the goal.""",
 inp=r"""\texttt{FrozenLake-v1}, \texttt{map\_name = "4x4"} and \texttt{"8x8"}, \texttt{is\_slippery = True}, $\gamma=0.99$, $\theta=10^{-10}$, 5000 simulated episodes. Try \texttt{is\_slippery = False}: how does the policy change?"""),

8: dict(short="Value Iteration and Asynchronous DP",
 desc=r"""\emph{Value iteration} merges one sweep of evaluation with improvement in a single max-backup. We apply it to the \emph{gambler's problem}: a gambler with capital $s$ bets $a$ on a coin that lands heads with probability 0.4 and wants to reach 100. We then compare synchronous sweeps, in-place (Gauss--Seidel) sweeps and random-order \emph{asynchronous} updates on a 400-state MDP, and measure how solution time grows with the number of states.""",
 diag_title="one state of the gambler's problem",
 diag=r"""\begin{tikzpicture}
\draw[thick,navy] (0,0) -- (12,0);
\foreach \x/\l in {0/0,3/{$s-a$},6/{$s$},9/{$s+a$},12/100}{\draw[thick,navy] (\x,-0.12) -- (\x,0.12); \node[font=\scriptsize,below] at (\x,-0.15) {\l};}
\node[st,fill=goldlight] at (6,0) {};
\draw[->,very thick,cEx] (6,0.25) to[bend left=35] node[above,lb]{heads $p_h=0.4$: win $a$} (9,0.25);
\draw[->,very thick,cViva] (6,0.25) to[bend right=35] node[above,lb]{tails $0.6$: lose $a$} (3,0.25);
\node[lb] at (0,0.55) {lose\\(0)}; \node[lb] at (12,0.55) {goal\\reward $+1$};
\node[lb] at (6,-0.85) {stake $a\in\{1,\dots,\min(s,100-s)\}$,\quad $v(s)=$ probability of reaching 100};
\end{tikzpicture}""",
 example=r"""$v_*(50)$: stake everything once, win with probability $0.4$.\quad $v_*(25)$: two wins needed, $0.4^2=0.16$.\quad $v_*(75)=0.4+0.6\,v_*(50)=0.64$.\par
Three-state chain (\texttt{go}: move right, $-1$; \texttt{stay}: $-2$; $\gamma=1$): sweep 1 gives $V=(-1,-1)$; sweep 2 gives $V(s_1)=\max(-1-1,\,-2-1)=-2$, $V(s_2)=-1$. Converged: $v_*=(-2,-1,0)$.""",
 maths=r"""\[ v_{k+1}(s)=\max_a\sum_{s',r}p(s',r|s,a)\big[r+\gamma v_k(s')\big]. \]
Stopping rule: if $\|v_{k+1}-v_k\|_\infty<\varepsilon(1-\gamma)/(2\gamma)$, the greedy policy is $\varepsilon$-optimal. Asynchronous DP converges if every state keeps being updated. DP is polynomial in $|S|$ and $|A|$.""",
 inp=r"""Gambler: \texttt{GOAL = 100, PH = 0.4}, $\theta=10^{-12}$. Random MDP: \texttt{nS = 400, nA = 4, GAMMA = 0.95}, 5 successors per pair. Scaling: $|S|\in\{100,\dots,3200\}$. Try \texttt{PH = 0.55}: what does the optimal policy look like now?"""),

9: dict(short="Monte Carlo Prediction and Control",
 desc=r"""Monte Carlo methods learn from complete \emph{episodes} of experience, with no model of the environment. In Blackjack the state is (player sum, dealer's showing card, usable ace). \emph{First-visit MC prediction} averages the returns that follow the first visit to each state. \emph{Monte Carlo ES} (exploring starts) estimates action values and improves the policy greedily after every episode; starting each episode from a random state--action pair guarantees exploration.""",
 diag_title="one Blackjack episode and its returns",
 diag=r"""\begin{tikzpicture}
\foreach \x/\s/\a [count=\i] in {0/{(13, 2, no)}/hit,3.6/{(17, 2, no)}/hit,7.2/{(20, 2, no)}/stick}{
  \node[bx,minimum width=2.4cm] (n\i) at (\x,0) {$S$ = \s};
  \node[lb] at (\x+1.8,0.35) {\a};}
\node[gx] (t) at (10.6,0) {terminal\\$R=+1$};
\draw[->,thick] (n1) -- node[below,lb]{$R=0$} (n2); \draw[->,thick] (n2) -- node[below,lb]{$R=0$} (n3); \draw[->,thick] (n3) -- (t);
\draw[<-,thick,cDiag,dashed] (0,-0.6) -- node[below,lb]{returns computed backwards: $G=+1$ for every state of this episode ($\gamma=1$)} (10.6,-0.6);
\end{tikzpicture}""",
 example=r"""$\gamma=1$. Episode 1: $A\xrightarrow{+3}A\xrightarrow{+2}B\xrightarrow{-4}A\xrightarrow{+4}B\xrightarrow{-3}$T; Episode 2: $B\xrightarrow{-2}A\xrightarrow{+3}B\xrightarrow{-3}$T.
Returns: episode 1 $G=(2,-1,-3,1,-3)$ for $(A,A,B,A,B)$; episode 2 $G=(-2,0,-3)$ for $(B,A,B)$.\par
First-visit: $V(A)=\tfrac{2+0}{2}=1$, $V(B)=\tfrac{-3-2}{2}=-2.5$.\quad Every-visit: $V(A)=\tfrac{2-1+1+0}{4}=0.5$, $V(B)=\tfrac{-3-3-2-3}{4}=-2.75$.""",
 maths=r"""$v_\pi(s)=\mathbb E_\pi[G_t\mid S_t=s]\approx\frac1{N(s)}\sum G$;\ standard error $\propto1/\sqrt{N(s)}$.\quad MC control (GPI): $Q(s,a)\leftarrow$ average of returns; $\pi(s)\leftarrow\arg\max_aQ(s,a)$. Policy improvement holds because $q_{\pi_k}(s,\pi_{k+1}(s))=\max_aq_{\pi_k}(s,a)\ge v_{\pi_k}(s)$.""",
 inp=r"""Infinite-deck Blackjack; prediction policy ``stick on 20 or 21''; 10\,000 and 500\,000 episodes; MC ES with $10^6$ episodes; evaluation over 200\,000 games. Try the policy ``stick on 18 or more'' and compare its average return."""),

10: dict(short="Off-policy Monte Carlo",
 desc=r"""\emph{Off-policy} learning evaluates or improves a \emph{target} policy $\pi$ using episodes generated by a different \emph{behaviour} policy $b$. Returns are re-weighted by the \emph{importance-sampling ratio}. Ordinary IS is unbiased but can have huge variance; weighted IS is biased but far more stable. We compare them on one Blackjack state, then implement on-policy $\varepsilon$-soft MC control and off-policy MC control on FrozenLake.""",
 diag_title="behaviour policy, target policy and the ratio",
 diag=r"""\begin{tikzpicture}
\node[bx] (b) at (0,0) {behaviour $b$\\(explores)};
\node[gx] (ep) at (4,0) {episode\\$S_0,A_0,R_1,\dots,S_T$};
\node[bx,draw=cMath,fill=cMath!8] (rho) at (8.4,0) {$\rho=\prod_k\dfrac{\pi(A_k|S_k)}{b(A_k|S_k)}$};
\node[bx,draw=cEx,fill=cEx!8] (pi) at (12.4,0) {estimate for\\target $\pi$};
\draw[->,thick] (b) -- node[above,lb]{generates} (ep); \draw[->,thick] (ep) -- (rho); \draw[->,thick] (rho) -- node[above,lb]{weight $G$} (pi);
\node[lb] at (8.4,-1.0) {coverage: $\pi(a|s)>0\Rightarrow b(a|s)>0$;\ \ the dynamics $p$ cancel in $\rho$};
\end{tikzpicture}""",
 example=r"""$b$ uniform over 2 actions, $\pi$ deterministic. Episode 1: 3 steps, all agree with $\pi$, $G=1$ $\Rightarrow\rho=2^3=8$. Episode 2: deviates at step 2, $G=-1\Rightarrow\rho=0$.
Ordinary IS: $(8\cdot1+0)/2=4$ (outside $[-1,1]$: high variance). Weighted IS: $(8\cdot1+0)/(8+0)=1$ (bounded).""",
 maths=r"""\[ V_{\text{ord}}(s)=\frac{\sum_{t\in\mathcal T(s)}\rho_{t:T-1}G_t}{|\mathcal T(s)|},\qquad V_{\text{wtd}}(s)=\frac{\sum\rho_{t:T-1}G_t}{\sum\rho_{t:T-1}}. \]
Incremental weighted IS: $C\leftarrow C+W$,\ $Q\leftarrow Q+\frac{W}{C}(G-Q)$,\ $W\leftarrow W/b(A_t|S_t)$; stop when $A_t\neq\pi(S_t)$.""",
 inp=r"""Blackjack state (player sum 13 with usable ace, dealer 2), true value $-0.27726$; 100 runs $\times$ 10\,000 episodes. FrozenLake 4$\times$4 slippery and deterministic, $\gamma=0.99$, $\varepsilon=0.3$, 40\,000 episodes. Try $\varepsilon=0.1$ for the behaviour policy and compare learning speed."""),
11: dict(short="Bridge: TD Learning",
 desc=r"""Monte Carlo waits until an episode ends; dynamic programming needs a model. \emph{Temporal-difference (TD) learning} needs neither: after each single step it updates its estimate using the next estimate (\emph{bootstrapping}). TD(0) predicts $v_\pi$; \emph{SARSA} and \emph{Q-learning} use the same idea for control. On \emph{cliff walking} the two control methods behave differently: SARSA learns a safe route, Q-learning learns the shortest route along the cliff edge.""",
 diag_title="the TD(0) backup: one step, then bootstrap",
 diag=r"""\begin{tikzpicture}
\node[bx] (s) at (0,0) {$S_t$\\$V(S_t)$};
\node[bx] (s1) at (5,0) {$S_{t+1}$\\$V(S_{t+1})$};
\node[bx,draw=cMath,fill=cMath!8] (tg) at (10.6,0) {TD target\\$R_{t+1}+\gamma V(S_{t+1})$};
\draw[->,thick] (s) -- node[above,lb]{$A_t$, reward $R_{t+1}$} (s1);
\draw[->,thick] (s1) -- node[above,lb]{bootstrap} (tg);
\draw[->,thick,cDiag,dashed] (tg.south) |- ++(0,-0.8) -| node[pos=0.25,below,lb]{$V(S_t)\leftarrow V(S_t)+\alpha\,\delta_t$,\quad $\delta_t=R_{t+1}+\gamma V(S_{t+1})-V(S_t)$} (s.south);
\end{tikzpicture}""",
 example=r"""\textbf{TD(0)}, $\alpha=0.1$, $\gamma=1$: at E the agent exits right with $R=1$ (terminal value 0) and $V(\mathrm E)=0.5$: $\delta=1+0-0.5=0.5$, so $V(\mathrm E)\leftarrow0.5+0.1\times0.5=0.55$.\par
\textbf{Control}, $\alpha=0.5$, $\gamma=1$: $Q(S,A)=-5$, $R=-1$, $\max_aQ(S',a)=-3$, next action actually taken has $Q(S',A')=-6$.
Q-learning: $-5+0.5(-1-3+5)=-4.5$.\quad SARSA: $-5+0.5(-1-6+5)=-6$.""",
 maths=r"""TD(0): $V(S_t)\leftarrow V(S_t)+\alpha\big[R_{t+1}+\gamma V(S_{t+1})-V(S_t)\big]$.\quad
SARSA: $Q(S_t,A_t)\leftarrow Q(S_t,A_t)+\alpha\big[R_{t+1}+\gamma Q(S_{t+1},A_{t+1})-Q(S_t,A_t)\big]$.\quad
Q-learning: $Q(S_t,A_t)\leftarrow Q(S_t,A_t)+\alpha\big[R_{t+1}+\gamma\max_aQ(S_{t+1},a)-Q(S_t,A_t)\big]$.""",
 inp=r"""Random walk: 1000 episodes, $\alpha=0.1$, $V_0=0.5$. Cliff walking: 500 episodes, $\alpha=0.5$, $\varepsilon=0.1$, seed 0. Try $\varepsilon=0.01$: the gap between SARSA and Q-learning almost disappears --- explain why."""),
}
