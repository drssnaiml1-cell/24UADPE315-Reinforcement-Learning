"""PS2 autograder (30 points)."""
import numpy as np

from rlcourse import mdp


def _q(m, V):
    return m.R + m.gamma * m.P @ V


def test_policy_evaluation_5x5_random_10pts(impl, run):
    m = mdp.gridworld_5x5()
    V = run(impl.policy_evaluation, m.P, m.R, m.gamma, np.full((25, 4), 0.25))
    assert np.allclose(np.round(V.reshape(5, 5)[0], 1), [3.3, 8.8, 4.4, 5.3, 1.5])


def test_value_iteration_5x5_10pts(impl, run):
    m = mdp.gridworld_5x5()
    V, pi = run(impl.value_iteration, m.P, m.R, m.gamma)
    assert np.allclose(np.round(V.reshape(5, 5)[0], 1), [22.0, 24.4, 22.0, 19.4, 17.5])
    Q = _q(m, V)
    assert np.allclose(Q[np.arange(25), pi], Q.max(1), atol=1e-6)      # returned policy is greedy


def test_policy_iteration_agrees_10pts(impl, run):
    m = mdp.gridworld_5x5(0.8)
    V, pi = run(impl.policy_iteration, m.P, m.R, m.gamma)
    V2, _ = run(impl.value_iteration, m.P, m.R, m.gamma)
    assert np.allclose(V, V2, atol=1e-6) and pi.dtype.kind in "iu"
