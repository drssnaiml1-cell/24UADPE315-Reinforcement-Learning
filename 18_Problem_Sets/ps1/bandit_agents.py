"""PS1 programming part — Units I-II. Implement every function; do NOT import rlcourse or any RL library.
Run the autograder:  python -m pytest 18_Problem_Sets/ps1"""
import numpy as np


def epsilon_greedy_action(Q: np.ndarray, epsilon: float, rng: np.random.Generator) -> int:
    """With probability epsilon return a uniformly random arm; otherwise a greedy arm,
    breaking ties uniformly at random among all arms with the maximal Q."""
    raise NotImplementedError


def update_sample_average(Q: np.ndarray, N: np.ndarray, a: int, r: float) -> tuple[np.ndarray, np.ndarray]:
    """Return NEW arrays (do not modify inputs) after observing reward r for arm a:
    N[a] += 1;  Q[a] += (r - Q[a]) / N[a]."""
    raise NotImplementedError


def ucb_action(Q: np.ndarray, N: np.ndarray, t: int, c: float) -> int:
    """UCB: argmax_a Q[a] + c*sqrt(ln t / N[a]); any arm with N[a] == 0 is selected first (lowest index)."""
    raise NotImplementedError


def discounted_returns(rewards, gamma: float) -> np.ndarray:
    """Return G_0..G_{T-1} for one episode using a single backward pass."""
    raise NotImplementedError
