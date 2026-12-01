"""Autograder plumbing for the problem sets.

* Students: implement the functions in psN/*_agents.py and run  `python -m pytest 18_Problem_Sets/psN`.
  Functions still raising NotImplementedError are reported as SKIPPED, not failed.
* Grading (GitHub Classroom): `PS_STRICT=1` turns "not implemented" into a failure.
* Staff / CI: `PS_REFERENCE=1 python -m pytest 18_Problem_Sets` runs the same tests against
  reference adapters built on the rlcourse package, proving that every test is correct.
"""
import importlib
import os
import sys
import types
from pathlib import Path

import pytest

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))          # repo root -> import rlcourse


def _reference(name: str) -> types.ModuleType:
    import numpy as np
    from rlcourse import bandits, dp, mc, mdp
    m = types.ModuleType(name)
    if name == "bandit_agents":
        def upd(Q, N, a, r):
            Q, N = Q.copy(), N.copy(); N[a] += 1; Q[a] += (r - Q[a]) / N[a]; return Q, N
        m.update_sample_average = upd
        m.ucb_action = lambda Q, N, t, c: int(np.argmax(bandits.ucb_scores(Q, N, t, c)))
        m.discounted_returns = lambda rewards, gamma: mdp.returns(rewards, gamma)
        def eps(Q, epsilon, rng):
            if rng.random() < epsilon:
                return int(rng.integers(len(Q)))
            return int(rng.choice(np.flatnonzero(Q == Q.max())))
        m.epsilon_greedy_action = eps
    elif name == "dp_agents":
        def pe(P, R, gamma, pi, theta=1e-10):
            return dp.evaluate_iterative(mdp.TabularMDP(P, R, gamma), pi, theta)[0]
        def vi(P, R, gamma, theta=1e-10):
            V, pi, _ = dp.value_iteration(mdp.TabularMDP(P, R, gamma), theta); return V, pi.argmax(1)
        def pit(P, R, gamma):
            V, pi, _ = dp.policy_iteration(mdp.TabularMDP(P, R, gamma)); return V, pi.argmax(1)
        m.policy_evaluation, m.value_iteration, m.policy_iteration = pe, vi, pit
    elif name == "mc_agents":
        m.first_visit_mc, m.importance_ratio, m.weighted_is = mc.first_visit_mc, mc.importance_ratio, mc.weighted_is
        def inc(C, V, G, W):
            if W == 0:
                return C, V
            C += W; return C, V + (W / C) * (G - V)
        m.incremental_wis_update = inc
    return m


@pytest.fixture
def impl(request):
    """The implementation under test (student module, or reference with PS_REFERENCE=1)."""
    folder = Path(request.fspath).parent
    name = {"ps1": "bandit_agents", "ps2": "dp_agents", "ps3": "mc_agents"}[folder.name]
    if os.environ.get("PS_REFERENCE") == "1":
        return _reference(name)
    sys.path.insert(0, str(folder))
    return importlib.import_module(name)


@pytest.fixture
def run():
    """Call an implementation; unimplemented student functions are SKIPPED rather than failed."""
    def _run(fn, *args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except NotImplementedError:
            if os.environ.get("PS_STRICT") == "1":          # grading mode: unfinished work earns no points
                pytest.fail(f"{fn.__name__} not implemented")
            pytest.skip(f"{fn.__name__} not implemented yet")
    return _run
