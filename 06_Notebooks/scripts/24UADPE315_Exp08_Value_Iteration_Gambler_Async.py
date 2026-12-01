# %% [markdown]
# # Experiment 8 — Value Iteration, the Gambler's Problem and Asynchronous DP
# **Course:** 24UADPE315 Reinforcement Learning · **Unit IV** · **CO:** COPE315.4 · **BTL:** L3–L4 (Apply, Analyse)
#
# **Aim.** (a) Solve the Gambler's problem (Sutton & Barto, Example 4.3) with value iteration;
# (b) compare synchronous, in-place (Gauss–Seidel) and random-order asynchronous DP;
# (c) study the efficiency of DP versus problem size.
#
# Value iteration: $v_{k+1}(s)=\max_a\sum_{s',r}p(s',r\mid s,a)[r+\gamma v_k(s')]$

# %%
import os
import time
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("figures", exist_ok=True)
plt.rcParams.update({"figure.dpi": 110, "axes.grid": True, "grid.alpha": .3})
NAVY, GOLD, TEAL, RED = "#0B1F4B", "#C9A227", "#2A9D8F", "#B23A48"

# %% [markdown]
# ### (a) Gambler's problem: capital s ∈ {1..99}, stake a ∈ {1..min(s,100−s)}, P(heads) = 0.4, reward +1 on reaching 100

# %%
GOAL, PH = 100, 0.4


def gambler_vi(ph=PH, theta=1e-12, snapshots=(1, 2, 3, 32)):
    V = np.zeros(GOAL + 1); V[GOAL] = 1.0
    snaps, sweep = {}, 0
    while True:
        sweep += 1; delta = 0.0
        for s in range(1, GOAL):
            stakes = np.arange(1, min(s, GOAL - s) + 1)
            best = np.max(ph * V[s + stakes] + (1 - ph) * V[s - stakes])
            delta = max(delta, abs(best - V[s])); V[s] = best
        if sweep in snapshots:
            snaps[sweep] = V.copy()
        if delta < theta:
            snaps["final"] = V.copy(); return V, snaps, sweep


V, snaps, n_sweeps = gambler_vi()
policy = np.zeros(GOAL + 1, int)
for s in range(1, GOAL):
    stakes = np.arange(1, min(s, GOAL - s) + 1)
    vals = np.round(PH * V[s + stakes] + (1 - PH) * V[s - stakes], 9)
    policy[s] = stakes[np.argmax(vals)]                 # smallest of the optimal stakes
print(f"Value iteration converged after {n_sweeps} sweeps")
print("v*(25), v*(50), v*(75) =", np.round(V[[25, 50, 75]], 4))

fig, axs = plt.subplots(2, 1, figsize=(8, 7))
for (k, v), c in zip(snaps.items(), [GOLD, TEAL, RED, "#6C5B7B", NAVY]):
    axs[0].plot(range(1, GOAL), v[1:GOAL], color=c, lw=1.2, label=f"sweep {k}")
axs[0].set_xlabel("Capital"); axs[0].set_ylabel("Value estimate"); axs[0].legend(fontsize=8)
axs[0].set_title("Gambler's problem (p_h = 0.4): value-iteration sweeps")
axs[1].step(range(1, GOAL), policy[1:GOAL], color=NAVY, where="mid")
axs[1].set_xlabel("Capital"); axs[1].set_ylabel("Final policy (stake)")
plt.tight_layout(); plt.savefig("figures/exp08_gambler.png", dpi=160); plt.show()

# %% [markdown]
# ### (b) Synchronous vs in-place vs random-order asynchronous value iteration (random 400-state MDP)

# %%
rng = np.random.default_rng(315)
nS, nA, GAMMA = 400, 4, 0.95
Pm = rng.dirichlet(np.ones(5), size=(nS, nA))                 # 5 successors per (s,a)
succ = rng.integers(0, nS, (nS, nA, 5))
Rm = rng.normal(0, 1, (nS, nA))


