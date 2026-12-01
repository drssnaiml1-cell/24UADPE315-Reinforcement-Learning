# %% [markdown]
# # Experiment 7 — Iterative Policy Evaluation and Policy Iteration on FrozenLake
# **Course:** 24UADPE315 Reinforcement Learning · **Unit IV** · **CO:** COPE315.4 · **BTL:** L3 (Apply)
#
# **Aim.** Use the model of Gymnasium's `FrozenLake-v1` (slippery 4×4 and 8×8) to implement iterative policy
# evaluation, policy improvement and policy iteration; verify the learned policy by simulation.
#
# Policy iteration: $\pi_0 \xrightarrow{E} v_{\pi_0} \xrightarrow{I} \pi_1 \xrightarrow{E} v_{\pi_1}\cdots \xrightarrow{I}\pi_*$

# %%
import os
import numpy as np
import matplotlib.pyplot as plt
import gymnasium as gym

os.makedirs("figures", exist_ok=True)
plt.rcParams.update({"figure.dpi": 110})
NAVY, GOLD, TEAL, RED = "#0B1F4B", "#C9A227", "#2A9D8F", "#B23A48"
ARROWS = ["←", "↓", "→", "↑"]                    # FrozenLake action order: 0 L, 1 D, 2 R, 3 U


def load(map_name):
    env = gym.make("FrozenLake-v1", map_name=map_name, is_slippery=True)
    P = env.unwrapped.P                          # P[s][a] = [(prob, s', r, done), ...]
    desc = env.unwrapped.desc.astype(str)
    return env, P, desc, env.observation_space.n, env.action_space.n


env, P, desc, nS, nA = load("4x4")
print("\n".join("".join(row) for row in desc))
print("p(·|s=14, a=→):", [(round(p, 3), s2, r) for p, s2, r, _ in P[14][2]])

# %% [markdown]
# ### Step 1 — Iterative policy evaluation (in-place sweeps)

# %%
def policy_evaluation(pi, P, nS, gamma=0.99, theta=1e-10):
    V = np.zeros(nS); sweeps = 0
    while True:
        delta = 0.0
        for s in range(nS):
            v = sum(pi[s, a] * p * (r + gamma * V[s2] * (not d))
                    for a in range(nA) for p, s2, r, d in P[s][a])
            delta = max(delta, abs(v - V[s])); V[s] = v
        sweeps += 1
        if delta < theta:
            return V, sweeps


def q_from_v(V, P, nS, gamma=0.99):
    return np.array([[sum(p * (r + gamma * V[s2] * (not d)) for p, s2, r, d in P[s][a]) for a in range(nA)]
                     for s in range(nS)])


pi_rand = np.full((nS, nA), 1 / nA)
V_rand, sw = policy_evaluation(pi_rand, P, nS)
print(f"Random policy evaluated in {sw} sweeps; v(start) = {V_rand[0]:.4f}")

# %% [markdown]
# ### Step 2 — Policy iteration

# %%
def policy_iteration(P, nS, gamma=0.99):
    pi = np.full((nS, nA), 1 / nA); history = []
    while True:
        V, sw = policy_evaluation(pi, P, nS, gamma)
        Q = q_from_v(V, P, nS, gamma)
        new_pi = np.eye(nA)[np.argmax(np.round(Q, 10), 1)]       # greedy improvement (deterministic)
        history.append((V[0], sw))
        if np.array_equal(new_pi, pi):
            return pi, V, history
        pi = new_pi


pi_star, V_star, hist = policy_iteration(P, nS)
for i, (v0, sw) in enumerate(hist):
    print(f"Iteration {i}: v(start) = {v0:.4f}   (evaluation sweeps: {sw})")

# %%
def plot_policy(pi, V, desc, fname, title):
    n = desc.shape[0]
    fig, ax = plt.subplots(figsize=(4.4 if n == 4 else 6.4,) * 2)
    ax.imshow(V.reshape(n, n), cmap="cividis")
    for s in range(n * n):
        r, c = divmod(s, n); ch = desc[r, c]
        if ch in "HG":
            ax.text(c, r, "HOLE" if ch == "H" else "GOAL", ha="center", va="center",
                    color=RED if ch == "H" else GOLD, fontsize=7 if n == 8 else 9, fontweight="bold")
        else:
            ax.text(c, r - .15, ARROWS[pi[s].argmax()], ha="center", va="center", fontsize=14 if n == 4 else 10,
                    color="white" if V[s] < .5 else NAVY)
            ax.text(c, r + .28, f"{V[s]:.2f}", ha="center", fontsize=7 if n == 4 else 5.5,
                    color="white" if V[s] < .5 else NAVY)
    ax.set_xticks([]); ax.set_yticks([]); ax.set_title(title, fontsize=10)
    plt.tight_layout(); plt.savefig(fname, dpi=160); plt.show()


plot_policy(pi_star, V_star, desc, "figures/exp07_frozenlake4_policy.png", "FrozenLake 4×4 (slippery): $\\pi_*$ and $v_*$")

# %% [markdown]
# ### Step 3 — Verify by simulation in the real environment

# %%
def success_rate(env, pi, episodes=5000, seed=315):
    rng = np.random.default_rng(seed); wins = 0
    for ep in range(episodes):
        s, _ = env.reset(seed=seed + ep); done = False
        while not done:
            a = int(rng.choice(nA, p=pi[s]))                     # works for stochastic and greedy policies
            s, r, term, trunc, _ = env.step(a); done = term or trunc
        wins += r
    return wins / episodes


def success_probability(pi, P, nS):
    """Undiscounted (γ = 1) value = probability of eventually reaching the goal."""
    return policy_evaluation(pi, P, nS, gamma=1.0, theta=1e-12)[0]

# Note: v_* above uses γ = 0.99, so it *under-states* the success probability. Gymnasium also stops an
# episode after 100 steps (TimeLimit), so simulated rates sit slightly below the γ = 1 probability.

print(f"Optimal policy : simulated success = {success_rate(env, pi_star):.3f} | model P(goal) with γ=1 = {success_probability(pi_star, P, nS)[0]:.3f} | v_γ=0.99(start) = {V_star[0]:.3f}")
print(f"Random policy  : simulated success = {success_rate(env, pi_rand, 5000):.3f} | model P(goal) with γ=1 = {success_probability(pi_rand, P, nS)[0]:.3f}")

# %% [markdown]
# ### Step 4 — Scale up: FrozenLake 8×8

# %%
env8, P8, desc8, nS8, _ = load("8x8")
pi8, V8, hist8 = policy_iteration(P8, nS8)
print(f"8×8: policy iteration converged in {len(hist8)-1} improvement steps; v(start) = {V8[0]:.3f}")
print(f"8×8: simulated success = {success_rate(env8, pi8, 2000):.3f} | model P(goal) with γ=1 = {policy_evaluation(pi8, P8, nS8, 1.0, 1e-12)[0][0]:.3f}")
plot_policy(pi8, V8, desc8, "figures/exp07_frozenlake8_policy.png", "FrozenLake 8×8: optimal policy")

# %% [markdown]
# ### Conclusion
# * Policy iteration converges in a handful of improvement steps; each evaluation needs many sweeps.
# * The optimal slippery-lake policy often moves *away* from holes (e.g. "←" at the start) because the ice makes the agent slide perpendicular to its intended direction.
# * The γ = 1 model value is the probability of ever reaching the goal; simulated rates are a little lower because Gymnasium truncates episodes at 100 steps (200 on 8×8) — a reminder to check what the environment really does.
