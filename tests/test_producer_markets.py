"""Producer theory, uncertainty and markets: closed forms vs theorems and the worked exercises."""

import numpy as np
import pytest

from microlab import (
    CES,
    CARA,
    CRRA,
    CobbDouglasExchange,
    CobbDouglasTech,
    CompetitiveIndustry,
    ExchangeEconomy,
    lottery_summary,
    revealed_preference_check,
)
from microlab import checks

rng = np.random.default_rng(2011)


@pytest.mark.parametrize("seed", range(20))
def test_producer_theorems(seed):
    r = np.random.default_rng(seed)
    a, b = r.uniform(0.1, 0.45, 2)
    tech = CobbDouglasTech(a, b, r.uniform(0.5, 2))
    p, w1, w2, y = r.uniform(1, 5), r.uniform(0.5, 3), r.uniform(0.5, 3), r.uniform(1, 20)
    for name, lhs, rhs, ok in checks.producer_report(tech, p, w1, w2, y):
        assert ok, f"{name}: {lhs} vs {rhs}"


@pytest.mark.parametrize("seed", range(10))
def test_short_run_cost_never_below_long_run(seed):
    r = np.random.default_rng(seed)
    tech = CobbDouglasTech(*r.uniform(0.2, 0.8, 2))
    w1, w2 = r.uniform(0.5, 3, 2)
    ys = np.linspace(0.1, 20, 50)
    for xb in r.uniform(0.2, 10, 3):
        assert np.all(tech.sr_cost(w1, w2, ys, xb) >= tech.cost(w1, w2, ys) - 1e-9)


def test_study_set_2_numbers():
    half = CobbDouglasTech(0.5, 0.5)
    assert np.isclose(half.cost(4, 9, 10), 120)
    assert np.allclose(half.conditional_demands(4, 9, 10), (15, 20 / 3))
    assert np.isclose(half.sr_cost(1, 1, 8, 4), 20)
    drs = CobbDouglasTech(0.25, 0.5)
    assert np.isclose(drs.supply(16, 1, 2), 64)
    assert np.isclose(drs.profit(16, 1, 2), 256)
    assert np.isclose(half.sr_supply(4, 1, 4), 8)
    assert np.isclose(half.sr_profit(4, 1, 1, 4), 12)


def test_constant_returns_flat_average_cost():
    crs = CobbDouglasTech(0.4, 0.6)
    ys = np.array([1.0, 5.0, 50.0])
    ac = crs.average_cost(2, 3, ys)
    assert np.allclose(ac, ac[0]) and np.allclose(crs.marginal_cost(2, 3, ys), ac)
    assert not crs.has_profit_max()


def test_study_set_3_equilibrium():
    econ = CobbDouglasExchange(alphas=(0.5, 1 / 3), endowments=[(18, 4), (3, 6)])
    p = econ.price()
    assert np.isclose(p, 4 / 11)
    (x11, x12), (x21, x22) = econ.allocation(p)
    assert np.allclose((x11, x12, x21, x22), (14.5, 58 / 11, 6.5, 52 / 11))
    assert np.allclose(econ.excess_demand(p), 0, atol=1e-9)
    assert np.isclose(econ.contract_curve(14.5), 58 / 11)
    lo, hi = econ.core_interval()
    assert np.isclose(lo, (-18 + 6 * np.sqrt(219)) / 5, atol=1e-6)
    assert 15.2 < hi < 15.22
    assert np.isclose(econ.equilibria()[0], p, rtol=1e-6)


def test_cobb_douglas_exchange_positional_call():
    """The app and the notebook call CobbDouglasExchange(alphas, endowments) by position."""
    econ = CobbDouglasExchange((0.5, 1 / 3), [(18, 4), (3, 6)])
    assert np.isclose(econ.price(), 4 / 11)
    assert econ.endowments == [(18.0, 4.0), (3.0, 6.0)]


@pytest.mark.parametrize("p1", [0.1, 0.7, 3.0, 25.0])
def test_walras_law_everywhere(p1):
    econ = ExchangeEconomy([CES(-3, 1, 0.5), CES(0.5, 0.3, 1)], [(4, 1), (1, 6)])
    assert np.isclose(econ.walras_law_value(p1), 0, atol=1e-9)


def test_multiple_equilibria_example():
    """The example used in lesson 12: strong complements give three equilibria."""
    from microlab.examples import multiple_equilibria_economy

    econ = multiple_equilibria_economy()
    assert len(econ.equilibria(0.05, 20)) == 3


def test_industry_long_run():
    ind = CompetitiveIndustry(F=16, k=1, d0=200, d1=5)
    assert np.isclose(ind.lr_price(), 8)
    assert np.isclose(ind.lr_firm_output(), 4)
    assert np.isclose(ind.lr_firms(), 40)
    assert ind.sr_profit_per_firm(10) > 0 > ind.sr_profit_per_firm(80)


def test_risk_premium_signs():
    s = lottery_summary(CRRA(2), [20, 80], [0.5, 0.5])
    assert s["risk premium"] > 0 and np.isclose(s["certainty equivalent"], 32)
    s0 = lottery_summary(CRRA(0), [20, 80], [0.5, 0.5])  # risk neutral
    assert np.isclose(s0["risk premium"], 0)
    assert lottery_summary(CARA(0.05), [20, 80], [0.5, 0.5])["risk premium"] > 0


def test_warp():
    ok = revealed_preference_check((1, 2), (6, 2), (2, 1), (2, 6))
    assert ok["WARP holds"]
    bad = revealed_preference_check((1, 1), (4, 4), (1, 1), (5, 3))
    assert not bad["WARP holds"]
