# %% [markdown]
# # Experiment 11 (Bridge, beyond the syllabus) — TD Learning: TD(0), SARSA and Q-learning
# **Course:** 24UADPE315 Reinforcement Learning · **Optional Unit VI preview** · **Builds on:** COPE315.4, COPE315.5 · **BTL:** L3–L4
#
# **Aim.** (a) Compare TD(0) with constant-α Monte Carlo for prediction on the 5-state random walk;
# (b) compare on-policy SARSA with off-policy Q-learning on Cliff Walking.
#
# * TD(0): $V(S_t)\leftarrow V(S_t)+\alpha\,[R_{t+1}+\gamma V(S_{t+1})-V(S_t)]$ — learns from each step, bootstrapping like DP.
# * SARSA: $Q(S,A)\leftarrow Q(S,A)+\alpha[R+\gamma Q(S',A')-Q(S,A)]$ (on-policy).
# * Q-learning: $Q(S,A)\leftarrow Q(S,A)+\alpha[R+\gamma\max_{a}Q(S',a)-Q(S,A)]$ (off-policy).

# %%
import os
import sys
import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.abspath(".."))          # repo root, so `rlcourse` imports from 06_Notebooks
from rlcourse import td

os.makedirs("figures", exist_ok=True)
plt.rcParams.update({"figure.dpi": 110, "axes.grid": True, "grid.alpha": .3, "font.family": "serif"})
NAVY, GOLD, TEAL, RED = "#0B1F4B", "#C9A227", "#2A9D8F", "#B23A48"

# %% [markdown]
# ### (a) Prediction on the random walk: TD(0) vs constant-α Monte Carlo
# True values of states A..E are 1/6, 2/6, ..., 5/6. We report the RMS error averaged over 100 runs.

# %%
def mc_prediction(env, episodes, alpha, seed):
    rng = np.random.default_rng(seed); V = np.full(7, 0.5); V[0] = V[6] = 0
    errs = []
    for _ in range(episodes):
        traj = env.episode(rng); G = traj[-1][1]          # undiscounted: return = final reward
        for s, _, _ in traj:
            V[s] += alpha * (G - V[s])
        errs.append(np.sqrt(np.mean((V[1:6] - env.true_values) ** 2)))
    return np.array(errs)


def td_curve(env, episodes, alpha, seed):
    rng = np.random.default_rng(seed); V = np.full(7, 0.5); V[0] = V[6] = 0
    errs = []
    for _ in range(episodes):
        for s, r, s2 in env.episode(rng):
            V[s] += alpha * (r + V[s2] - V[s])
        errs.append(np.sqrt(np.mean((V[1:6] - env.true_values) ** 2)))
    return np.array(errs)


env = td.RandomWalk(); EP, RUNS = 100, 100
fig, ax = plt.subplots(figsize=(8, 3.8))
for a, c in [(0.05, NAVY), (0.1, TEAL)]:
    ax.plot(np.mean([td_curve(env, EP, a, s) for s in range(RUNS)], 0), color=c, label=f"TD(0), α = {a}")
for a, c in [(0.01, GOLD), (0.03, RED)]:
    ax.plot(np.mean([mc_prediction(env, EP, a, s) for s in range(RUNS)], 0), color=c, ls="--", label=f"MC, α = {a}")
ax.set_xlabel("Episodes"); ax.set_ylabel("RMS error (100 runs)"); ax.legend(fontsize=8)
ax.set_title("Random walk: TD(0) learns faster than constant-α MC")
plt.tight_layout(); plt.savefig("figures/exp11_random_walk.png", dpi=160); plt.show()
v = td.td0_prediction(env, 1000, 0.02, seed=1)
print("TD(0) estimates after 1000 episodes:", np.round(v, 3), "\nTrue values              :", np.round(env.true_values, 3))

# %% [markdown]
# ### (b) Control on Cliff Walking: SARSA (on-policy) vs Q-learning (off-policy), ε = 0.1, α = 0.5

# %%
cliff = td.CliffWalking(); EPIS, SEEDS = 500, 20
curves = {}
for m in ("sarsa", "q"):
    curves[m] = np.mean([td.control(cliff, m, EPIS, seed=s)[1] for s in range(SEEDS)], 0)
smooth = lambda x, k=10: np.convolve(x, np.ones(k) / k, mode="valid")
fig, ax = plt.subplots(figsize=(8, 3.8))
ax.plot(smooth(curves["sarsa"]), color=NAVY, label="SARSA")
ax.plot(smooth(curves["q"]), color=RED, label="Q-learning")
ax.set_ylim(-100, 0); ax.set_xlabel("Episodes"); ax.set_ylabel("Sum of rewards per episode (20 seeds)")
ax.legend(); ax.set_title("Cliff Walking: online performance while exploring")
plt.tight_layout(); plt.savefig("figures/exp11_cliff_rewards.png", dpi=160); plt.show()
print(f"Mean reward per episode (last 100): SARSA = {curves['sarsa'][-100:].mean():.1f}   Q-learning = {curves['q'][-100:].mean():.1f}")

# %%
ARROWS = np.array(["↑", "→", "↓", "←"])
fig, axs = plt.subplots(2, 1, figsize=(8, 4.6))
for ax, m in zip(axs, ("sarsa", "q")):
    Q, _ = td.control(cliff, m, EPIS, seed=0)
    grid = np.zeros((4, 12)); ax.imshow(grid, cmap="Greys", vmin=0, vmax=1)
    for s in range(48):
        r, c = divmod(s, 12)
        if r == 3 and 1 <= c <= 10:
            ax.add_patch(plt.Rectangle((c - .5, r - .5), 1, 1, color=RED, alpha=.5))
        elif (r, c) == (3, 11):
            ax.text(c, r, "G", ha="center", va="center", color=GOLD, fontweight="bold")
        else:
            ax.text(c, r, ARROWS[Q[s].argmax()], ha="center", va="center", color=NAVY)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(f"{'SARSA' if m == 'sarsa' else 'Q-learning'} greedy policy — greedy return {td.greedy_return(cliff, Q):.0f}", fontsize=10)
plt.tight_layout(); plt.savefig("figures/exp11_cliff_policies.png", dpi=160); plt.show()

# %% [markdown]
# ### Conclusion
# * TD(0) updates after every step by bootstrapping, so on the random walk it reaches low error much sooner than constant-α Monte Carlo.
# * Q-learning learns the optimal path along the cliff edge (greedy return −13) but, because it keeps exploring with ε = 0.1, it falls off the cliff more often while learning.
# * SARSA evaluates the policy it actually follows, so it learns the longer, safer path and earns more reward *during* learning — the classic on-policy vs off-policy trade-off.
# * These methods are the starting point of the next course topics: function approximation, DQN and policy gradients.
