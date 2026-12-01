"""PS2 programming part — Units III-IV. Arrays: P[s,a,s'] transition probabilities, R[s,a] expected reward.
Terminal states are absorbing with zero reward. Do NOT import rlcourse.dp or any RL library
(you MAY import rlcourse.mdp to build test environments).  Autograder: python -m pytest 18_Problem_Sets/ps2"""
import numpy as np


def policy_evaluation(P: np.ndarray, R: np.ndarray, gamma: float, pi: np.ndarray, theta: float = 1e-10) -> np.ndarray:
    """Iterative policy evaluation for a stochastic policy pi[s,a]; stop when max change < theta."""
    raise NotImplementedError


def value_iteration(P: np.ndarray, R: np.ndarray, gamma: float, theta: float = 1e-10) -> tuple[np.ndarray, np.ndarray]:
    """Return (V*, greedy deterministic policy as an int array of actions)."""
    raise NotImplementedError


def policy_iteration(P: np.ndarray, R: np.ndarray, gamma: float) -> tuple[np.ndarray, np.ndarray]:
    """Return (V*, optimal deterministic policy as an int array). Break ties consistently."""
    raise NotImplementedError
