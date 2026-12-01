# %% [markdown]
# # Experiment 10 — Off-policy Monte Carlo: Importance Sampling and Control without Exploring Starts
# **Course:** 24UADPE315 Reinforcement Learning · **Unit V** · **CO:** COPE315.5 · **BTL:** L3–L5 (Apply, Analyse, Evaluate)
#
# **Aim.** (a) Compare ordinary and weighted importance sampling for off-policy prediction (Sutton & Barto, Example 5.4);
# (b) implement on-policy first-visit MC control with ε-soft policies (no exploring starts);
# (c) implement off-policy MC control with weighted importance sampling using the incremental update; evaluate both
# on FrozenLake and compare with the DP optimum from Experiment 7.
#
# $$\rho_{t:T-1}=\prod_{k=t}^{T-1}\frac{\pi(A_k\mid S_k)}{b(A_k\mid S_k)},\qquad
# V_{\text{ord}}=\frac{\sum\rho G}{n},\qquad V_{\text{wtd}}=\frac{\sum\rho G}{\sum\rho}$$

# %%
import os
import numpy as np
import matplotlib.pyplot as plt
import gymnasium as gym

os.makedirs("figures", exist_ok=True)
plt.rcParams.update({"figure.dpi": 110, "axes.grid": True, "grid.alpha": .3})
NAVY, GOLD, TEAL, RED = "#0B1F4B", "#C9A227", "#2A9D8F", "#B23A48"
rng = np.random.default_rng(315)

# %% [markdown]
# ### (a) Off-policy prediction in Blackjack
# Target π: stick only on 20/21. Behaviour b: hit or stick with probability ½. Single start state:
# player sum 13 with a usable ace, dealer shows 2. True value $v_\pi \approx -0.27726$.

# %%
CARDS = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10])
draw = lambda: int(CARDS[rng.integers(13)])
best = lambda tot, aces: tot + 10 if aces and tot + 10 <= 21 else tot


def bj_episode_from_13_ace_vs_2():
    """Behaviour policy episode. Returns (G, rho) for the target policy."""
    p_tot, p_aces, dealer = 3, 1, 2           # A + 2 -> soft 13
    rho = 1.0
    while True:
        s = best(p_tot, p_aces)
        a = int(rng.integers(2))               # b(a|s) = 0.5
        target_a = 0 if s >= 20 else 1         # π deterministic
        rho *= (1.0 if a == target_a else 0.0) / 0.5
        if a == 1:
            c = draw(); p_tot += c; p_aces += (c == 1)
            if best(p_tot, p_aces) > 21:
                return -1, rho
        else:
            break
    d_tot, d_aces = dealer, 0
    c = draw(); d_tot += c; d_aces += (c == 1)
    while best(d_tot, d_aces) < 17:
        c = draw(); d_tot += c; d_aces += (c == 1)
    p, d = best(p_tot, p_aces), best(d_tot, d_aces)
    return (1 if d > 21 or p > d else 0 if p == d else -1), rho


TRUE_V, RUNS, EPS = -0.27726, 100, 10_000
se_ord, se_wtd = np.zeros(EPS), np.zeros(EPS)
for run in range(RUNS):
    G, rho = np.array([bj_episode_from_13_ace_vs_2() for _ in range(EPS)]).T
    cs_num, cs_den = np.cumsum(rho * G), np.cumsum(rho)
    v_ord = cs_num / np.arange(1, EPS + 1)
    v_wtd = np.divide(cs_num, cs_den, out=np.zeros(EPS), where=cs_den > 0)
    se_ord += (v_ord - TRUE_V) ** 2; se_wtd += (v_wtd - TRUE_V) ** 2
fig, ax = plt.subplots(figsize=(8, 3.8))
ax.semilogx(se_ord / RUNS, color=RED, label="Ordinary importance sampling")
ax.semilogx(se_wtd / RUNS, color=NAVY, label="Weighted importance sampling")
ax.set_xlabel("Episodes (log scale)"); ax.set_ylabel(f"Mean squared error ({RUNS} runs)"); ax.legend()
ax.set_ylim(0, 5); ax.set_title("Off-policy MC prediction: weighted IS has far lower variance")
plt.tight_layout(); plt.savefig("figures/exp10_importance_sampling.png", dpi=160); plt.show()
for n in (10, 100, 1000, 10000):
    print(f"after {n:5d} episodes:  MSE ordinary = {se_ord[n-1]/RUNS:.4f}   MSE weighted = {se_wtd[n-1]/RUNS:.4f}")

