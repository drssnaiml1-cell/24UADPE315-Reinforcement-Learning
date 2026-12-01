# %% [markdown]
# # Experiment 9 — Monte Carlo Prediction and Monte Carlo Control with Exploring Starts (Blackjack)
# **Course:** 24UADPE315 Reinforcement Learning · **Unit V** · **CO:** COPE315.5 · **BTL:** L3 (Apply)
#
# **Aim.** (a) Estimate $v_\pi$ for the policy "stick only on 20 or 21" with first-visit Monte Carlo;
# (b) find the optimal Blackjack policy with Monte Carlo ES (Sutton & Barto, Examples 5.1 and 5.3).
# No model $p(s',r\mid s,a)$ is used — only sampled episodes.
#
# State = (player sum 12–21, dealer's showing card 1–10, usable ace?). Actions: 0 = stick, 1 = hit.
# Reward +1 win, 0 draw, −1 loss; γ = 1. Cards are drawn with replacement (infinite deck), as in the textbook and
# in Gymnasium's `Blackjack-v1(sab=True)`.

# %%
import os
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("figures", exist_ok=True)
plt.rcParams.update({"figure.dpi": 110})
NAVY, GOLD = "#0B1F4B", "#C9A227"
rng = np.random.default_rng(315)
CARDS = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10])


def draw():
    return int(CARDS[rng.integers(13)])


def hand_value(total, aces):
    """Return (best sum, usable_ace)."""
    if aces and total + 10 <= 21:
        return total + 10, True
    return total, False


class Blackjack:
    def reset(self, state=None):
        """state = (player_sum, dealer_card, usable_ace) for exploring starts; else deal normally."""
        if state is None:
            cards = [draw(), draw()]
            self.p_total, self.p_aces = sum(cards), cards.count(1)
            self.d_show = draw()
            while hand_value(self.p_total, self.p_aces)[0] < 12:       # trivially hit below 12
                c = draw(); self.p_total += c; self.p_aces += (c == 1)
        else:
            ps, dc, ua = state
            self.p_total, self.p_aces = (ps - 10, 1) if ua else (ps, 0)
            self.d_show = dc
        return self.obs()

    def obs(self):
        s, ua = hand_value(self.p_total, self.p_aces)
        return s, self.d_show, ua

    def step(self, a):
        if a == 1:                                                      # hit
            c = draw(); self.p_total += c; self.p_aces += (c == 1)
            if hand_value(self.p_total, self.p_aces)[0] > 21:
                return self.obs(), -1, True
            return self.obs(), 0, False
        d_total, d_aces = self.d_show, int(self.d_show == 1)            # stick -> dealer plays
        c = draw(); d_total += c; d_aces += (c == 1)
        while hand_value(d_total, d_aces)[0] < 17:
            c = draw(); d_total += c; d_aces += (c == 1)
        p, d = hand_value(self.p_total, self.p_aces)[0], hand_value(d_total, d_aces)[0]
        return self.obs(), (1 if d > 21 or p > d else (0 if p == d else -1)), True


env = Blackjack()


def episode(policy, start=None, first_action=None):
    s = env.reset(start); traj = []; done = False; a = first_action
    while not done:
        if a is None:
            a = policy(s)
        s2, r, done = env.step(a)
        traj.append((s, a, r)); s = s2; a = None
    return traj

# %% [markdown]
# ### (a) First-visit MC prediction for "stick on 20 or 21"

# %%
def idx(s):
    return s[0] - 12, s[1] - 1, int(s[2])


def mc_prediction(n_episodes):
    V = np.zeros((10, 10, 2)); N = np.zeros((10, 10, 2))
    policy = lambda s: 0 if s[0] >= 20 else 1
    for _ in range(n_episodes):
        G = 0.0; traj = episode(policy)
        for t in reversed(range(len(traj))):
            s, a, r = traj[t]; G = r + G                                # γ = 1
            if s not in {x[0] for x in traj[:t]}:                        # first visit
                i = idx(s); N[i] += 1; V[i] += (G - V[i]) / N[i]
    return V


V10k, V500k = mc_prediction(10_000), mc_prediction(500_000)
fig, axs = plt.subplots(2, 2, figsize=(9, 8.6), layout="constrained")
for col, (V, lab) in enumerate([(V10k, "10,000 episodes"), (V500k, "500,000 episodes")]):
    for row, ua in enumerate([1, 0]):
        im = axs[row, col].imshow(V[:, :, ua], origin="lower", cmap="cividis", vmin=-1, vmax=1,
                                  extent=[.5, 10.5, 11.5, 21.5], aspect="auto")
        axs[row, col].set_title(f"{lab} — {'usable' if ua else 'no usable'} ace", fontsize=10)
        axs[row, col].set_xlabel("Dealer showing"); axs[row, col].set_ylabel("Player sum")
