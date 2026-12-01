"""rlcourse — reference implementations for 24UADPE315 Reinforcement Learning.

Production-level companion to the lab notebooks: typed, documented, deterministic
(seeded) and covered by unit tests that check textbook values.

Modules
-------
bandits  : k-armed testbed, epsilon-greedy, UCB, gradient bandit           (Unit I)
mdp      : tabular MDP container, gridworlds, recycling robot, returns      (Units II-III)
dp       : policy evaluation, policy improvement, policy & value iteration  (Units III-IV)
mc       : first-visit MC prediction, MC control, importance sampling       (Unit V)
td       : TD(0), SARSA, Q-learning — optional bridge beyond the syllabus
stats    : multi-seed aggregation and confidence intervals for reporting
"""
from . import bandits, dp, mc, mdp, stats, td  # noqa: F401

__version__ = "1.0.0"
__all__ = ["bandits", "mdp", "dp", "mc", "stats", "td"]
