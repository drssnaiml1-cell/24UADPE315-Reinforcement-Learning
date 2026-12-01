"""Unit tests: every reference implementation must reproduce known textbook values.
Run:  python -m pytest -q"""
import numpy as np
import pytest

from rlcourse import bandits, dp, mc, mdp, stats


# ---------------------------------------------------------------- Unit II: MDPs and returns
def test_returns_backward_example():
    assert np.allclose(mdp.returns([-1, 2, 6, 3, 2], 0.5), [2, 6, 8, 4, 2])


def test_mdp_validation_rejects_bad_rows():
    P = np.zeros((2, 1, 2)); P[0, 0, 0] = 0.5; P[1, 0, 1] = 1.0
    with pytest.raises(ValueError):
        mdp.TabularMDP(P, np.zeros((2, 1)), 0.9)


# ---------------------------------------------------------------- Unit III: Bellman equations
def test_gridworld_5x5_random_policy_values():
    g = mdp.gridworld_5x5()
    v = dp.evaluate_exact(g, np.full((25, 4), 0.25)).reshape(5, 5)
    assert np.allclose(np.round(v[0], 1), [3.3, 8.8, 4.4, 5.3, 1.5])


def test_exact_and_iterative_evaluation_agree():
    g = mdp.gridworld_5x5(); pi = np.full((25, 4), 0.25)
    v_it, sweeps = dp.evaluate_iterative(g, pi, theta=1e-12)
    assert np.allclose(v_it, dp.evaluate_exact(g, pi), atol=1e-8) and sweeps > 1


def test_gridworld_5x5_optimal_values():
    v, _, _ = dp.value_iteration(mdp.gridworld_5x5())
    assert np.allclose(np.round(v.reshape(5, 5)[0], 1), [22.0, 24.4, 22.0, 19.4, 17.5])


def test_recycling_robot_action_values():
    m = mdp.recycling_robot()
    pi = np.array([[0.7, 0.3, 0.0], [0.2, 0.3, 0.5]])
    q = dp.q_from_v(m, dp.evaluate_exact(m, pi))
    assert np.allclose(q[0, :2], [14.841, 14.178], atol=1e-3)
    assert np.allclose(q[1], [12.167, 12.493, 13.178], atol=1e-3)


# ---------------------------------------------------------------- Unit IV: dynamic programming
def test_gridworld_4x4_random_policy_values():
    v, _ = dp.evaluate_iterative(mdp.gridworld_4x4(), np.full((16, 4), 0.25), theta=1e-10)
    assert np.allclose(np.round(v[[1, 2, 3, 5, 6]]), [-14, -20, -22, -18, -20])


def test_policy_iteration_matches_value_iteration():
    g = mdp.gridworld_5x5()
    v_pi, _, steps = dp.policy_iteration(g)
    v_vi, _, _ = dp.value_iteration(g)
    assert np.allclose(v_pi, v_vi, atol=1e-6) and steps >= 1


def test_gamblers_problem_values():
    v, _, _ = dp.value_iteration(mdp.gamblers_problem(0.4), theta=1e-12)
    assert np.allclose(v[[25, 50, 75]], [0.16, 0.40, 0.64], atol=1e-6)


# ---------------------------------------------------------------- Unit I: bandits
def test_ucb_worked_example():
    s = bandits.ucb_scores(np.array([1.2, 0.9, 0.4]), np.array([6, 3, 1]), t=10, c=2.0)
    assert np.allclose(np.round(s, 2), [2.44, 2.65, 3.43]) and s.argmax() == 2


def test_ucb_untried_arm_is_selected():
    assert np.isinf(bandits.ucb_scores(np.zeros(3), np.array([1, 0, 2]), 5, 1.0)[1])


def test_gradient_bandit_worked_example():
    H = bandits.gradient_update(np.zeros(3), action=1, reward=3.0, baseline=1.0, alpha=0.3)
    assert np.allclose(H, [-0.2, 0.4, -0.2]) and np.allclose(np.round(bandits.softmax(H), 3), [0.262, 0.477, 0.262])


def test_epsilon_greedy_beats_greedy_on_testbed():
    _, opt_greedy = bandits.run_testbed("eps", eps=0.0, runs=300, steps=500, seed=1)
    _, opt_eps = bandits.run_testbed("eps", eps=0.1, runs=300, steps=500, seed=1)
    assert opt_eps[-100:].mean() > opt_greedy[-100:].mean()


# ---------------------------------------------------------------- Unit V: Monte Carlo
EPISODES = [[("A", 3), ("A", 2), ("B", -4), ("A", 4), ("B", -3)], [("B", -2), ("A", 3), ("B", -3)]]


def test_first_and_every_visit_mc_worked_example():
    fv, ev = mc.first_visit_mc(EPISODES), mc.every_visit_mc(EPISODES)
    assert fv == pytest.approx({"A": 1.0, "B": -2.5}) and ev == pytest.approx({"A": 0.5, "B": -2.75})


def test_importance_sampling_worked_example():
    rho1 = mc.importance_ratio([1, 1, 1], [0.5, 0.5, 0.5])
    rho2 = mc.importance_ratio([1, 0], [0.5, 0.5])
    assert rho1 == 8 and rho2 == 0
    assert mc.ordinary_is([1, -1], [rho1, rho2]) == 4.0
    assert mc.weighted_is([1, -1], [rho1, rho2]) == 1.0


def test_coverage_violation_raises():
    with pytest.raises(ValueError):
        mc.importance_ratio([1.0], [0.0])


def test_incremental_wis_equals_batch():
    rng = np.random.default_rng(0)
    G, W = rng.normal(size=50), rng.uniform(0, 3, size=50)
    inc = mc.IncrementalWIS()
    for g, w in zip(G, W):
        inc.update(g, w)
    assert inc.V == pytest.approx(mc.weighted_is(G, W))


# ---------------------------------------------------------------- reporting standard
def test_mean_ci_brackets_mean_and_needs_two_seeds():
    m, lo, hi = stats.mean_ci([1.0, 2.0, 3.0, 4.0])
    assert lo <= m <= hi
    with pytest.raises(ValueError):
        stats.mean_ci([1.0])


def test_interquartile_mean_ignores_outliers():
    assert stats.interquartile_mean([0, 1, 1, 1, 1, 100, 1, 1]) == pytest.approx(1.0)


# ---------------------------------------------------------------- Bridge (Unit VI preview): TD learning
from rlcourse import td  # noqa: E402


def test_td0_random_walk_converges_to_true_values():
    v = np.mean([td.td0_prediction(td.RandomWalk(), 500, alpha=0.05, seed=s) for s in range(5)], axis=0)
    assert np.abs(v - td.RandomWalk.true_values).max() < 0.06


def test_q_learning_finds_optimal_cliff_path():
    Q, _ = td.control(td.CliffWalking(), "q", episodes=500, seed=0)
    assert td.greedy_return(td.CliffWalking(), Q) == -13


def test_sarsa_learns_safer_path_than_q_learning():
    Q, _ = td.control(td.CliffWalking(), "sarsa", episodes=500, seed=0)
    r = td.greedy_return(td.CliffWalking(), Q)
    assert -30 < r < -13          # reaches the goal, but by a longer, safer route
