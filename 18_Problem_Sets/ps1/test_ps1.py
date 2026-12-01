"""PS1 autograder (30 points). Each test lists its points."""
import numpy as np


def test_sample_average_update_5pts(impl, run):
    Q, N = np.zeros(3), np.zeros(3)
    for a, r in [(0, 2), (1, 0), (0, 4), (2, 1), (0, 3)]:
        Q2, N2 = run(impl.update_sample_average, Q, N, a, r)
        Q, N = Q2, N2
    assert np.allclose(Q, [3, 0, 1]) and np.allclose(N, [3, 1, 1])


def test_update_does_not_mutate_inputs_2pts(impl, run):
    Q, N = np.zeros(2), np.zeros(2)
    run(impl.update_sample_average, Q, N, 0, 5.0)
    assert Q[0] == 0 and N[0] == 0


def test_epsilon_zero_is_greedy_with_random_ties_6pts(impl, run):
    rng = np.random.default_rng(0)
    picks = {run(impl.epsilon_greedy_action, np.array([1.0, 3.0, 3.0, 0.0]), 0.0, rng) for _ in range(200)}
    assert picks == {1, 2}


def test_epsilon_one_is_uniform_5pts(impl, run):
    rng = np.random.default_rng(1)
    counts = np.bincount([run(impl.epsilon_greedy_action, np.array([9.0, 0, 0, 0]), 1.0, rng) for _ in range(4000)], minlength=4)
    assert np.all(np.abs(counts / 4000 - 0.25) < 0.04)


def test_ucb_worked_example_4pts(impl, run):
    assert run(impl.ucb_action, np.array([1.2, 0.9, 0.4]), np.array([6, 3, 1]), 10, 2.0) == 2


def test_ucb_tries_untried_arm_first_3pts(impl, run):
    assert run(impl.ucb_action, np.array([5.0, 0.0, 9.0]), np.array([3, 0, 2]), 6, 1.0) == 1


def test_discounted_returns_5pts(impl, run):
    assert np.allclose(run(impl.discounted_returns, [-1, 2, 6, 3, 2], 0.5), [2, 6, 8, 4, 2])
    assert np.allclose(run(impl.discounted_returns, [1, 1, 1], 1.0), [3, 2, 1])
