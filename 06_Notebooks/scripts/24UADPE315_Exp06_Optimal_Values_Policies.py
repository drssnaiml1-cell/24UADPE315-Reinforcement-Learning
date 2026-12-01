# %% [markdown]
# # Experiment 6 — Optimal Value Functions and Extracting Optimal Policies
# **Course:** 24UADPE315 Reinforcement Learning · **Unit III** · **CO:** COPE315.3 · **BTL:** L3–L4 (Apply, Analyse)
#
# **Aim.** Solve the Bellman **optimality** equation for the 5×5 gridworld, obtain $v_*$ and $q_*$, and extract
# an optimal policy by acting greedily. Show that the greedy policy beats the random policy in every state.
#
# $$v_*(s)=\max_a\sum_{s',r}p(s',r\mid s,a)\,[\,r+\gamma v_*(s')\,],\qquad \pi_*(s)\in\arg\max_a q_*(s,a)$$

# %%
import os
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("figures", exist_ok=True)
plt.rcParams.update({"figure.dpi": 110})
NAVY, GOLD, TEAL = "#0B1F4B", "#C9A227", "#2A9D8F"

N, GAMMA = 5, 0.9
A_POS, A_PRIME, B_POS, B_PRIME = (0, 1), (4, 1), (0, 3), (2, 3)
MOVES = [(-1, 0), (0, 1), (1, 0), (0, -1)]
ARROWS = ["↑", "→", "↓", "←"]


def step(cell, a):
    if cell == A_POS:
        return A_PRIME, 10.0
    if cell == B_POS:
        return B_PRIME, 5.0
    r, c = cell[0] + MOVES[a][0], cell[1] + MOVES[a][1]
    return ((r, c), 0.0) if (0 <= r < N and 0 <= c < N) else (cell, -1.0)


nS = N * N
NXT = np.zeros((nS, 4), int); RW = np.zeros((nS, 4))
for s in range(nS):
    for a in range(4):
        (r, c), rew = step(divmod(s, N), a)
        NXT[s, a], RW[s, a] = r * N + c, rew

# %% [markdown]
# ### Step 1 — Solve the (non-linear) optimality equation by repeated max-backups

# %%
v = np.zeros(nS)
for k in range(1000):
    q = RW + GAMMA * v[NXT]
    v_new = q.max(1)
    if np.abs(v_new - v).max() < 1e-10:
        break
    v = v_new
v_star, q_star = v_new.reshape(N, N), RW + GAMMA * v_new[NXT]
print(f"Converged in {k+1} sweeps\n", np.round(v_star, 1))

# %% [markdown]
# ### Step 2 — Greedy policy: all actions within 1e-6 of the max are optimal

# %%
opt_mask = q_star >= q_star.max(1, keepdims=True) - 1e-6
policy_str = np.array(["".join(ARROWS[a] for a in range(4) if opt_mask[s, a]) for s in range(nS)]).reshape(N, N)
print(policy_str)

fig, axs = plt.subplots(1, 2, figsize=(10, 4.2))
axs[0].imshow(v_star, cmap="cividis")
for (r, c), val in np.ndenumerate(v_star):
    axs[0].text(c, r, f"{val:.1f}", ha="center", va="center", color="white" if val < 20 else NAVY)
axs[0].set_title("$v_*$ (γ = 0.9)")
axs[1].imshow(np.zeros((N, N)), cmap="Greys", vmin=0, vmax=1)
for s in range(nS):
    r, c = divmod(s, N)
    for a in range(4):
        if opt_mask[s, a]:
            dr, dc = MOVES[a]
            axs[1].arrow(c, r, .3 * dc, .3 * dr, head_width=.12, color=NAVY, length_includes_head=True)
for (cell, lab) in [(A_POS, "A"), (A_PRIME, "A'"), (B_POS, "B"), (B_PRIME, "B'")]:
    for ax in axs:
        ax.text(cell[1] + .3, cell[0] - .3, lab, color=GOLD, fontsize=9, fontweight="bold")
axs[1].set_title("$\\pi_*$ — greedy w.r.t. $v_*$")
for ax in axs:
    ax.set_xticks(np.arange(-.5, N), minor=True); ax.set_yticks(np.arange(-.5, N), minor=True)
    ax.grid(which="minor", color="#ccc"); ax.set_xticks([]); ax.set_yticks([])
plt.tight_layout(); plt.savefig("figures/exp06_vstar_policy.png", dpi=160); plt.show()

# %% [markdown]
# ### Step 3 — Check: evaluate the greedy policy exactly and compare with the random policy

# %%
def evaluate(pi_probs):
    P = np.zeros((nS, nS)); r = np.zeros(nS)
    for s in range(nS):
        for a in range(4):
            P[s, NXT[s, a]] += pi_probs[s, a]; r[s] += pi_probs[s, a] * RW[s, a]
    return np.linalg.solve(np.eye(nS) - GAMMA * P, r)

pi_greedy = opt_mask / opt_mask.sum(1, keepdims=True)
v_greedy = evaluate(pi_greedy)
v_random = evaluate(np.full((nS, 4), .25))
print("v_greedy equals v_* :", np.allclose(v_greedy, v_star.ravel()))
print("Greedy ≥ random in every state:", bool((v_greedy >= v_random - 1e-9).all()))
print(f"Average improvement per state: {np.mean(v_greedy - v_random):.2f}")

# %% [markdown]
# ### Step 4 — Effect of the discount factor on behaviour

# %%
for g in (0.5, 0.9, 0.99):
    v = np.zeros(nS)
    for _ in range(5000):
        v_new = (RW + g * v[NXT]).max(1)
        if np.abs(v_new - v).max() < 1e-10: break
        v = v_new
    q = RW + g * v_new[NXT]
    a = q[idx := 4 * N + 4].argmax()                   # bottom-right corner
    print(f"γ = {g:4}: v*(A) = {v_new[1]:7.2f}, v*(B) = {v_new[3]:7.2f}, first move from (4,4) = {ARROWS[a]}")

# %% [markdown]
# ### Conclusion
# * $v_*$ is unique; the greedy policy w.r.t. $v_*$ (or directly w.r.t. $q_*$, no model needed) is optimal.
# * The optimal policy heads for A (+10 then teleport), and the greedy policy dominates the random one in **every** state — the meaning of "π ≥ π′".
