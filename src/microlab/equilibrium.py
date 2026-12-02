"""Markets: two-good exchange economies (Jehle & Reny 5.1-5.2) and a competitive industry (J&R 4.1).

Good 2 is the numeraire (p2 = 1) throughout, so a price system is just p1.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.optimize import brentq

from .consumer import CobbDouglas, Preferences


@dataclass
class ExchangeEconomy:
    """Two consumers, two goods. Each consumer has preferences and an endowment (e1, e2)."""

    consumers: list[Preferences]
    endowments: list[tuple[float, float]]

    @property
    def totals(self):
        e = np.asarray(self.endowments, dtype=float)
        return e.sum(axis=0)

    def incomes(self, p1, p2=1.0):
        return [p1 * e1 + p2 * e2 for e1, e2 in self.endowments]

    def demands(self, p1, p2=1.0):
        return [c.marshallian(p1, p2, m) for c, m in zip(self.consumers, self.incomes(p1, p2))]

    def excess_demand(self, p1, p2=1.0):
        """z(p) = total demand - total endowment, for both goods."""
        d = np.asarray(self.demands(p1, p2), dtype=float).sum(axis=0)
        return d - self.totals

    def walras_law_value(self, p1, p2=1.0):
        """p . z(p): zero at every price (Walras' law), not only in equilibrium."""
        z = self.excess_demand(p1, p2)
        return float(p1 * z[0] + p2 * z[1])

    def equilibria(self, lo=1e-3, hi=1e3, n=4000):
        """All market-clearing p1 in [lo, hi]: scan for sign changes of z1, then refine each root."""
        grid = np.geomspace(lo, hi, n)
        z = np.array([self.excess_demand(p)[0] for p in grid])
        roots = []
        for i in range(n - 1):
            if np.sign(z[i]) == 0:
                roots.append(grid[i])
            elif np.sign(z[i]) != np.sign(z[i + 1]):
                roots.append(brentq(lambda p: self.excess_demand(p)[0], grid[i], grid[i + 1]))
        return roots

    def allocation(self, p1, p2=1.0):
        return self.demands(p1, p2)


class CobbDouglasExchange(ExchangeEconomy):
    """Both consumers Cobb-Douglas: u_i = x1^alpha_i x2^(1-alpha_i). Everything in closed form.

    CobbDouglasExchange(alphas, endowments): alphas first, so positional calls read naturally.
    """

    def __init__(self, alphas=(0.5, 1 / 3), endowments=None):
        self.alphas = tuple(float(a) for a in alphas)
        if endowments is None:
            endowments = [(18.0, 4.0), (3.0, 6.0)]
        self.endowments = [tuple(map(float, e)) for e in endowments]
        if len(self.alphas) != 2 or len(self.endowments) != 2:
            raise ValueError("two consumers: two alphas and two endowments")
        self.consumers = [CobbDouglas(a) for a in self.alphas]

    def __repr__(self):
        return f"CobbDouglasExchange(alphas={self.alphas}, endowments={self.endowments})"

    def price(self) -> float:
        """Equilibrium p1 with p2 = 1: clear market 1 only (Walras' law does the rest).

        sum_i alpha_i (p1 e1_i + e2_i) = p1 E1  =>  p1 = sum_i alpha_i e2_i / sum_i (1 - alpha_i) e1_i
        """
        num = sum(a * e[1] for a, e in zip(self.alphas, self.endowments))
        den = sum((1 - a) * e[0] for a, e in zip(self.alphas, self.endowments))
        return num / den

    def contract_curve(self, x1_1):
        """Consumer 1's good-2 amount on the contract curve, given consumer 1's good-1 amount.

        MRS^1 = MRS^2 with MRS_i = k_i x2/x1 and k_i = alpha_i / (1 - alpha_i).
        """
        k1, k2 = (a / (1 - a) for a in self.alphas)
        E1, E2 = self.totals
        x = np.asarray(x1_1, dtype=float)
        return k2 * x * E2 / (k1 * (E1 - x) + k2 * x)

    def core_interval(self):
        """Range of consumer 1's good-1 amount along the contract curve where both beat their endowment."""
        E1, E2 = self.totals
        u1, u2 = self.consumers
        (e11, e12), (e21, e22) = self.endowments
        g1 = lambda a: u1.utility(a, self.contract_curve(a)) - u1.utility(e11, e12)
        g2 = lambda a: u2.utility(E1 - a, E2 - self.contract_curve(a)) - u2.utility(e21, e22)
        eps = 1e-9 * E1
        lo = brentq(g1, eps, E1 - eps) if g1(eps) < 0 < g1(E1 - eps) else eps
        hi = brentq(g2, eps, E1 - eps) if g2(eps) > 0 > g2(E1 - eps) else E1 - eps
        return lo, hi


@dataclass
class CompetitiveIndustry:
    """Identical firms with cost c(y) = F + k y^2 facing linear demand Q(p) = d0 - d1 p (J&R 4.1).

    Short run: n firms, F sunk. Long run: free entry drives price to minimum average cost.
    """

    F: float = 16.0
    k: float = 1.0
    d0: float = 200.0
    d1: float = 5.0

    def firm_supply(self, p):
        """p = MC = 2 k y."""
        return np.maximum(p, 0.0) / (2 * self.k)

    def demand(self, p):
        return np.maximum(self.d0 - self.d1 * np.asarray(p, dtype=float), 0.0)

    def sr_price(self, n):
        """n p / (2k) = d0 - d1 p."""
        return self.d0 / (self.d1 + n / (2 * self.k))

    def sr_profit_per_firm(self, n):
        p = self.sr_price(n)
        y = self.firm_supply(p)
        return p * y - self.F - self.k * y**2

    def lr_price(self):
        """Minimum of AC = F/y + k y, reached at y = sqrt(F/k)."""
        return 2 * np.sqrt(self.F * self.k)

    def lr_firm_output(self):
        return np.sqrt(self.F / self.k)

    def lr_firms(self):
        """Number of firms that makes profit zero (can be fractional in the textbook model)."""
        return float(self.demand(self.lr_price()) / self.lr_firm_output())
