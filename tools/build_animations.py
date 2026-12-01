"""Animated GIFs for the README, generated from the course's own reference code (rlcourse).

Each animation shows one algorithm from the lab manual evolving step by step:
  exp01  epsilon-greedy learning curves being drawn (10-armed testbed)
  exp02  UCB: estimates + exploration bonus per arm, chosen arm highlighted
  exp05  iterative policy evaluation on the 4x4 gridworld (random policy)
  exp06  value iteration on the 5x5 gridworld: V_k and greedy arrows per sweep
  exp08  value iteration on the gambler's problem: successive sweeps
  exp09  first-visit Monte Carlo prediction on the random walk
  exp11  Q-learning on cliff walking: greedy path as training proceeds
Output: docs/assets/animations/*.gif   (run: python tools/build_animations.py)
"""
from __future__ import annotations

import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.animation import FuncAnimation, PillowWriter

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from rlcourse import bandits, dp, mdp, td  # noqa: E402

OUT = ROOT / "docs/assets/animations"
OUT.mkdir(parents=True, exist_ok=True)
NAVY, GOLD, CRIM, TEAL, INK = "#0B1F4B", "#C9A227", "#B23A48", "#0E7C86", "#1A1A1A"
serif = [f for f in ("Times New Roman", "Liberation Serif", "TeX Gyre Termes", "DejaVu Serif")
         if any(f == x.name for x in font_manager.fontManager.ttflist)]
plt.rcParams.update({"font.family": "serif", "font.serif": serif + ["DejaVu Serif"], "font.size": 11,
                     "axes.edgecolor": "#8090A8", "axes.titleweight": "bold", "axes.titlecolor": NAVY})
CMAP = matplotlib.colors.LinearSegmentedColormap.from_list("ng", [NAVY, "#3C5A96", GOLD])
ARROWS = {0: (0, 0.28), 1: (0.28, 0), 2: (0, -0.28), 3: (-0.28, 0)}  # up, right, down, left (screen coords)


def save(anim: FuncAnimation, name: str, fps: int = 4) -> None:
    anim.save(OUT / name, writer=PillowWriter(fps=fps), dpi=80)
    plt.close("all")
    print("wrote", name, f"{(OUT / name).stat().st_size / 1024:.0f} KB")


# ---------------------------------------------------------------- exp01 learning curves
def exp01() -> None:
    curves = {e: bandits.run_testbed("eps", eps=e, steps=1000, runs=600, seed=1)[1] for e in (0.0, 0.01, 0.1)}
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    lines = {e: ax.plot([], [], lw=2, color=c, label=f"ε = {e}")[0] for e, c in zip(curves, (CRIM, GOLD, NAVY))}
    ax.set(xlim=(0, 1000), ylim=(0, 1), xlabel="steps", ylabel="% optimal action", title="10-armed testbed: ε-greedy")
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0)); ax.legend(loc="lower right", frameon=False)
    fig.tight_layout()
    frames = list(range(10, 1001, 25)) + [1000] * 6

    def draw(n):
        for e, ln in lines.items():
            ln.set_data(np.arange(n), curves[e][:n])
        return list(lines.values())
    save(FuncAnimation(fig, draw, frames=frames), "exp01_eps_greedy_curves.gif", fps=8)


# ---------------------------------------------------------------- exp02 UCB bars
def exp02() -> None:
    rng = np.random.default_rng(3); k, c = 10, 2.0
    q_star = rng.normal(0, 1, k); Q = np.zeros(k); N = np.zeros(k); snaps = []
    for t in range(1, 301):
        sc = bandits.ucb_scores(Q, N, t, c); a = int(np.argmax(sc + 1e-9 * rng.random(k)))
        bonus = np.where(N > 0, c * np.sqrt(np.log(t) / np.maximum(N, 1)), 3.0)
        snaps.append((t, Q.copy(), bonus.copy(), a))
        r = q_star[a] + rng.normal(); N[a] += 1; Q[a] += (r - Q[a]) / N[a]
    keep = [s for s in snaps if s[0] <= 20 or s[0] % 10 == 0] + [snaps[-1]] * 5
    fig, ax = plt.subplots(figsize=(5.6, 3.4)); x = np.arange(k)

    def draw(i):
        t, Qs, b, a = keep[i]; ax.clear()
        ax.bar(x, Qs, color=NAVY, label="estimate Q(a)")
        ax.bar(x, b, bottom=Qs, color=GOLD, alpha=.75, label="bonus c√(ln t / N(a))")
        ax.scatter(x, q_star, marker="_", s=260, color=CRIM, lw=2.5, label="true q*(a)", zorder=3)
        ax.annotate("chosen", (a, Qs[a] + b[a]), xytext=(0, 8), textcoords="offset points", ha="center", color=CRIM, weight="bold")
        ax.set(ylim=(-3, 6.2), xticks=x, xlabel="arm", title=f"UCB action selection (c = 2) · t = {t}")
        ax.legend(loc="upper left", fontsize=8, frameon=False, ncol=3, columnspacing=1); fig.tight_layout()
    save(FuncAnimation(fig, draw, frames=len(keep)), "exp02_ucb_bars.gif", fps=4)


