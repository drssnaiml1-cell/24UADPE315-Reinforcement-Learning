"""Monte Carlo prediction and importance sampling (Unit V)."""
from __future__ import annotations

from collections import defaultdict
from typing import Hashable, Iterable, Sequence

import numpy as np

Episode = Sequence[tuple[Hashable, float]]          # [(state, reward_after_state), ...]


def first_visit_mc(episodes: Iterable[Episode], gamma: float = 1.0) -> dict:
    """First-visit MC estimate of v_pi from complete episodes."""
    V: dict = defaultdict(float); N: dict = defaultdict(int)
    for ep in episodes:
        first = {}
        for t, (s, _) in enumerate(ep):
            first.setdefault(s, t)
        G = 0.0
        for t in range(len(ep) - 1, -1, -1):
            s, r = ep[t]; G = r + gamma * G
            if first[s] == t:
                N[s] += 1; V[s] += (G - V[s]) / N[s]
    return dict(V)


def every_visit_mc(episodes: Iterable[Episode], gamma: float = 1.0) -> dict:
    """Every-visit MC estimate of v_pi."""
    V: dict = defaultdict(float); N: dict = defaultdict(int)
    for ep in episodes:
        G = 0.0
        for t in range(len(ep) - 1, -1, -1):
            s, r = ep[t]; G = r + gamma * G
            N[s] += 1; V[s] += (G - V[s]) / N[s]
    return dict(V)


def importance_ratio(target_probs: Sequence[float], behaviour_probs: Sequence[float]) -> float:
    """rho = prod pi(A_k|S_k) / b(A_k|S_k) along one trajectory."""
    t, b = np.asarray(target_probs, float), np.asarray(behaviour_probs, float)
    if np.any((b == 0) & (t > 0)):
        raise ValueError("coverage violated: b(a|s)=0 where pi(a|s)>0")
    return float(np.prod(t / b))


def ordinary_is(returns: Sequence[float], ratios: Sequence[float]) -> float:
    return float(np.dot(ratios, returns) / len(returns))


def weighted_is(returns: Sequence[float], ratios: Sequence[float]) -> float:
    den = float(np.sum(ratios))
    return float(np.dot(ratios, returns) / den) if den > 0 else 0.0


class IncrementalWIS:
    """Incremental weighted importance sampling: C += W; V += (W/C)(G - V)."""

    def __init__(self) -> None:
        self.C = 0.0
        self.V = 0.0

    def update(self, G: float, W: float) -> float:
        if W == 0:
            return self.V
        self.C += W
        self.V += (W / self.C) * (G - self.V)
        return self.V