# %% [markdown]
# ### (b, c) Control on FrozenLake 4×4 (slippery)
# We sample episodes from the environment's dynamics table (identical to `env.step`, but faster), with γ = 0.99.

# %%
env = gym.make("FrozenLake-v1", map_name="4x4", is_slippery=True)
P = env.unwrapped.P; nS, nA, GAMMA = 16, 4, 0.99
CDF = {(s, a): (np.cumsum([t[0] for t in P[s][a]]), P[s][a]) for s in range(nS) for a in range(nA)}


def fl_step(s, a):
    cdf, outs = CDF[(s, a)]
    _, s2, r, d = outs[min(int(np.searchsorted(cdf, rng.random(), side="right")), len(outs) - 1)]
    return s2, r, d


def generate(policy_probs, max_steps=100):
    s, traj = 0, []
    for _ in range(max_steps):
        a = int(rng.choice(nA, p=policy_probs(s)))
        s2, r, d = fl_step(s, a); traj.append((s, a, r)); s = s2
        if d: break
    return traj


PM = np.zeros((nS, nA, nS)); RM = np.zeros((nS, nA))
for s in range(nS):
    for a in range(nA):
        for p, s2, r, d in P[s][a]:
            RM[s, a] += p * r
            if not d: PM[s, a, s2] += p


def success_prob(greedy_actions, iters=3000):
    """Probability of reaching the goal (γ = 1) for a deterministic policy, by iterative policy evaluation."""
    Pp, Rp = PM[np.arange(nS), greedy_actions], RM[np.arange(nS), greedy_actions]
    V = np.zeros(nS)
    for _ in range(iters):
        V = Rp + Pp @ V
    return V[0]

# %% [markdown]
# #### (b) On-policy first-visit MC control, ε-soft (ε = 0.3), no exploring starts
# Q starts at tiny random values so that ties are broken randomly (all-zero Q would make every greedy choice “←”).

# %%
def on_policy_mc(n_episodes, eps=0.3, eval_every=2000):
    Q = 1e-4 * rng.random((nS, nA)); N = np.zeros((nS, nA)); curve = []
    def probs(s):
        p = np.full(nA, eps / nA); p[np.argmax(Q[s] + 1e-9 * rng.random(nA))] += 1 - eps; return p
    for ep in range(1, n_episodes + 1):
        traj = generate(probs); G = 0.0
        first = {}
        for t, (s, a, _) in enumerate(traj):
            first.setdefault((s, a), t)
        for t in reversed(range(len(traj))):
            s, a, r = traj[t]; G = GAMMA * G + r
            if first[(s, a)] == t:
                N[s, a] += 1; Q[s, a] += (G - Q[s, a]) / N[s, a]
        if ep % eval_every == 0:
            curve.append((ep, success_prob(Q.argmax(1))))
    return Q, curve

# %% [markdown]
# #### (c) Off-policy MC control: target π = greedy(Q), behaviour b = ε-soft (ε = 0.3), weighted IS, incremental
# $C(s,a) \leftarrow C(s,a)+W,\quad Q(s,a)\leftarrow Q(s,a)+\frac{W}{C(s,a)}[G-Q(s,a)],\quad W\leftarrow W\,\frac{1}{b(A_t\mid S_t)}$; stop the backward pass when $A_t\neq\pi(S_t)$.

# %%
def off_policy_mc(n_episodes, eps=0.3, eval_every=2000):
    Q = 1e-4 * rng.random((nS, nA)); C = np.zeros((nS, nA)); curve = []
    def b_probs(s):
        p = np.full(nA, eps / nA); p[np.argmax(Q[s])] += 1 - eps; return p
    for ep in range(1, n_episodes + 1):
        traj = generate(b_probs)
        bprob = [b_probs(s)[a] for s, a, _ in traj]                      # probabilities at generation time
        G, W = 0.0, 1.0
        for t in reversed(range(len(traj))):
            s, a, r = traj[t]; G = GAMMA * G + r
            C[s, a] += W; Q[s, a] += (W / C[s, a]) * (G - Q[s, a])
            if a != np.argmax(Q[s]):
                break
            W /= bprob[t]
        if ep % eval_every == 0:
            curve.append((ep, success_prob(Q.argmax(1))))
    return Q, curve