# ---------------------------------------------------------------- grid helpers
def grid_frame(ax, V, n, title, pi=None, terminal=(), fmt="{:.1f}", vmin=None, vmax=None, labels=None):
    ax.clear(); G = V.reshape(n, n)
    ax.imshow(G, cmap=CMAP, vmin=vmin if vmin is not None else G.min(), vmax=vmax if vmax is not None else G.max() + 1e-9)
    mid = (G.max() + G.min()) / 2
    for s in range(n * n):
        r, cc = divmod(s, n)
        if s in terminal:
            ax.text(cc, r, "■", ha="center", va="center", color="white", fontsize=16); continue
        ax.text(cc, r - (0.15 if pi is not None else 0), fmt.format(V[s]), ha="center", va="center",
                color=NAVY if V[s] > mid else "white", fontsize=11, weight="bold")
        if pi is not None:
            for a in np.flatnonzero(pi[s] > 1e-9):
                dx, dy = ARROWS[a]
                ax.arrow(cc - dx * .2, r + .22 - dy * .2, dx * .6, -dy * .6, head_width=.09, color=CRIM if V[s] > mid else GOLD, length_includes_head=True)
    if labels:
        for (r, cc), t in labels.items():
            ax.text(cc - .42, r - .36, t, color=CRIM, fontsize=10, weight="bold")
    ax.set(xticks=[], yticks=[], title=title)


# ---------------------------------------------------------------- exp05 policy evaluation 4x4
def exp05() -> None:
    m = mdp.gridworld_4x4(); pi = np.full((16, 4), .25); V = np.zeros(16); vs = [(0, V.copy())]
    for k in range(1, 200):
        V = np.array([0 if s in m.terminal else pi[s] @ (m.R[s] + m.gamma * m.P[s] @ V) for s in range(16)])
        vs.append((k, V.copy()))
    keep = [vs[k] for k in (0, 1, 2, 3, 4, 5, 7, 10, 15, 20, 30, 50, 100, 199)] + [vs[-1]] * 3
    fig, ax = plt.subplots(figsize=(3.6, 3.9))
    save(FuncAnimation(fig, lambda i: grid_frame(ax, keep[i][1], 4, f"Policy evaluation, random π · k = {keep[i][0] if keep[i][0] < 199 else '∞'}",
                                                 terminal=m.terminal, vmin=-22, vmax=0), frames=len(keep)), "exp05_policy_evaluation.gif", fps=2)


# ---------------------------------------------------------------- exp06 value iteration 5x5
def exp06() -> None:
    m = mdp.gridworld_5x5(); V = np.zeros(25); frames = [(0, V.copy(), None)]
    for k in range(1, 160):
        Q = m.R + m.gamma * m.P @ V; V = Q.max(1); frames.append((k, V.copy(), dp.greedy(Q)))
    keep = [frames[k] for k in (0, 1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 50, 80, 159)] + [frames[-1]] * 3
    fig, ax = plt.subplots(figsize=(4.2, 4.4))
    lab = {(0, 1): "A", (0, 3): "B", (4, 1): "A′", (2, 3): "B′"}
    save(FuncAnimation(fig, lambda i: grid_frame(ax, keep[i][1], 5, f"Value iteration (γ = 0.9) · sweep {keep[i][0]}", pi=keep[i][2],
                                                 vmin=0, vmax=24.5, labels=lab), frames=len(keep)), "exp06_value_iteration_grid.gif", fps=2)


