"""T-021 AC: the CI of a no-skill synthetic case must cover zero.

A single draw proves nothing (one simulation can land 3 sigma away from zero),
so this test measures what a CI is FOR: the coverage rate across many
independent no-skill simulations. A ~95% interval should miss ~5% of the time.
"""

import numpy as np

from trendlab.bootstrap import sharpe_ci, sharpe_diff_ci


def test_no_skill_diff_ci_coverage():
    sims = 50
    covered = 0
    for seed in range(sims):
        rng = np.random.default_rng(seed)
        r1 = rng.normal(0.0003, 0.01, 500)   # two independent no-skill series
        r2 = rng.normal(0.0003, 0.01, 500)
        lo, hi = sharpe_diff_ci(r1, r2, B=400)
        covered += lo < 0.0 < hi
    assert covered >= sims * 0.9, f"only {covered}/{sims} CIs covered zero"


def test_sharpe_ci_contains_point_estimate_for_skillful_series():
    rng = np.random.default_rng(8)
    r = rng.normal(0.0008, 0.01, 1000)  # genuinely positive drift
    lo, hi = sharpe_ci(r)
    point = (r.mean() - 0.02 / 252) / r.std() * np.sqrt(252)
    assert lo < point < hi


def test_determinism_same_seed():
    rng = np.random.default_rng(9)
    r = rng.normal(0.0003, 0.01, 400)
    assert sharpe_ci(r) == sharpe_ci(r)