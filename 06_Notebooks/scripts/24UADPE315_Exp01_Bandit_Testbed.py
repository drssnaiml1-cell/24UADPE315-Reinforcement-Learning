# %% [markdown]
# # Experiment 1 — The 10-Armed Testbed: Greedy, ε-Greedy and Optimistic Initial Values
# **Course:** 24UADPE315 Reinforcement Learning · **Unit I** · **CO:** COPE315.1 · **BTL:** L3 (Apply)
#
# **Aim.** Implement sample-average action-value methods on the 10-armed bandit testbed and compare
# greedy, ε-greedy (ε = 0.01, 0.1) and optimistic-initial-value agents.
#
# **Theory in one line.** The value of an arm is $q_*(a)=\mathbb{E}[R_t\mid A_t=a]$; we estimate it
# incrementally as $Q_{n+1}=Q_n+\frac{1}{n}(R_n-Q_n)$ and trade off exploitation (greedy) against
# exploration (random arm with probability ε).

# %%
import os
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("figures", exist_ok=True)
plt.rcParams.update({"figure.dpi": 110, "axes.grid": True, "grid.alpha": .3})
NAVY, GOLD, TEAL, RED = "#0B1F4B", "#C9A227", "#2A9D8F", "#B23A48"

K, STEPS, RUNS = 10, 1000, 2000          # arms, time-steps, independent bandit problems


def run_bandit(eps, q0=0.0, alpha=None, seed=315):
    """Vectorised over RUNS problems. alpha=None -> sample average, else constant step-size."""
    rng = np.random.default_rng(seed)
    q_star = rng.normal(0, 1, (RUNS, K))
    best = q_star.argmax(1)
    Q = np.full((RUNS, K), q0, dtype=float)
    N = np.zeros((RUNS, K))
    idx = np.arange(RUNS)
    avg_r, pct_opt = np.zeros(STEPS), np.zeros(STEPS)
    for t in range(STEPS):
        greedy = (Q + 1e-9 * rng.random(Q.shape)).argmax(1)        # random tie-break
        explore = rng.random(RUNS) < eps
        a = np.where(explore, rng.integers(0, K, RUNS), greedy)
        r = rng.normal(q_star[idx, a], 1.0)
        N[idx, a] += 1
        step = (1.0 / N[idx, a]) if alpha is None else alpha
        Q[idx, a] += step * (r - Q[idx, a])                        # incremental update
        avg_r[t], pct_opt[t] = r.mean(), (a == best).mean()
    return avg_r, pct_opt

# %% [markdown]
# ### Step 1 — Look at one bandit problem
# Each arm's reward is drawn from $\mathcal{N}(q_*(a),1)$, and $q_*(a)\sim\mathcal{N}(0,1)$.

# %%
rng = np.random.default_rng(1)
q = rng.normal(0, 1, K)
samples = [rng.normal(q[a], 1, 400) for a in range(K)]
fig, ax = plt.subplots(figsize=(8, 3.6))
parts = ax.violinplot(samples, showmeans=True)
for b in parts["bodies"]:
    b.set_facecolor(GOLD); b.set_edgecolor(NAVY); b.set_alpha(.6)
ax.set_xticks(range(1, K + 1)); ax.set_xlabel("Action (arm)"); ax.set_ylabel("Reward distribution")
ax.set_title("One instance of the 10-armed testbed")
plt.tight_layout(); plt.savefig("figures/exp01_testbed.png", dpi=160); plt.show()
print("True values q*(a):", np.round(q, 2), "\nOptimal arm:", q.argmax() + 1)

# %% [markdown]
# ### Step 2 — Greedy vs ε-greedy (sample averages, 2000 runs × 1000 steps)

# %%
results = {f"ε = {e}": run_bandit(e) for e in (0.0, 0.01, 0.1)}
fig, axs = plt.subplots(2, 1, figsize=(8, 6.5), sharex=True)
for (lbl, (r, o)), c in zip(results.items(), [RED, TEAL, NAVY]):
    axs[0].plot(r, color=c, lw=1, label=lbl); axs[1].plot(100 * o, color=c, lw=1, label=lbl)
axs[0].set_ylabel("Average reward"); axs[1].set_ylabel("% optimal action"); axs[1].set_xlabel("Steps")
axs[0].legend(); axs[0].set_title("Greedy vs ε-greedy on the 10-armed testbed")
plt.tight_layout(); plt.savefig("figures/exp01_eps_greedy.png", dpi=160); plt.show()
for lbl, (r, o) in results.items():
    print(f"{lbl:9s}  mean reward (last 100) = {r[-100:].mean():.3f}   % optimal (last 100) = {100*o[-100:].mean():.1f}%")

# %% [markdown]
# ### Step 3 — Optimistic initial values ($Q_1=5$, greedy, α = 0.1) vs realistic ε-greedy

# %%
opt = run_bandit(0.0, q0=5.0, alpha=0.1)
real = run_bandit(0.1, q0=0.0, alpha=0.1)
fig, ax = plt.subplots(figsize=(8, 3.6))
ax.plot(100 * opt[1], color=GOLD, lw=1, label="Optimistic, greedy  (Q1 = 5, ε = 0)")
ax.plot(100 * real[1], color=NAVY, lw=1, label="Realistic, ε-greedy (Q1 = 0, ε = 0.1)")
ax.set_xlabel("Steps"); ax.set_ylabel("% optimal action"); ax.legend()
ax.set_title("Optimistic initial values drive early exploration")
plt.tight_layout(); plt.savefig("figures/exp01_optimistic.png", dpi=160); plt.show()
print(f"Optimistic greedy  % optimal (last 100): {100*opt[1][-100:].mean():.1f}%")
print(f"Realistic ε-greedy % optimal (last 100): {100*real[1][-100:].mean():.1f}%")

# %% [markdown]
# ### Conclusion
# * Pure greedy locks on to a sub-optimal arm in many runs (≈ 1/3 optimal), because it never revisits arms whose first sample was unlucky.
# * ε = 0.1 explores more and finds the optimal arm sooner; ε = 0.01 improves more slowly but would eventually do better in the long run.
# * Optimistic initial values are a simple, effective exploration trick for **stationary** problems — the agent is "disappointed" by every arm and tries them all.
