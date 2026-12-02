"""Consumer theory: preference families with closed-form demands, indirect utility and expenditure.

Notation follows Jehle & Reny (3rd ed.), Chapter 1: prices p = (p1, p2), income y,
Marshallian demand x(p, y), indirect utility v(p, y), expenditure e(p, u), Hicksian demand x^h(p, u).

Every family implements the same five functions, so the apps, figures, notebooks and tests
can treat them alike. The closed forms are checked against the theorems in ``microlab.checks``
and against brute-force numerical optimisation in ``tests/``.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


class Preferences:
    """Common interface. Subclasses implement the closed forms."""

    name = "preferences"

    def utility(self, x1, x2):
        raise NotImplementedError

    def marshallian(self, p1, p2, y):
        raise NotImplementedError

    def indirect(self, p1, p2, y):
        x1, x2 = self.marshallian(p1, p2, y)
        return self.utility(x1, x2)

    def expenditure(self, p1, p2, u):
        raise NotImplementedError

    def hicksian(self, p1, p2, u):
        raise NotImplementedError

    def mrs(self, x1, x2, h=1e-6):
        """Marginal rate of substitution MU1/MU2 (numerical by default)."""
        mu1 = (self.utility(x1 + h, x2) - self.utility(x1 - h, x2)) / (2 * h)
        mu2 = (self.utility(x1, x2 + h) - self.utility(x1, x2 - h)) / (2 * h)
        return mu1 / mu2

    def x2_on_indifference(self, u, x1):
        """x2 such that u(x1, x2) = u (used to draw indifference curves)."""
        raise NotImplementedError

    def latex(self) -> str:
        return self.name


@dataclass
class CobbDouglas(Preferences):
    """u = x1^a * x2^b. Spending shares a/(a+b) and b/(a+b) (J&R Example 1.1-style)."""

    a: float = 0.5
    b: float | None = None
    name = "Cobb-Douglas"

    def __post_init__(self):
        if self.b is None:
            self.b = 1.0 - self.a
        if self.a <= 0 or self.b <= 0:
            raise ValueError("Cobb-Douglas exponents must be positive")

    @property
    def share1(self):
        return self.a / (self.a + self.b)

    def utility(self, x1, x2):
        x1 = np.maximum(x1, 0.0)
        x2 = np.maximum(x2, 0.0)
        return x1**self.a * x2**self.b

    def marshallian(self, p1, p2, y):
        s = self.share1
        return s * y / p1, (1 - s) * y / p2

    def _k(self, p1, p2):
        s = self.share1
        return (s / p1) ** self.a * ((1 - s) / p2) ** self.b

    def indirect(self, p1, p2, y):
        return self._k(p1, p2) * y ** (self.a + self.b)

    def expenditure(self, p1, p2, u):
        return (u / self._k(p1, p2)) ** (1.0 / (self.a + self.b))

    def hicksian(self, p1, p2, u):
        return self.marshallian(p1, p2, self.expenditure(p1, p2, u))

    def mrs(self, x1, x2, h=None):
        return (self.a / self.b) * (x2 / x1)

    def x2_on_indifference(self, u, x1):
        return (u / x1**self.a) ** (1.0 / self.b)

    def latex(self):
        return rf"u = x_1^{{{self.a:.2g}}}\,x_2^{{{self.b:.2g}}}"


@dataclass
class CES(Preferences):
    """u = (a x1^rho + b x2^rho)^(1/rho), rho < 1, rho != 0. Elasticity of substitution 1/(1-rho)."""

    rho: float = 0.5
    a: float = 1.0
    b: float = 1.0
    name = "CES"

    def __post_init__(self):
        if self.rho >= 1 or abs(self.rho) < 1e-9:
            raise ValueError("CES needs rho < 1 and rho != 0 (rho -> 0 is Cobb-Douglas)")

    @property
    def sigma(self):
        return 1.0 / (1.0 - self.rho)

    def utility(self, x1, x2):
        x1 = np.asarray(x1, dtype=float)
        x2 = np.asarray(x2, dtype=float)
        with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
            inner = self.a * x1**self.rho + self.b * x2**self.rho
            out = inner ** (1.0 / self.rho)
        if self.rho < 0:
            out = np.where((x1 <= 0) | (x2 <= 0), 0.0, out)
        return out

    def _d(self, p1, p2):
        s = self.sigma
        return self.a**s * p1 ** (1 - s) + self.b**s * p2 ** (1 - s)

    def price_index(self, p1, p2):
        """P(p) such that e(p, u) = u * P(p) and v(p, y) = y / P(p)."""
        return self._d(p1, p2) ** (1.0 / (1.0 - self.sigma))

    def marshallian(self, p1, p2, y):
        s = self.sigma
        d = self._d(p1, p2)
        return y * self.a**s * p1 ** (-s) / d, y * self.b**s * p2 ** (-s) / d

    def indirect(self, p1, p2, y):
        return y / self.price_index(p1, p2)

    def expenditure(self, p1, p2, u):
        return u * self.price_index(p1, p2)

    def hicksian(self, p1, p2, u):
        return self.marshallian(p1, p2, self.expenditure(p1, p2, u))

    def mrs(self, x1, x2, h=None):
        return (self.a / self.b) * (x1 / x2) ** (self.rho - 1)

    def x2_on_indifference(self, u, x1):
        with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
            rest = u**self.rho - self.a * x1**self.rho
            x2 = (rest / self.b) ** (1.0 / self.rho)
        # Outside the curve's domain (rest <= 0) the curve does not exist.
        return np.where(rest > 0, x2, np.nan)

    def latex(self):
        wa = "" if np.isclose(self.a, 1) else f"{self.a:.2g}" + r"\,"
        wb = "" if np.isclose(self.b, 1) else f"{self.b:.2g}" + r"\,"
        return rf"u = \left({wa}x_1^{{{self.rho:.2g}}} + {wb}x_2^{{{self.rho:.2g}}}\right)^{{1/({self.rho:.2g})}}"


@dataclass
class PerfectSubstitutes(Preferences):
    """u = a x1 + b x2. Buy only the good with the higher utility per dollar."""

    a: float = 1.0
    b: float = 1.0
    name = "Perfect substitutes"

    def utility(self, x1, x2):
        return self.a * np.asarray(x1) + self.b * np.asarray(x2)

    def marshallian(self, p1, p2, y):
        r1, r2 = self.a / p1, self.b / p2
        if np.isclose(r1, r2):
            # Any split is optimal; report the even split of spending.
            return 0.5 * y / p1, 0.5 * y / p2
        return (y / p1, 0.0) if r1 > r2 else (0.0, y / p2)

    def indirect(self, p1, p2, y):
        return y * max(self.a / p1, self.b / p2)

    def expenditure(self, p1, p2, u):
        return u / max(self.a / p1, self.b / p2)

    def hicksian(self, p1, p2, u):
        return self.marshallian(p1, p2, self.expenditure(p1, p2, u))

    def mrs(self, x1, x2, h=None):
        return self.a / self.b + 0 * np.asarray(x1, dtype=float)

    def x2_on_indifference(self, u, x1):
        x2 = (u - self.a * np.asarray(x1, dtype=float)) / self.b
        return np.where(x2 >= 0, x2, np.nan)

    def latex(self):
        return rf"u = {self.a:.2g}\,x_1 + {self.b:.2g}\,x_2"


@dataclass
class Leontief(Preferences):
    """u = min(a x1, b x2). Always consume at the kink a x1 = b x2."""

    a: float = 1.0
    b: float = 1.0
    name = "Perfect complements (Leontief)"

    def utility(self, x1, x2):
        return np.minimum(self.a * np.asarray(x1), self.b * np.asarray(x2))

    def _unit_cost(self, p1, p2):
        return p1 / self.a + p2 / self.b

    def marshallian(self, p1, p2, y):
        u = y / self._unit_cost(p1, p2)
        return u / self.a, u / self.b

    def indirect(self, p1, p2, y):
        return y / self._unit_cost(p1, p2)

    def expenditure(self, p1, p2, u):
        return u * self._unit_cost(p1, p2)

    def hicksian(self, p1, p2, u):
        return u / self.a, u / self.b

    def mrs(self, x1, x2, h=None):
        return np.nan * np.asarray(x1, dtype=float)

    def latex(self):
        return rf"u = \min\{{{self.a:.2g}\,x_1,\ {self.b:.2g}\,x_2\}}"


@dataclass
class QuasiLinear(Preferences):
    """u = a ln(x1) + x2. No income effect on good 1 at interior solutions (J&R Ch. 4 uses this)."""

    a: float = 1.0
    name = "Quasi-linear"

    def utility(self, x1, x2):
        with np.errstate(divide="ignore"):
            return self.a * np.log(np.asarray(x1, dtype=float)) + np.asarray(x2)

    def marshallian(self, p1, p2, y):
        x1 = self.a * p2 / p1
        if p1 * x1 <= y:
            return x1, (y - p1 * x1) / p2
        return y / p1, 0.0  # corner: income too low for the interior solution

    def hicksian(self, p1, p2, u):
        x1 = self.a * p2 / p1
        x2 = u - self.a * np.log(x1)
        if x2 >= 0:
            return x1, x2
        return float(np.exp(u / self.a)), 0.0

    def expenditure(self, p1, p2, u):
        x1, x2 = self.hicksian(p1, p2, u)
        return p1 * x1 + p2 * x2

    def mrs(self, x1, x2, h=None):
        return self.a / np.asarray(x1, dtype=float)

    def x2_on_indifference(self, u, x1):
        x2 = u - self.a * np.log(np.asarray(x1, dtype=float))
        return np.where(x2 >= 0, x2, np.nan)

    def latex(self):
        return rf"u = {self.a:.2g}\ln x_1 + x_2"


FAMILIES = {
    "Cobb-Douglas": CobbDouglas,
    "CES": CES,
    "Perfect substitutes": PerfectSubstitutes,
    "Perfect complements": Leontief,
    "Quasi-linear": QuasiLinear,
}


def make_preferences(family: str, a: float = 0.5, b: float = 0.5, rho: float = 0.5) -> Preferences:
    """Build a preference object from app inputs (a, b are weights or exponents; rho only for CES)."""
    if family == "Cobb-Douglas":
        return CobbDouglas(a, b)
    if family == "CES":
        rho = rho if abs(rho) > 1e-3 else 1e-3
        return CES(rho, a, b)
    if family == "Perfect substitutes":
        return PerfectSubstitutes(a, b)
    if family == "Perfect complements":
        return Leontief(a, b)
    if family == "Quasi-linear":
        return QuasiLinear(a)
    raise ValueError(f"unknown family {family!r}")


def slutsky_decomposition(prefs: Preferences, p1_old, p1_new, p2, y):
    """Split the effect of a change in p1 on x1 into substitution and income effects.

    Hicksian (compensated) bundle: same utility as before, new prices.
    Returns a dict with the three bundles and the two effects on good 1.
    """
    x_old = prefs.marshallian(p1_old, p2, y)
    u_old = prefs.utility(*x_old)
    x_comp = prefs.hicksian(p1_new, p2, u_old)
    x_new = prefs.marshallian(p1_new, p2, y)
    return {
        "x_old": x_old,
        "x_comp": x_comp,
        "x_new": x_new,
        "u_old": float(u_old),
        "u_new": float(prefs.utility(*x_new)),
        "substitution": float(x_comp[0] - x_old[0]),
        "income": float(x_new[0] - x_comp[0]),
        "total": float(x_new[0] - x_old[0]),
        "compensating_income": float(prefs.expenditure(p1_new, p2, u_old)),
    }


def revealed_preference_check(p_a, x_a, p_b, x_b):
    """Weak Axiom of Revealed Preference for two observations (J&R 2.3).

    Bundle A is revealed preferred to B if B was affordable when A was chosen: p_a . x_b <= p_a . x_a.
    WARP fails if each is revealed preferred to the other (and they differ).
    """
    p_a, x_a, p_b, x_b = map(np.asarray, (p_a, x_a, p_b, x_b))
    a_over_b = p_a @ x_b <= p_a @ x_a + 1e-12
    b_over_a = p_b @ x_a <= p_b @ x_b + 1e-12
    same = np.allclose(x_a, x_b)
    return {
        "A revealed preferred to B": bool(a_over_b and not same),
        "B revealed preferred to A": bool(b_over_a and not same),
        "WARP holds": bool(same or not (a_over_b and b_over_a)),
        "cost of B at A's prices": float(p_a @ x_b),
        "cost of A at A's prices": float(p_a @ x_a),
        "cost of A at B's prices": float(p_b @ x_a),
        "cost of B at B's prices": float(p_b @ x_b),
    }
