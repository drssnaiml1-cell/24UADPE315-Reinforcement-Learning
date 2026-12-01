"""Reporting utilities: results over several seeds with confidence intervals (production standard)."""
from __future__ import annotations

import numpy as np


def mean_ci(samples, confidence: float = 0.95, n_boot: int = 10_000, seed: int = 0) -> tuple[float, float, float]:
    """Mean and percentile-bootstrap confidence interval across independent seeds."""
    x = np.asarray(samples, float)
    if x.size < 2:
        raise ValueError("need at least two seeds to report uncertainty")
    rng = np.random.default_rng(seed)
    boots = rng.choice(x, (n_boot, x.size), replace=True).mean(1)
    lo, hi = np.quantile(boots, [(1 - confidence) / 2, 1 - (1 - confidence) / 2])
    return float(x.mean()), float(lo), float(hi)


def interquartile_mean(samples) -> float:
    """IQM: mean of the middle 50% of scores — robust aggregate recommended for RL benchmarks."""
    x = np.sort(np.asarray(samples, float))
    n = x.size
    return float(x[n // 4: n - n // 4].mean()) if n >= 4 else float(x.mean())
