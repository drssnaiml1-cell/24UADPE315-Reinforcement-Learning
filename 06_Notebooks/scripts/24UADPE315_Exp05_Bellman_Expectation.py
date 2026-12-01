# %% [markdown]
# # Experiment 5 — Value Functions and the Bellman Expectation Equation
# **Course:** 24UADPE315 Reinforcement Learning · **Unit III** · **CO:** COPE315.3 · **BTL:** L3 (Apply)
#
# **Aim.** Compute the state-value function $v_\pi$ of the equiprobable random policy on the 5×5 gridworld
# (Sutton & Barto, Example 3.5) in two ways — by solving the linear Bellman system exactly and by repeated
# Bellman backups — and verify that both agree.
#
# $$v_\pi(s)=\sum_a \pi(a\mid s)\sum_{s',r}p(s',r\mid s,a)\,[\,r+\gamma v_\pi(s')\,]
# \quad\Longleftrightarrow\quad v_\pi = r_\pi + \gamma P_\pi v_\pi \;\Rightarrow\; v_\pi=(I-\gamma P_\pi)^{-1}r_\pi$$

# %%
import os
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("figures", exist_ok=True)
plt.rcParams.update({"figure.dpi": 110})
NAVY, GOLD = "#0B1F4B", "#C9A227"

N, GAMMA = 5, 0.9
A_POS, A_PRIME, B_POS, B_PRIME = (0, 1), (4, 1), (0, 3), (2, 3)
MOVES = [(-1, 0), (0, 1), (1, 0), (0, -1)]           # up, right, down, left


def step(cell, a):
    if cell == A_POS:
        return A_PRIME, 10.0
    if cell == B_POS:
        return B_PRIME, 5.0
    r, c = cell[0] + MOVES[a][0], cell[1] + MOVES[a][1]
    if 0 <= r < N and 0 <= c < N:
        return (r, c), 0.0
    return cell, -1.0                                   # off-grid: stay, reward -1


idx = lambda cell: cell[0] * N + cell[1]
nS = N * N
P_pi = np.zeros((nS, nS)); r_pi = np.zeros(nS)
for s in range(nS):
    cell = divmod(s, N)
    for a in range(4):
        nxt, r = step(cell, a)
        P_pi[s, idx(nxt)] += 0.25; r_pi[s] += 0.25 * r

# %% [markdown]
# ### Method 1 — Exact linear solve

# %%
v_exact = np.linalg.solve(np.eye(nS) - GAMMA * P_pi, r_pi).reshape(N, N)
print(np.round(v_exact, 1))

# %% [markdown]
# ### Method 2 — Iterate the Bellman expectation backup $v_{k+1}=r_\pi+\gamma P_\pi v_k$
# The backup is a γ-contraction in the max-norm, so the error shrinks at least by a factor γ per sweep.

# %%
v = np.zeros(nS); errs = []
for k in range(200):
    v = r_pi + GAMMA * P_pi @ v
    errs.append(np.abs(v - v_exact.ravel()).max())
    if errs[-1] < 1e-8:
        break
print(f"Converged after {k+1} sweeps; max |v_k − v_exact| = {errs[-1]:.2e}")

# %%
fig, axs = plt.subplots(1, 2, figsize=(10, 4.2))
im = axs[0].imshow(v_exact, cmap="cividis")
for (r, c), val in np.ndenumerate(v_exact):
    axs[0].text(c, r, f"{val:.1f}", ha="center", va="center", color="white" if val < 3 else NAVY, fontsize=10)
for (cell, lab) in [(A_POS, "A"), (A_PRIME, "A'"), (B_POS, "B"), (B_PRIME, "B'")]:
    axs[0].text(cell[1] + .32, cell[0] - .3, lab, color=GOLD, fontsize=9, fontweight="bold")
axs[0].set_xticks([]); axs[0].set_yticks([]); axs[0].set_title("$v_\\pi$ — equiprobable random policy, γ = 0.9")
axs[1].semilogy(errs, color=NAVY); axs[1].semilogy([errs[0] * GAMMA ** k for k in range(len(errs))], "--", color=GOLD, label="γ^k bound")
axs[1].set_xlabel("Sweep k"); axs[1].set_ylabel("max error"); axs[1].legend(); axs[1].grid(alpha=.3)
axs[1].set_title("Bellman backup is a γ-contraction")
plt.tight_layout(); plt.savefig("figures/exp05_vpi_gridworld.png", dpi=160); plt.show()

# %% [markdown]
# ### Step 3 — Verify the Bellman equation at one state, by hand
# Centre cell (2, 2): all four neighbours are on-grid with reward 0, so $v(2,2)=0.9\times\frac14\sum v(\text{nbrs})$.

# %%
nb = [v_exact[1, 2], v_exact[2, 3], v_exact[3, 2], v_exact[2, 1]]
print(f"neighbours = {np.round(nb, 3)}")
print(f"0.9 × mean(neighbours) = {0.9*np.mean(nb):.4f}   v(2,2) = {v_exact[2,2]:.4f}")

# %% [markdown]
# ### Step 4 — Action values from state values: $q_\pi(s,a)=\sum p\,[r+\gamma v_\pi(s')]$

# %%
q = np.zeros((nS, 4))
for s in range(nS):
    for a in range(4):
        nxt, r = step(divmod(s, N), a)
        q[s, a] = r + GAMMA * v_exact.ravel()[idx(nxt)]
print("q_pi at the top-left corner (0,0):  up, right, down, left =", np.round(q[0], 2))
print("Check v = Σ π q :", np.allclose(q.mean(1), v_exact.ravel()))

# %% [markdown]
# ### Conclusion
# * The Bellman expectation equation is a **linear** system: for small MDPs we solve it directly.
# * Iterating the backup converges geometrically (rate γ) — the basis of iterative policy evaluation (Unit IV).
# * Values near the edges are negative (risk of bumping, −1), and state A is worth less than 10 because the agent is teleported to A' near the bottom edge.
