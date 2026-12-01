"""Finite MDPs as arrays, classic example environments, and returns (Units II-III)."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np


@dataclass(frozen=True)
class TabularMDP:
    """Finite MDP with expected-reward form.

    P[s, a, s'] = p(s' | s, a)   (rows sum to 1; terminal states self-loop with reward 0)
    R[s, a]     = r(s, a) = E[R_{t+1} | S_t=s, A_t=a]
    """
    P: np.ndarray
    R: np.ndarray
    gamma: float
    terminal: tuple[int, ...] = ()

    def __post_init__(self) -> None:
        nS, nA, nS2 = self.P.shape
        if nS != nS2 or self.R.shape != (nS, nA):
            raise ValueError("P must be (S, A, S) and R must be (S, A)")
        if not np.allclose(self.P.sum(-1), 1.0):
            raise ValueError("each p(.|s,a) must sum to 1")
        if not 0.0 <= self.gamma <= 1.0:
            raise ValueError("gamma must lie in [0, 1]")

    @property
    def n_states(self) -> int:
        return self.P.shape[0]

    @property
    def n_actions(self) -> int:
        return self.P.shape[1]


def returns(rewards: Sequence[float], gamma: float) -> np.ndarray:
    """All discounted returns G_0..G_{T-1} of one episode in O(T) using G_t = R_{t+1} + gamma*G_{t+1}."""
    out = np.zeros(len(rewards))
    g = 0.0
    for t in range(len(rewards) - 1, -1, -1):
        g = rewards[t] + gamma * g
        out[t] = g
    return out


def gridworld_4x4(gamma: float = 1.0) -> TabularMDP:
    """Sutton & Barto Example 4.1: 4x4 grid, terminals {0, 15}, reward -1 per move."""
    n, moves = 4, [(-1, 0), (0, 1), (1, 0), (0, -1)]
    P = np.zeros((16, 4, 16)); R = np.zeros((16, 4))
    for s in range(16):
        for a, (dr, dc) in enumerate(moves):
            if s in (0, 15):
                P[s, a, s] = 1.0
                continue
            r, c = divmod(s, n)
            nr, nc = r + dr, c + dc
            s2 = nr * n + nc if 0 <= nr < n and 0 <= nc < n else s
            P[s, a, s2] = 1.0; R[s, a] = -1.0
    return TabularMDP(P, R, gamma, terminal=(0, 15))


def gridworld_5x5(gamma: float = 0.9) -> TabularMDP:
    """Sutton & Barto Example 3.5: A=(0,1)->A'=(4,1) +10, B=(0,3)->B'=(2,3) +5, off-grid -1."""
    n, moves = 5, [(-1, 0), (0, 1), (1, 0), (0, -1)]
    special = {(0, 1): ((4, 1), 10.0), (0, 3): ((2, 3), 5.0)}
    P = np.zeros((25, 4, 25)); R = np.zeros((25, 4))
    for s in range(25):
        r, c = divmod(s, n)
        for a, (dr, dc) in enumerate(moves):
            if (r, c) in special:
                (r2, c2), rew = special[(r, c)]
            elif 0 <= r + dr < n and 0 <= c + dc < n:
                (r2, c2), rew = (r + dr, c + dc), 0.0
            else:
                (r2, c2), rew = (r, c), -1.0
            P[s, a, r2 * n + c2] = 1.0; R[s, a] = rew
    return TabularMDP(P, R, gamma)


def recycling_robot(alpha: float = 0.8, beta: float = 0.6, r_search: float = 2.0,
                    r_wait: float = 1.0, gamma: float = 0.9) -> TabularMDP:
    """Sutton & Barto Example 3.3. States 0=high, 1=low; actions 0=search, 1=wait, 2=recharge.
    'recharge' in high is modelled as a no-op wait with reward 0 so that A(s) is uniform."""
    P = np.zeros((2, 3, 2)); R = np.zeros((2, 3))
    P[0, 0] = [alpha, 1 - alpha]; R[0, 0] = r_search
    P[0, 1] = [1, 0]; R[0, 1] = r_wait
    P[0, 2] = [1, 0]; R[0, 2] = 0.0
    P[1, 0] = [1 - beta, beta]; R[1, 0] = beta * r_search + (1 - beta) * -3.0
    P[1, 1] = [0, 1]; R[1, 1] = r_wait
    P[1, 2] = [1, 0]; R[1, 2] = 0.0
    return TabularMDP(P, R, gamma)


def gamblers_problem(p_heads: float = 0.4, goal: int = 100) -> TabularMDP:
    """Sutton & Barto Example 4.3 as a TabularMDP. Action a = stake (invalid stakes act as stake 1...
    here invalid stakes are mapped to a self-loop with reward 0 and are never optimal)."""
    nS, nA = goal + 1, goal // 2 + 1
    P = np.zeros((nS, nA, nS)); R = np.zeros((nS, nA))
    for s in range(nS):
        for a in range(nA):
            if s in (0, goal) or a == 0 or a > min(s, goal - s):
                P[s, a, s] = 1.0
                continue
            P[s, a, s + a] += p_heads; P[s, a, s - a] += 1 - p_heads
            R[s, a] = p_heads * (1.0 if s + a == goal else 0.0)
    return TabularMDP(P, R, 1.0, terminal=(0, goal))
