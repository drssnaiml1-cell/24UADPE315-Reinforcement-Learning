"""PS3 autograder (30 points)."""
import numpy as np
import pytest

EPISODES = [[("A", 3), ("A", 2), ("B", -4), ("A", 4), ("B", -3)], [("B", -2), ("A", 3), ("B", -3)]]


def test_first_visit_mc_8pts(impl, run):
    assert run(impl.first_visit_mc, EPISODES) == pytest.approx({"A": 1.0, "B": -2.5})


def test_first_visit_mc_discounted_4pts(impl, run):
    assert run(impl.first_visit_mc, [[("X", 1), ("Y", 1)]], 0.5) == pytest.approx({"X": 1.5, "Y": 1.0})


def test_importance_ratio_6pts(impl, run):
    assert run(impl.importance_ratio, [1, 1, 1], [0.5, 0.5, 0.5]) == pytest.approx(8.0)
    assert run(impl.importance_ratio, [1, 0], [0.5, 0.5]) == 0.0
    with pytest.raises(ValueError):
        run(impl.importance_ratio, [1.0], [0.0])


def test_weighted_is_6pts(impl, run):
    assert run(impl.weighted_is, [1, -1], [8, 0]) == pytest.approx(1.0)
    assert run(impl.weighted_is, [1, -1], [0, 0]) == 0.0


def test_incremental_wis_matches_batch_6pts(impl, run):
    rng = np.random.default_rng(0)
    G, W = rng.normal(size=40), rng.uniform(0, 3, size=40)
    C, V = 0.0, 0.0
    for g, w in zip(G, W):
        C, V = run(impl.incremental_wis_update, C, V, g, w)
    assert V == pytest.approx(float(np.dot(W, G) / W.sum()))
