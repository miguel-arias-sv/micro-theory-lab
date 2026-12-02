"""Named example economies used across the lessons, apps and tests."""

from .consumer import CES
from .equilibrium import CobbDouglasExchange, ExchangeEconomy


def study_set_economy() -> CobbDouglasExchange:
    """Exercise set 3, Exercise 1: u1 = sqrt(x1 x2), e1 = (18, 4); u2 = x1^(1/3) x2^(2/3), e2 = (3, 6)."""
    return CobbDouglasExchange(alphas=(0.5, 1 / 3), endowments=[(18.0, 4.0), (3.0, 6.0)])


def multiple_equilibria_economy(rho: float = -3.0, w: float = 20.0) -> ExchangeEconomy:
    """Three Walrasian equilibria (p1 about 0.26, 1 and 3.85 when rho = -3, w = 20).

    Consumer 1 owns one unit of good 1, consumer 2 one unit of good 2. Both see the goods as strong
    complements (rho = -3, elasticity of substitution 1/4) and each puts a large weight w on the good
    they own. A price change then moves incomes so much that excess demand bends back and crosses
    zero three times (Jehle & Reny 5.2 discusses existence; uniqueness is not guaranteed).
    """
    return ExchangeEconomy([CES(rho, w, 1.0), CES(rho, 1.0, w)], [(1.0, 0.0), (0.0, 1.0)])