# ---------------------------------------------------------------- exp08 gambler
def exp08() -> None:
    m = mdp.gamblers_problem(0.4); V = np.zeros(m.n_states); hist = []
    for k in range(1, 40):
        for s in range(m.n_states):
            if s not in m.terminal:
                V[s] = (m.R[s] + m.P[s] @ V).max()
        hist.append((k, V.copy()))
    fig, ax = plt.subplots(figsize=(5.6, 3.4)); xs = np.arange(1, 100)

    def draw(i):
        ax.clear()
        for j in range(i):
            ax.plot(xs, hist[j][1][1:100], color=GOLD, alpha=.25, lw=1)
        ax.plot(xs, hist[i][1][1:100], color=NAVY, lw=2.2)
        ax.set(xlim=(0, 100), ylim=(0, 1), xlabel="capital", ylabel="value estimate",
               title=f"Gambler's problem (p_h = 0.4): value iteration sweep {hist[i][0]}"); fig.tight_layout()
    save(FuncAnimation(fig, draw, frames=list(range(len(hist))) + [len(hist) - 1] * 4), "exp08_gambler_sweeps.gif", fps=4)


# ---------------------------------------------------------------- exp09 MC random walk
def exp09() -> None:
    env, rng = td.RandomWalk(), np.random.default_rng(0)
    G_sum, n = np.zeros(7), np.zeros(7); est = [(0, np.full(5, .5))]
    for ep in range(1, 301):
        traj = env.episode(rng); G = traj[-1][1]; seen = set()
        for s, _, _ in traj:                       # gamma = 1 and only the last reward is non-zero
            if s not in seen:
                seen.add(s); G_sum[s] += G; n[s] += 1
        if ep in (1, 2, 3, 5, 10, 20, 30, 50, 75, 100, 150, 200, 300):
            est.append((ep, np.where(n[1:6] > 0, G_sum[1:6] / np.maximum(n[1:6], 1), .5)))
    fig, ax = plt.subplots(figsize=(5.2, 3.4)); xs = np.arange(5)

    def draw(i):
        ax.clear(); ep, v = est[i]
        ax.plot(xs, env.true_values, "o--", color=CRIM, label="true v_π")
        ax.plot(xs, v, "o-", color=NAVY, lw=2.2, label="first-visit MC estimate")
        ax.set(ylim=(0, 1), xticks=xs, xticklabels=list("ABCDE"), xlabel="state", ylabel="value",
               title=f"Monte Carlo prediction · {ep} episodes"); ax.legend(frameon=False, loc="upper left"); fig.tight_layout()
    save(FuncAnimation(fig, draw, frames=list(range(len(est))) + [len(est) - 1] * 3), "exp09_mc_prediction.gif", fps=2)


# ---------------------------------------------------------------- exp11 Q-learning cliff
def greedy_path(env, Q, max_steps=60):
    s, path = env.idx(env.start), [env.start]
    for _ in range(max_steps):
        s, _, done = env.step(s, int(np.argmax(Q[s])))
        path.append(divmod(s, env.cols))
        if done:
            break
    return path


def exp11() -> None:
    env = td.CliffWalking(); snaps = []
    for ep in (5, 20, 50, 100, 200, 500):
        Q, _ = td.control(env, "q", episodes=ep, alpha=0.5, eps=0.1, seed=0)
        snaps.append((ep, greedy_path(env, Q)))
    fig, ax = plt.subplots(figsize=(6.4, 2.6))

    def draw(i):
        ep, path = snaps[min(i, len(snaps) - 1)]; ax.clear()
        grid = np.zeros((4, 12)); grid[3, 1:11] = 1
        ax.imshow(grid, cmap=matplotlib.colors.ListedColormap(["#EEF1F8", CRIM]))
        ys, xs = zip(*path); ax.plot(xs, ys, "-o", color=NAVY, lw=2.5, ms=5)
        ax.text(0, 3, "S", ha="center", va="center", weight="bold", color=GOLD); ax.text(11, 3, "G", ha="center", va="center", weight="bold", color=GOLD)
        ax.text(5.5, 3, "the cliff  (−100)", ha="center", va="center", color="white", weight="bold")
        ax.set(xticks=[], yticks=[], title=f"Q-learning greedy path after {ep} episodes"); fig.tight_layout()
    save(FuncAnimation(fig, draw, frames=len(snaps) + 3), "exp11_qlearning_cliff.gif", fps=1)


if __name__ == "__main__":
    names = sys.argv[1:] or ["exp01", "exp02", "exp05", "exp06", "exp08", "exp09", "exp11"]
    for n in names:
        globals()[n]()
