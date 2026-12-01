# %% [markdown]
# # Experiment 3 — The Agent–Environment Interface: Modelling a Gridworld MDP and Computing Returns
# **Course:** 24UADPE315 Reinforcement Learning · **Unit II** · **CO:** COPE315.2 · **BTL:** L2–L3 (Understand, Apply)
#
# **Aim.** Build a gridworld as a finite MDP $(\mathcal S,\mathcal A,p,r,\gamma)$, run the agent–environment
# loop, and compute discounted returns $G_t=R_{t+1}+\gamma G_{t+1}$ for episodic tasks. Study the effect of γ.

# %%
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

os.makedirs("figures", exist_ok=True)
plt.rcParams.update({"figure.dpi": 110})
NAVY, GOLD, TEAL, RED = "#0B1F4B", "#C9A227", "#2A9D8F", "#B23A48"


class GridWorld:
    """4x4 episodic gridworld (Sutton & Barto Example 4.1).
    States 0..15, terminals {0, 15}. Actions: 0=up, 1=right, 2=down, 3=left. Reward -1 per step."""
    ACTIONS = {0: (-1, 0), 1: (0, 1), 2: (1, 0), 3: (0, -1)}
    NAMES = ["↑", "→", "↓", "←"]

    def __init__(self, n=4):
        self.n, self.nS, self.nA = n, n * n, 4
        self.terminals = {0, n * n - 1}

    def step_model(self, s, a):
        """Deterministic dynamics p(s', r | s, a) — returns (s', r)."""
        if s in self.terminals:
            return s, 0.0
        r, c = divmod(s, self.n)
        dr, dc = self.ACTIONS[a]
        nr, nc = r + dr, c + dc
        if not (0 <= nr < self.n and 0 <= nc < self.n):
            nr, nc = r, c                                   # bump into wall -> stay
        return nr * self.n + nc, -1.0

    # --- gym-style interface -------------------------------------------------
    def reset(self, rng, start=None):
        self.s = start if start is not None else rng.choice([s for s in range(self.nS) if s not in self.terminals])
        return self.s

    def step(self, a):
        s2, r = self.step_model(self.s, a)
        self.s = s2
        return s2, r, s2 in self.terminals


env = GridWorld()
print("Number of states:", env.nS, "| actions:", env.nA, "| terminal states:", env.terminals)

# %% [markdown]
# ### Step 1 — The transition model as a table  $p(s'\mid s,a)$
# We build the full tensor `P[s, a, s']` and the expected reward `R[s, a]`, and check that every row is a
# probability distribution (the defining property of an MDP).

# %%
P = np.zeros((env.nS, env.nA, env.nS)); R = np.zeros((env.nS, env.nA))
for s in range(env.nS):
    for a in range(env.nA):
        s2, r = env.step_model(s, a)
        P[s, a, s2] = 1.0; R[s, a] = r
print("All rows sum to 1:", np.allclose(P.sum(-1), 1))
print("p(·|s=5, a=→) is non-zero only at s' =", np.nonzero(P[5, 1])[0])

# %% [markdown]
# ### Step 2 — Run the agent–environment loop with the equiprobable random policy

# %%
rng = np.random.default_rng(315)


def rollout(env, policy, rng, start=None, max_steps=500):
    s = env.reset(rng, start); traj = [s]; rewards = []
    for _ in range(max_steps):
        a = policy(s, rng)
        s, r, done = env.step(a)
        traj.append(s); rewards.append(r)
        if done:
            break
    return traj, rewards


random_policy = lambda s, rng: rng.integers(4)
traj, rewards = rollout(env, random_policy, rng, start=9)
print("Trajectory of states:", traj)
print("Episode length T =", len(rewards))

