# %% [markdown]
# # Experiment 2 — UCB, Gradient Bandits and Tracking a Non-stationary Problem
# **Course:** 24UADPE315 Reinforcement Learning · **Unit I** · **CO:** COPE315.1 · **BTL:** L3–L4 (Apply, Analyse)
#
# **Aim.** (a) Compare Upper-Confidence-Bound action selection with ε-greedy; (b) implement the gradient
# bandit algorithm with and without a reward baseline; (c) show why a constant step-size α tracks a
# non-stationary bandit better than sample averages.
#
# * UCB: $A_t=\arg\max_a\left[Q_t(a)+c\sqrt{\ln t / N_t(a)}\right]$
# * Gradient bandit: $\pi_t(a)=\mathrm{softmax}(H_t)$, $H_{t+1}(a)=H_t(a)+\alpha(R_t-\bar R_t)(\mathbb{1}_{a=A_t}-\pi_t(a))$
# * Non-stationary tracking: $Q_{n+1}=Q_n+\alpha(R_n-Q_n)$ is an exponential recency-weighted average.

# %%
import os
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("figures", exist_ok=True)
plt.rcParams.update({"figure.dpi": 110, "axes.grid": True, "grid.alpha": .3})
NAVY, GOLD, TEAL, RED = "#0B1F4B", "#C9A227", "#2A9D8F", "#B23A48"
K = 10


def eps_greedy(eps, runs=2000, steps=1000, seed=7):
    rng = np.random.default_rng(seed)
    qs = rng.normal(0, 1, (runs, K)); Q = np.zeros((runs, K)); N = np.zeros((runs, K)); i = np.arange(runs)
    out = np.zeros(steps)
    for t in range(steps):
        a = np.where(rng.random(runs) < eps, rng.integers(0, K, runs), (Q + 1e-9 * rng.random(Q.shape)).argmax(1))
        r = rng.normal(qs[i, a], 1); N[i, a] += 1; Q[i, a] += (r - Q[i, a]) / N[i, a]; out[t] = r.mean()
    return out


def ucb(c, runs=2000, steps=1000, seed=7):
    rng = np.random.default_rng(seed)
    qs = rng.normal(0, 1, (runs, K)); Q = np.zeros((runs, K)); N = np.zeros((runs, K)); i = np.arange(runs)
    out = np.zeros(steps)
    for t in range(steps):
        with np.errstate(divide="ignore", invalid="ignore"):
            bonus = c * np.sqrt(np.log(t + 1) / N)
        score = np.where(N == 0, np.inf, Q + bonus) + 1e-9 * rng.random(Q.shape)
        a = score.argmax(1)
        r = rng.normal(qs[i, a], 1); N[i, a] += 1; Q[i, a] += (r - Q[i, a]) / N[i, a]; out[t] = r.mean()
    return out

# %% [markdown]
# ### (a) UCB (c = 2) vs ε-greedy (ε = 0.1)

# %%
r_ucb, r_eps = ucb(2.0), eps_greedy(0.1)
fig, ax = plt.subplots(figsize=(8, 3.6))
ax.plot(r_eps, color=NAVY, lw=1, label="ε-greedy, ε = 0.1")
ax.plot(r_ucb, color=GOLD, lw=1, label="UCB, c = 2")
ax.set_xlabel("Steps"); ax.set_ylabel("Average reward"); ax.legend(); ax.set_title("UCB vs ε-greedy")
plt.tight_layout(); plt.savefig("figures/exp02_ucb.png", dpi=160); plt.show()
print(f"Mean reward over steps 100–1000:  UCB = {r_ucb[100:].mean():.3f}   ε-greedy = {r_eps[100:].mean():.3f}")

# %% [markdown]
# ### (b) Gradient bandit, α ∈ {0.1, 0.4}, with / without baseline (true values centred at +4)