fig.colorbar(im, ax=axs, shrink=.6, label="$v_\\pi$")
fig.suptitle("First-visit MC prediction: policy sticks only on 20 or 21")
plt.savefig("figures/exp09_mc_prediction.png", dpi=160, bbox_inches="tight"); plt.show()
print(f"v(20, dealer 10, no ace) ≈ {V500k[8, 9, 0]:.3f}    v(13, dealer 2, no ace) ≈ {V500k[1, 1, 0]:.3f}")

# %% [markdown]
# ### (b) Monte Carlo control with Exploring Starts
# Every episode starts from a random (state, action) pair, which guarantees that all pairs are visited.
# Policy evaluation and greedy improvement are interleaved episode-by-episode (GPI).

# %%
def mc_es(n_episodes):
    Q = np.zeros((10, 10, 2, 2)); N = np.zeros((10, 10, 2, 2))
    pi = np.ones((10, 10, 2), int); pi[8:, :, :] = 0                   # start: stick on 20/21
    policy = lambda s: int(pi[idx(s)])
    for _ in range(n_episodes):
        start = (int(rng.integers(12, 22)), int(rng.integers(1, 11)), bool(rng.integers(2)))
        traj = episode(policy, start, int(rng.integers(2)))
        G = 0.0
        for t in reversed(range(len(traj))):
            s, a, r = traj[t]; G += r
            if all((x[0], x[1]) != (s, a) for x in traj[:t]):
                i = idx(s) + (a,); N[i] += 1; Q[i] += (G - Q[i]) / N[i]
                pi[idx(s)] = int(np.argmax(Q[idx(s)]))
    return Q, pi


Q, pi_star = mc_es(1_000_000)
V_star = Q.max(-1)
fig, axs = plt.subplots(2, 2, figsize=(9, 8.6), layout="constrained")
for row, ua in enumerate([1, 0]):
    axs[row, 0].imshow(pi_star[:, :, ua], origin="lower", cmap="cividis_r", extent=[.5, 10.5, 11.5, 21.5], aspect="auto")
    for p in range(10):
        for d in range(10):
            axs[row, 0].text(d + 1, p + 12, "H" if pi_star[p, d, ua] else "S", ha="center", va="center",
                             fontsize=7, color="white" if pi_star[p, d, ua] else NAVY)
    axs[row, 0].set_title(f"$\\pi_*$ — {'usable' if ua else 'no usable'} ace (H = hit, S = stick)", fontsize=10)
    im = axs[row, 1].imshow(V_star[:, :, ua], origin="lower", cmap="cividis", vmin=-1, vmax=1,
                            extent=[.5, 10.5, 11.5, 21.5], aspect="auto")
    axs[row, 1].set_title(f"$v_*$ — {'usable' if ua else 'no usable'} ace", fontsize=10)
    for ax in axs[row]:
        ax.set_xlabel("Dealer showing"); ax.set_ylabel("Player sum")
fig.suptitle("Monte Carlo ES: optimal Blackjack policy and value (1,000,000 episodes)")
plt.savefig("figures/exp09_mc_es.png", dpi=160, bbox_inches="tight"); plt.show()

# %%
def play(policy, n=200_000):
    return np.mean([episode(policy)[-1][2] for _ in range(n)])

print(f"Average return, 'stick on 20/21'  : {play(lambda s: 0 if s[0] >= 20 else 1):+.4f}")
print(f"Average return, MC-ES policy      : {play(lambda s: int(pi_star[idx(s)])):+.4f}")
print(f"Average return, dealer-style (17+): {play(lambda s: 0 if s[0] >= 17 else 1):+.4f}")

# %% [markdown]
# ### Conclusion
# * MC prediction needs no model: values are averages of complete-episode returns, and noise falls as $1/\sqrt{n}$ (compare 10k with 500k).
# * States with a usable ace are rarer, so their estimates are noisier.
# * MC ES recovers the textbook "basic strategy": stick on 17+ (no usable ace), hit low sums against a strong dealer card, and stick on 13–16 when the dealer shows 2–6.
# * Even the optimal policy has negative expected return — the house edge.