# %%
def draw_traj(traj, n=4, fname="figures/exp03_trajectory.png"):
    fig, ax = plt.subplots(figsize=(4, 4))
    for s in range(n * n):
        r, c = divmod(s, n)
        ax.add_patch(Rectangle((c, n - 1 - r), 1, 1, fc=GOLD if s in env.terminals else "white", ec=NAVY))
        ax.text(c + .08, n - 1 - r + .8, str(s), fontsize=7, color="grey")
    xy = np.array([[divmod(s, n)[1] + .5, n - 1 - divmod(s, n)[0] + .5] for s in traj])
    jitter = np.random.default_rng(0).normal(0, .06, xy.shape); jitter[0] = jitter[-1] = 0
    ax.plot(*(xy + jitter).T, "-o", color=NAVY, ms=3, lw=1, alpha=.8)
    ax.plot(*xy[0], "s", color=TEAL, ms=10, label="start"); ax.plot(*xy[-1], "*", color=RED, ms=14, label="terminal")
    ax.set_xlim(0, n); ax.set_ylim(0, n); ax.set_aspect("equal"); ax.axis("off"); ax.legend(loc="upper center", bbox_to_anchor=(.5, -0.01), ncol=2, fontsize=8)
    ax.set_title(f"Random-policy episode (T = {len(traj)-1})")
    plt.tight_layout(); plt.savefig(fname, dpi=160); plt.show()

draw_traj(traj)

# %% [markdown]
# ### Step 3 — Returns computed backwards: $G_t = R_{t+1} + \gamma G_{t+1}$, $G_T=0$

# %%
def returns(rewards, gamma):
    G, out = 0.0, []
    for r in reversed(rewards):
        G = r + gamma * G
        out.append(G)
    return out[::-1]

for g in (1.0, 0.9, 0.5):
    G = returns(rewards, g)
    print(f"γ = {g:3}:  G_0 = {G[0]:8.3f}   G_1 = {G[1]:8.3f}   G_(T-1) = {G[-1]:5.2f}")

# %% [markdown]
# ### Step 4 — Distribution of $G_0$ from state 9 under the random policy, for several γ
# The discount factor shrinks long-horizon rewards; with γ < 1 even an infinitely long episode has a finite return,
# which is what lets us **unify episodic and continuing tasks** (an episode = a continuing task that enters an
# absorbing state with reward 0 forever).

# %%
G0 = {g: [] for g in (1.0, 0.9, 0.7)}
lengths = []
for _ in range(3000):
    _, rw = rollout(env, random_policy, rng, start=9)
    lengths.append(len(rw))
    for g in G0:
        G0[g].append(returns(rw, g)[0])

fig, ax = plt.subplots(figsize=(7.5, 3.6))
for (g, v), c in zip(G0.items(), [RED, NAVY, GOLD]):
    ax.hist(v, bins=60, alpha=.6, color=c, label=f"γ = {g}: mean {np.mean(v):.2f}")
ax.set_xlabel("Return $G_0$ from state 9"); ax.set_ylabel("Episodes"); ax.legend()
ax.set_title("Monte-Carlo distribution of returns under the random policy")
plt.tight_layout(); plt.savefig("figures/exp03_returns.png", dpi=160); plt.show()
print(f"Mean episode length from state 9: {np.mean(lengths):.1f} steps")
print(f"Estimated v_random(9) with γ = 1: {np.mean(G0[1.0]):.2f}   (exact value from Exp. 5: −20)")

# %% [markdown]
# ### Step 5 — Continuing task: the bound $|G_t|\le R_{\max}/(1-\gamma)$

# %%
for g in (0.5, 0.9, 0.99):
    print(f"γ = {g}:  return of a constant reward −1 forever = {-1/(1-g):8.1f}")

# %% [markdown]
# ### Conclusion
# * The environment is fully specified by $p(s',r\mid s,a)$; the agent only chooses actions and receives $(S_{t+1},R_{t+1})$.
# * Returns are best computed **backwards** in one pass.
# * γ controls how far-sighted the agent is; with γ = 1 the return equals minus the episode length here, and its sample mean estimates the state value.
