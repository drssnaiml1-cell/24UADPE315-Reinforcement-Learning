# %% [markdown]
# # Experiment 4 — The Recycling Robot MDP: Markov Property and Incremental Estimation of Action Values
# **Course:** 24UADPE315 Reinforcement Learning · **Unit II** · **CO:** COPE315.2 · **BTL:** L3 (Apply)
#
# **Aim.** Encode the recycling-robot MDP (Sutton & Barto, Example 3.3) as a dynamics table
# $p(s',r\mid s,a)$, simulate it, and estimate the action values $q_\pi(s,a)$ **incrementally** from sampled
# returns. Compare the estimates with exact values obtained by solving the Bellman equations.

# %%
import os
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("figures", exist_ok=True)
plt.rcParams.update({"figure.dpi": 110, "axes.grid": True, "grid.alpha": .3})
NAVY, GOLD, TEAL, RED = "#0B1F4B", "#C9A227", "#2A9D8F", "#B23A48"

alpha_, beta_ = 0.8, 0.6            # P(stay high | search, high), P(stay low | search, low)
r_search, r_wait = 2.0, 1.0         # expected cans collected
GAMMA = 0.9
S = ["high", "low"]
A = ["search", "wait", "recharge"]
ACTIONS_IN = {0: [0, 1], 1: [0, 1, 2]}          # A(high) = {search, wait}; A(low) = {search, wait, recharge}

# dynamics: list of (prob, next_state, reward)
DYN = {
    (0, 0): [(alpha_, 0, r_search), (1 - alpha_, 1, r_search)],
    (0, 1): [(1.0, 0, r_wait)],
    (1, 0): [(beta_, 1, r_search), (1 - beta_, 0, -3.0)],     # battery depleted -> rescued, reward -3
    (1, 1): [(1.0, 1, r_wait)],
    (1, 2): [(1.0, 0, 0.0)],
}
print(f"{'s':5s} {'a':9s} {'s_next':7s} {'r':>5s} {'p':>5s}")
for (s, a), outs in DYN.items():
    for p, s2, r in outs:
        print(f"{S[s]:5s} {A[a]:9s} {S[s2]:7s} {r:5.1f} {p:5.2f}")
    assert abs(sum(o[0] for o in outs) - 1) < 1e-12
print("\nEvery (s,a) row is a valid probability distribution ✓")

# %% [markdown]
# ### Policy under study
# π: in **high** search with prob 0.7, wait 0.3; in **low** search 0.2, wait 0.3, recharge 0.5.

# %%
PI = {0: np.array([0.7, 0.3]), 1: np.array([0.2, 0.3, 0.5])}

# Exact q_pi via the linear Bellman system: q(s,a) = Σ p [r + γ Σ_a' π(a'|s') q(s',a')]
pairs = [(s, a) for s in (0, 1) for a in ACTIONS_IN[s]]
ix = {sa: i for i, sa in enumerate(pairs)}
M = np.eye(len(pairs)); b = np.zeros(len(pairs))
for (s, a), i in ix.items():
    for p, s2, r in DYN[(s, a)]:
        b[i] += p * r
        for k, a2 in enumerate(ACTIONS_IN[s2]):
            M[i, ix[(s2, a2)]] -= GAMMA * p * PI[s2][k]
q_exact = dict(zip(pairs, np.linalg.solve(M, b)))
for (s, a), v in q_exact.items():
    print(f"q_pi({S[s]:4s}, {A[a]:8s}) = {v:7.3f}")

# %% [markdown]
# ### Step 2 — Simulation and the Markov property
# The next state depends only on the current (s, a): empirically, P(S'=high | S=low, A=search) does not change
# with the state two steps back.

# %%
rng = np.random.default_rng(315)


def sample(s, a):
    u, acc = rng.random(), 0.0
    for p, s2, r in DYN[(s, a)]:
        acc += p
        if u < acc:
            return s2, r
    return s2, r


def act(s):
    u, acc = rng.random(), 0.0
    for k, p in enumerate(PI[s]):
        acc += p
        if u < acc:
            return ACTIONS_IN[s][k]
    return ACTIONS_IN[s][-1]


hist = []
s = 0
for _ in range(200_000):
    a = act(s)
    s2, r = sample(s, a)
    hist.append((s, a, s2)); s = s2
cond = {0: [0, 0], 1: [0, 0]}
for (sp, ap, _), (s, a, s2) in zip(hist[:-1], hist[1:]):
    if s == 1 and a == 0:
        cond[sp][0] += (s2 == 0); cond[sp][1] += 1
for sp in (0, 1):
    print(f"P(S'=high | S=low, A=search, previous state={S[sp]:4s}) ≈ {cond[sp][0]/cond[sp][1]:.3f}   (true {1-beta_:.1f})")

# %% [markdown]
# ### Step 3 — Estimate $q_\pi(s,a)$ incrementally: $Q \leftarrow Q + \frac{1}{n}(G - Q)$
# For each start pair (s, a) we sample truncated returns (horizon 80, $\gamma^{80}\approx 2\times10^{-4}$)
# and update a running mean without storing the samples.

# %%
H = 80


def sampled_return(s, a):
    G, disc = 0.0, 1.0
    for _ in range(H):
        s2, r = sample(s, a)
        G += disc * r; disc *= GAMMA
        s = s2; a = act(s)
    return G

N_EP = 3000
Q = {sa: 0.0 for sa in pairs}; Nc = {sa: 0 for sa in pairs}
trace = {sa: [] for sa in pairs}
for ep in range(N_EP):
    for sa in pairs:
        G = sampled_return(*sa)
        Nc[sa] += 1
        Q[sa] += (G - Q[sa]) / Nc[sa]          # incremental sample average
        trace[sa].append(Q[sa])

fig, ax = plt.subplots(figsize=(8, 4))
for sa, c in zip(pairs, [NAVY, GOLD, TEAL, RED, "#6C5B7B"]):
    ax.plot(trace[sa], color=c, lw=1, label=f"Q({S[sa[0]]}, {A[sa[1]]})")
    ax.axhline(q_exact[sa], color=c, ls=":", lw=1)
ax.set_xlabel("Number of sampled returns"); ax.set_ylabel("Estimate"); ax.set_xscale("log")
ax.legend(fontsize=8, ncol=2); ax.set_title("Incremental estimates converge to exact $q_\\pi$ (dotted)")
plt.tight_layout(); plt.savefig("figures/exp04_action_values.png", dpi=160); plt.show()

print(f"{'pair':22s} {'estimate':>9s} {'exact':>8s} {'abs err':>8s}")
for sa in pairs:
    print(f"({S[sa[0]]}, {A[sa[1]]}){'':10s}"[:22], f"{Q[sa]:9.3f} {q_exact[sa]:8.3f} {abs(Q[sa]-q_exact[sa]):8.3f}")

# %% [markdown]
# ### Step 4 — Sequential decision making with evaluative feedback
# Acting greedily with respect to the estimated $Q$ gives a better policy (a first glimpse of policy improvement, Unit IV).

# %%
for s in (0, 1):
    best = max(ACTIONS_IN[s], key=lambda a: Q[(s, a)])
    print(f"In state '{S[s]}', greedy action w.r.t. Q = {A[best]}")

# %% [markdown]
# ### Conclusion
# * A finite MDP is completely described by the table $p(s',r\mid s,a)$; the simulation confirms the Markov property.
# * Incremental averaging needs O(1) memory per pair and converges to the exact action values.
# * Greedy improvement on $q_\pi$ already suggests a better policy than π.
