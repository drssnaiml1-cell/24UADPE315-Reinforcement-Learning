"""Dynamic programming for known MDPs (Units III-IV)."""
from __future__ import annotations

import numpy as np

from .mdp import TabularMDP


def policy_matrices(mdp: TabularMDP, pi: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """P_pi[s, s'] and r_pi[s] for a stochastic policy pi[s, a]."""
    return np.einsum("sa,sat->st", pi, mdp.P), (pi * mdp.R).sum(1)


def evaluate_exact(mdp: TabularMDP, pi: np.ndarray) -> np.ndarray:
    """Solve v = r_pi + gamma P_pi v directly (requires gamma < 1 or proper termination)."""
    P_pi, r_pi = policy_matrices(mdp, pi)
    A = np.eye(mdp.n_states) - mdp.gamma * P_pi
    for s in mdp.terminal:                     # fix terminal values at 0
        A[s] = 0.0; A[s, s] = 1.0; r_pi = r_pi.copy(); r_pi[s] = 0.0
    return np.linalg.solve(A, r_pi)


def evaluate_iterative(mdp: TabularMDP, pi: np.ndarray, theta: float = 1e-10,
                       max_sweeps: int = 100_000, in_place: bool = True) -> tuple[np.ndarray, int]:
    """Iterative policy evaluation. Returns (V, sweeps)."""
    V = np.zeros(mdp.n_states)
    Q_backup = lambda V_, s: (pi[s] * (mdp.R[s] + mdp.gamma * mdp.P[s] @ V_)).sum()  # noqa: E731
    for sweep in range(1, max_sweeps + 1):
        delta = 0.0
        src = V if in_place else V.copy()
        for s in range(mdp.n_states):
            if s in mdp.terminal:
                continue
            v_new = Q_backup(src, s)
            delta = max(delta, abs(v_new - V[s])); V[s] = v_new
        if delta < theta:
            return V, sweep
    raise RuntimeError("policy evaluation did not converge")


def q_from_v(mdp: TabularMDP, V: np.ndarray) -> np.ndarray:
    """q(s,a) = r(s,a) + gamma * sum_s' p(s'|s,a) V(s')."""
    return mdp.R + mdp.gamma * mdp.P @ V


def greedy(Q: np.ndarray, tol: float = 1e-9) -> np.ndarray:
    """Deterministic greedy policy (lowest index among near-ties) as a one-hot matrix."""
    best = np.argmax(Q >= Q.max(1, keepdims=True) - tol, axis=1)
    return np.eye(Q.shape[1])[best]


def policy_iteration(mdp: TabularMDP, theta: float = 1e-10) -> tuple[np.ndarray, np.ndarray, int]:
    """Returns (V*, pi*, number of improvement steps)."""
    pi = np.full((mdp.n_states, mdp.n_actions), 1.0 / mdp.n_actions)
    for k in range(1, 10_000):
        V, _ = evaluate_iterative(mdp, pi, theta)
        new_pi = greedy(q_from_v(mdp, V))
        if np.array_equal(new_pi, pi):
            return V, pi, k - 1
        pi = new_pi
    raise RuntimeError("policy iteration did not converge")


def value_iteration(mdp: TabularMDP, theta: float = 1e-10,
                    max_sweeps: int = 100_000) -> tuple[np.ndarray, np.ndarray, int]:
    """In-place value iteration. Returns (V*, greedy pi*, sweeps)."""
    V = np.zeros(mdp.n_states)
    for sweep in range(1, max_sweeps + 1):
        delta = 0.0
        for s in range(mdp.n_states):
            if s in mdp.terminal:
                continue
            v_new = (mdp.R[s] + mdp.gamma * mdp.P[s] @ V).max()
            delta = max(delta, abs(v_new - V[s])); V[s] = v_new
        if delta < theta:
            return V, greedy(q_from_v(mdp, V)), sweep
    raise RuntimeError("value iteration did not converge")
