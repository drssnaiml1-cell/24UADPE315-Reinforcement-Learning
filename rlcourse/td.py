"""Temporal-difference learning — optional bridge beyond the syllabus (Unit VI preview).

TD(0) prediction, SARSA and Q-learning on small tabular environments."""
from __future__ import annotations

import numpy as np


class RandomWalk:
    """Sutton & Barto Example 6.2: states A..E (1..5) between terminals 0 and 6; start at C (3);
    reward +1 only on reaching the right terminal. True values: 1/6, 2/6, ..., 5/6."""
    n_states = 7
    true_values = np.arange(1, 6) / 6.0

    def episode(self, rng: np.random.Generator) -> list[tuple[int, float, int]]:
        s, traj = 3, []
        while s not in (0, 6):
            s2 = s + (1 if rng.random() < 0.5 else -1)
            traj.append((s, 1.0 if s2 == 6 else 0.0, s2))
            s = s2
        return traj


class CliffWalking:
    """Sutton & Barto Example 6.6: 4x12 grid, start (3,0), goal (3,11); stepping into the cliff
    (3,1..10) gives -100 and returns to start; every other step -1. Actions 0 up, 1 right, 2 down, 3 left."""
    rows, cols, n_actions = 4, 12, 4
    start, goal = (3, 0), (3, 11)
    moves = [(-1, 0), (0, 1), (1, 0), (0, -1)]

    @property
    def n_states(self) -> int:
        return self.rows * self.cols

    def idx(self, cell) -> int:
        return cell[0] * self.cols + cell[1]

    def step(self, s: int, a: int) -> tuple[int, float, bool]:
        r, c = divmod(s, self.cols)
        nr = min(max(r + self.moves[a][0], 0), self.rows - 1)
        nc = min(max(c + self.moves[a][1], 0), self.cols - 1)
        if nr == 3 and 1 <= nc <= 10:
            return self.idx(self.start), -100.0, False
        return self.idx((nr, nc)), -1.0, (nr, nc) == self.goal


def td0_prediction(env: RandomWalk, episodes: int, alpha: float, gamma: float = 1.0,
                   v0: float = 0.5, seed: int = 0) -> np.ndarray:
    """TD(0): V(S) <- V(S) + alpha [R + gamma V(S') - V(S)]. Returns values of the non-terminal states."""
    rng = np.random.default_rng(seed)
    V = np.full(env.n_states, v0); V[0] = V[6] = 0.0
    for _ in range(episodes):
        for s, r, s2 in env.episode(rng):
            V[s] += alpha * (r + gamma * V[s2] - V[s])
    return V[1:6]


def _eps_greedy(Q: np.ndarray, s: int, eps: float, rng: np.random.Generator) -> int:
    if rng.random() < eps:
        return int(rng.integers(Q.shape[1]))
    best = np.flatnonzero(Q[s] == Q[s].max())
    return int(rng.choice(best))


def control(env: CliffWalking, method: str, episodes: int = 500, alpha: float = 0.5, eps: float = 0.1,
            gamma: float = 1.0, seed: int = 0, max_steps: int = 10_000) -> tuple[np.ndarray, np.ndarray]:
    """On-policy SARSA (method='sarsa') or off-policy Q-learning (method='q').
    Returns (Q, sum of rewards per episode)."""
    rng = np.random.default_rng(seed)
    Q = np.zeros((env.n_states, env.n_actions)); totals = np.zeros(episodes)
    for ep in range(episodes):
        s = env.idx(env.start); a = _eps_greedy(Q, s, eps, rng); total = 0.0
        for _ in range(max_steps):
            s2, r, done = env.step(s, a); total += r
            a2 = _eps_greedy(Q, s2, eps, rng)
            if method == "sarsa":
                target = r + (0.0 if done else gamma * Q[s2, a2])
            elif method == "q":
                target = r + (0.0 if done else gamma * Q[s2].max())
            else:
                raise ValueError(f"unknown method {method!r}")
            Q[s, a] += alpha * (target - Q[s, a])
            s, a = s2, a2
            if done:
                break
        totals[ep] = total
    return Q, totals


def greedy_return(env: CliffWalking, Q: np.ndarray, max_steps: int = 200) -> float:
    """Return of the greedy policy w.r.t. Q from the start state (deterministic)."""
    s, total = env.idx(env.start), 0.0
    for _ in range(max_steps):
        s, r, done = env.step(s, int(np.argmax(Q[s]))); total += r
        if done:
            return total
    return total
