"""k-armed bandits (Unit I): vectorised testbed and action-selection rules."""
from __future__ import annotations

import numpy as np


def ucb_scores(Q: np.ndarray, N: np.ndarray, t: int, c: float) -> np.ndarray:
    """Q + c*sqrt(ln t / N); untried arms (N == 0) score +inf."""
    with np.errstate(divide="ignore", invalid="ignore"):
        bonus = c * np.sqrt(np.log(t) / N)
    return np.where(N == 0, np.inf, Q + bonus)


def softmax(H: np.ndarray) -> np.ndarray:
    z = np.exp(H - H.max(-1, keepdims=True))
    return z / z.sum(-1, keepdims=True)


def gradient_update(H: np.ndarray, action: int, reward: float, baseline: float, alpha: float) -> np.ndarray:
    """One gradient-bandit step: H <- H + alpha (R - baseline)(1[a=A] - pi)."""
    pi = softmax(H)
    one_hot = np.zeros_like(H); one_hot[action] = 1.0
    return H + alpha * (reward - baseline) * (one_hot - pi)


def run_testbed(method: str = "eps", eps: float = 0.1, c: float = 2.0, alpha: float | None = None,
                q0: float = 0.0, k: int = 10, steps: int = 1000, runs: int = 2000,
                seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Average reward and fraction of optimal actions per step on the k-armed testbed.

    method: 'eps' (epsilon-greedy) or 'ucb'. alpha=None uses sample averages."""
    rng = np.random.default_rng(seed)
    q_star = rng.normal(0, 1, (runs, k)); best = q_star.argmax(1); idx = np.arange(runs)
    Q = np.full((runs, k), q0, float); N = np.zeros((runs, k))
    avg_r, opt = np.zeros(steps), np.zeros(steps)
    for t in range(steps):
        if method == "ucb":
            a = (ucb_scores(Q, N, t + 1, c) + 1e-9 * rng.random(Q.shape)).argmax(1)
        elif method == "eps":
            greedy_a = (Q + 1e-9 * rng.random(Q.shape)).argmax(1)
            a = np.where(rng.random(runs) < eps, rng.integers(0, k, runs), greedy_a)
        else:
            raise ValueError(f"unknown method {method!r}")
        r = rng.normal(q_star[idx, a], 1.0)
        N[idx, a] += 1
        step = 1.0 / N[idx, a] if alpha is None else alpha
        Q[idx, a] += step * (r - Q[idx, a])
        avg_r[t], opt[t] = r.mean(), (a == best).mean()
    return avg_r, opt