Q_on, curve_on = on_policy_mc(40_000)
Q_off, curve_off = off_policy_mc(40_000)

# DP reference (value iteration, γ = 0.99)
V = np.zeros(nS)
for _ in range(3000):
    V = np.array([max(sum(p * (r + GAMMA * V[s2] * (not d)) for p, s2, r, d in P[s][a]) for a in range(nA)) for s in range(nS)])
pi_dp = np.array([np.argmax([sum(p * (r + GAMMA * V[s2] * (not d)) for p, s2, r, d in P[s][a]) for a in range(nA)]) for s in range(nS)])
opt = success_prob(pi_dp)

fig, ax = plt.subplots(figsize=(8, 3.8))
for curve, c, lab in [(curve_on, GOLD, "On-policy ε-soft MC (ε = 0.3)"), (curve_off, NAVY, "Off-policy MC, weighted IS")]:
    x, y = np.array(curve).T; ax.plot(x, y, "o-", ms=3, color=c, label=lab)
ax.axhline(opt, color=RED, ls="--", label=f"DP optimum ({opt:.3f})")
ax.set_xlabel("Episodes"); ax.set_ylabel("P(reach goal) of greedy policy"); ax.legend(fontsize=8); ax.set_ylim(0, 1)
ax.set_title("Model-free MC control on FrozenLake 4×4 (slippery)")
plt.tight_layout(); plt.savefig("figures/exp10_mc_control.png", dpi=160); plt.show()

# Off-policy MC control on the deterministic (non-slippery) lake, where episodes match the greedy policy more often
P_slip, CDF_slip, PM_slip, RM_slip = P, dict(CDF), PM.copy(), RM.copy()
P = gym.make("FrozenLake-v1", map_name="4x4", is_slippery=False).unwrapped.P
CDF.update({(s, a): (np.cumsum([t[0] for t in P[s][a]]), P[s][a]) for s in range(nS) for a in range(nA)})
PM[:] = 0; RM[:] = 0
for s in range(nS):
    for a in range(nA):
        for p, s2, r, d in P[s][a]:
            RM[s, a] += p * r
            if not d: PM[s, a, s2] += p
Q_det, curve_det = off_policy_mc(5000, eval_every=500)
print("Off-policy MC on the deterministic lake, P(goal) of greedy policy every 500 episodes:",
      [round(float(y), 2) for _, y in curve_det])
P, PM, RM = P_slip, PM_slip, RM_slip; CDF.update(CDF_slip)

ARROWS = np.array(["←", "↓", "→", "↑"])
desc = env.unwrapped.desc.astype(str)
for name, Qx in [("On-policy MC", Q_on), ("Off-policy MC", Q_off)]:
    g = ARROWS[Qx.argmax(1)].reshape(4, 4).copy(); g[np.isin(desc, ["H", "G"])] = desc[np.isin(desc, ["H", "G"])]
    print(f"{name:14s} P(goal) = {success_prob(Qx.argmax(1)):.3f}   policy:", " | ".join("".join(r) for r in g))
g = ARROWS[pi_dp].reshape(4, 4).copy(); g[np.isin(desc, ["H", "G"])] = desc[np.isin(desc, ["H", "G"])]
print(f"{'DP optimum':14s} P(goal) = {opt:.3f}   policy:", " | ".join("".join(r) for r in g))

# %% [markdown]
# ### Conclusion
# * Ordinary IS is unbiased but its variance can be huge (ratios up to $2^T$); weighted IS is biased but consistent and has far lower error early on — it is preferred in practice.
# * ε-soft on-policy control removes the need for exploring starts but can only find the best **ε-soft** policy; its greedy part is evaluated here.
# * Off-policy control learns the greedy target policy from exploratory behaviour, but only from the tails of episodes after the last non-greedy action — so it learns more slowly on long episodes.
# * Applications of the same ideas: off-policy evaluation of recommender and ad policies from logged data, A/B-test-free policy evaluation in healthcare and finance.