def backup(V, s):
    return np.max(Rm[s] + GAMMA * (Pm[s] * V[succ[s]]).sum(-1))


def synchronous(theta=1e-6):
    V, n = np.zeros(nS), 0; hist = []
    while True:
        Vn = np.array([backup(V, s) for s in range(nS)]); n += nS
        d = np.abs(Vn - V).max(); V = Vn; hist.append((n, d))
        if d < theta: return V, hist


def in_place(theta=1e-6):
    V, n = np.zeros(nS), 0; hist = []
    while True:
        d = 0.0
        for s in range(nS):
            v = backup(V, s); d = max(d, abs(v - V[s])); V[s] = v; n += 1
        hist.append((n, d))
        if d < theta: return V, hist


def asynchronous_random(theta=1e-6):
    """Asynchronous DP: back up one randomly chosen state at a time (any order, any frequency)."""
    V, n = np.zeros(nS), 0; hist = []
    while True:
        for s in rng.integers(0, nS, nS):
            V[s] = backup(V, s); n += 1
        d = max(abs(backup(V, s) - V[s]) for s in range(nS))     # convergence check (not counted)
        hist.append((n, d))
        if d < theta: return V, hist


res = {"Synchronous (Jacobi)": synchronous(), "In-place (Gauss–Seidel)": in_place(), "Asynchronous (random order)": asynchronous_random()}
V_ref = res["Synchronous (Jacobi)"][0]
fig, ax = plt.subplots(figsize=(8, 3.8))
for (name, (Vx, h)), c in zip(res.items(), [RED, NAVY, GOLD]):
    h = np.array(h); ax.semilogy(h[:, 0], h[:, 1], color=c, label=f"{name}: {int(h[-1,0]):,} backups")
    print(f"{name:26s} backups = {int(h[-1,0]):7,d}   max|V − V_sync| = {np.abs(Vx - V_ref).max():.1e}")
ax.set_xlabel("State backups"); ax.set_ylabel("Max Bellman error"); ax.legend(fontsize=8)
ax.set_title("Synchronous vs in-place vs asynchronous value iteration")
plt.tight_layout(); plt.savefig("figures/exp08_async.png", dpi=160); plt.show()

# %% [markdown]
# ### (c) Efficiency of DP: time to solve vs number of states (in-place VI, vectorised)

# %%
sizes, times = [100, 200, 400, 800, 1600, 3200], []
for n in sizes:
    P_ = rng.dirichlet(np.ones(5), size=(n, nA)); S_ = rng.integers(0, n, (n, nA, 5)); R_ = rng.normal(0, 1, (n, nA))
    V_ = np.zeros(n); t0 = time.perf_counter()
    while True:
        Vn = (R_ + GAMMA * (P_ * V_[S_]).sum(-1)).max(1)
        if np.abs(Vn - V_).max() < 1e-6: break
        V_ = Vn
    times.append(time.perf_counter() - t0)
fig, ax = plt.subplots(figsize=(6, 3.4))
ax.loglog(sizes, times, "o-", color=NAVY); ax.set_xlabel("|S|"); ax.set_ylabel("seconds")
ax.set_title("DP cost grows polynomially in |S| and |A|")
plt.tight_layout(); plt.savefig("figures/exp08_scaling.png", dpi=160); plt.show()
for n, t in zip(sizes, times): print(f"|S| = {n:5d}:  {t*1000:7.1f} ms")

# %% [markdown]
# ### Conclusion
# * Value iteration folds one evaluation sweep and one improvement into a single max-backup.
# * The Gambler's optimal policy is spiky — bold bets at 25, 50, 75 — because with p_h < 0.5 fewer flips is better.
# * In-place updates use the newest values immediately and need far fewer backups than synchronous sweeps. Random-order asynchronous updates also converge to the same $v_*$ as long as every state keeps being selected — the freedom that makes real-time and prioritised DP possible (generalised policy iteration).
# * DP is polynomial in |S|·|A| — far better than enumerating |A|^|S| policies — but it needs the full model and suffers from the curse of dimensionality.
