"""PS3 programming part — Unit V. Do NOT import rlcourse.mc or any RL library.
Autograder: python -m pytest 18_Problem_Sets/ps3"""
import numpy as np


def first_visit_mc(episodes, gamma: float = 1.0) -> dict:
    """episodes: list of episodes, each a list of (state, reward_received_after_leaving_state).
    Return {state: first-visit Monte Carlo estimate of v_pi(state)}."""
    raise NotImplementedError


def importance_ratio(target_probs, behaviour_probs) -> float:
    """Product of pi/b along a trajectory. Raise ValueError if b == 0 where pi > 0 (coverage)."""
    raise NotImplementedError


def weighted_is(returns, ratios) -> float:
    """Weighted importance-sampling estimate; return 0.0 when all ratios are zero."""
    raise NotImplementedError


def incremental_wis_update(C: float, V: float, G: float, W: float) -> tuple[float, float]:
    """One incremental weighted-IS step: C <- C + W; V <- V + (W / C)(G - V). Ignore W == 0."""
    raise NotImplementedError
