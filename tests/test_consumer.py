"""Consumer theory: closed forms vs theorems vs brute-force optimisation, on random parameters."""

import numpy as np
import pytest
from scipy.optimize import minimize_scalar

from microlab import CES, CobbDouglas, Leontief, PerfectSubstitutes, QuasiLinear, slutsky_decomposition
from microlab import checks

rng = np.random.default_rng(2011)


def smooth_families(n=25):
    for _ in range(n):
        yield CobbDouglas(rng.uniform(0.1, 0.9), rng.uniform(0.1, 1.5))
        rho = rng.choice([rng.uniform(-4, -0.1), rng.uniform(0.1, 0.9)])
        yield CES(rho, rng.uniform(0.3, 2), rng.uniform(0.3, 2))


def prices():
    return rng.uniform(0.5, 4), rng.uniform(0.5, 4), rng.uniform(5, 50)


@pytest.mark.parametrize("prefs", list(smooth_families()))
def test_theorems_hold(prefs):
    p1, p2, y = prices()
    for name, lhs, rhs, ok in checks.consumer_report(prefs, p1, p2, y):
        assert ok, f"{prefs}: {name}: {lhs} vs {rhs}"


@pytest.mark.parametrize("prefs", list(smooth_families(10)))
def test_marshallian_beats_brute_force(prefs):
    """Search along the budget line: no affordable bundle beats the closed form."""
    p1, p2, y = prices()
    x1, x2 = prefs.marshallian(p1, p2, y)
    res = minimize_scalar(lambda t: -prefs.utility(t, (y - p1 * t) / p2), bounds=(1e-9, y / p1 - 1e-9), method="bounded",
                          options={"xatol": 1e-12})
    assert prefs.utility(x1, x2) >= -res.fun - 1e-7 * abs(res.fun)
    assert np.isclose(x1, res.x, rtol=1e-3)


@pytest.mark.parametrize("prefs", list(smooth_families(10)))
def test_slutsky_matrix_symmetric_nsd(prefs):
    p1, p2, y = prices()
    s = checks.slutsky_matrix(prefs, p1, p2, y)
    assert np.isclose(s[0, 1], s[1, 0], rtol=1e-4, atol=1e-7)
    assert np.all(np.linalg.eigvalsh((s + s.T) / 2) <= 1e-6)


@pytest.mark.parametrize("prefs", list(smooth_families(5)) + [PerfectSubstitutes(1, 2), Leontief(1, 2)])
def test_homogeneity_and_duality(prefs):
    p1, p2, y = prices()
    a, b = checks.homogeneity(prefs, p1, p2, y)
    assert np.allclose(a, b)
    lhs, rhs = checks.duality(prefs, p1, p2, y)
    assert np.isclose(lhs, rhs)


def test_study_set_numbers():
    """The worked numbers in exercises/set-1-consumer.md."""
    cd = CobbDouglas(0.25, 0.75)
    assert np.allclose(cd.marshallian(1, 3, 40), (10, 10))
    ces = CES(-1)
    assert np.allclose(ces.hicksian(4, 1, 10), (15, 30))
    assert np.isclose(ces.expenditure(4, 1, 10), 90)
    ces2 = CES(0.5)
    assert np.allclose(ces2.marshallian(1, 2, 30), (20, 5))
    assert np.isclose(ces2.indirect(1, 2, 30), 45)
    d = slutsky_decomposition(CobbDouglas(0.5), 1, 4, 4, 16)
    assert np.isclose(d["substitution"], -4) and np.isclose(d["income"], -2)
    assert np.isclose(d["compensating_income"], 32)


def test_quasilinear_has_no_income_effect():
    q = QuasiLinear(2.0)
    d = slutsky_decomposition(q, 1.0, 2.0, 1.0, 20.0)
    assert np.isclose(d["income"], 0.0)
    assert np.isclose(d["substitution"], d["total"])