# %%
def gradient_bandit(alpha, baseline, runs=2000, steps=1000, seed=11):
    rng = np.random.default_rng(seed)
    qs = rng.normal(4, 1, (runs, K)); best = qs.argmax(1); i = np.arange(runs)
    H = np.zeros((runs, K)); Rbar = np.zeros(runs); opt = np.zeros(steps)
    for t in range(steps):
        z = np.exp(H - H.max(1, keepdims=True)); pi = z / z.sum(1, keepdims=True)
        a = np.minimum((pi.cumsum(1) < rng.random(runs)[:, None]).sum(1), K - 1)
        r = rng.normal(qs[i, a], 1)
        if baseline:
            Rbar += (r - Rbar) / (t + 1)
        adv = (r - Rbar)[:, None]
        one_hot = np.zeros_like(H); one_hot[i, a] = 1
        H += alpha * adv * (one_hot - pi)
        opt[t] = (a == best).mean()
    return opt

fig, ax = plt.subplots(figsize=(8, 3.8))
for (al, bl), c, ls in [((0.1, True), NAVY, "-"), ((0.4, True), TEAL, "-"),
                        ((0.1, False), GOLD, "--"), ((0.4, False), RED, "--")]:
    o = gradient_bandit(al, bl)
    ax.plot(100 * o, color=c, ls=ls, lw=1, label=f"α = {al}, {'with' if bl else 'without'} baseline")
    print(f"α = {al}, baseline = {bl!s:5s}: % optimal (last 100) = {100*o[-100:].mean():.1f}%")
ax.set_xlabel("Steps"); ax.set_ylabel("% optimal action"); ax.legend(fontsize=8)
ax.set_title("Gradient bandit: the baseline matters")
plt.tight_layout(); plt.savefig("figures/exp02_gradient.png", dpi=160); plt.show()

# %% [markdown]
# ### (c) Non-stationary bandit: all $q_*(a)$ start equal and take independent random walks (σ = 0.01)

# %%
def nonstationary(alpha, runs=500, steps=10000, eps=0.1, seed=3):
    rng = np.random.default_rng(seed)
    qs = np.zeros((runs, K)); Q = np.zeros((runs, K)); N = np.zeros((runs, K)); i = np.arange(runs)
    opt = np.zeros(steps)
    for t in range(steps):
        a = np.where(rng.random(runs) < eps, rng.integers(0, K, runs), (Q + 1e-9 * rng.random(Q.shape)).argmax(1))
        opt[t] = (a == qs.argmax(1)).mean()
        r = rng.normal(qs[i, a], 1); N[i, a] += 1
        Q[i, a] += ((1 / N[i, a]) if alpha is None else alpha) * (r - Q[i, a])
        qs += rng.normal(0, 0.01, qs.shape)
    return opt

o_avg, o_const = nonstationary(None), nonstationary(0.1)
fig, ax = plt.subplots(figsize=(8, 3.6))
ax.plot(100 * o_avg, color=RED, lw=.8, label="Sample average (1/n)")
ax.plot(100 * o_const, color=NAVY, lw=.8, label="Constant step-size α = 0.1")
ax.set_xlabel("Steps"); ax.set_ylabel("% optimal action"); ax.legend()
ax.set_title("Tracking a non-stationary problem")
plt.tight_layout(); plt.savefig("figures/exp02_nonstationary.png", dpi=160); plt.show()
print(f"% optimal (last 1000 steps): sample-average = {100*o_avg[-1000:].mean():.1f}%   constant α = {100*o_const[-1000:].mean():.1f}%")

# %% [markdown]
# ### Conclusion
# * UCB explores *systematically* (uncertain arms get a bonus) and beats ε-greedy after the first few steps.
# * The reward baseline $\bar R_t$ is essential when rewards are offset (here +4): without it learning is much slower.
# * With drifting values the sample average gives the oldest rewards as much weight as the newest, so it cannot track; a constant α weights recent rewards exponentially more and keeps finding the current best arm.
