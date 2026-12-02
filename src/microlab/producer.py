"""Producer theory: Cobb-Douglas technology y = A x1^a x2^b (Jehle & Reny, Chapter 3).

Input prices w = (w1, w2), output price p. Long run: both inputs free. Short run: x2 fixed at x2bar.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class CobbDouglasTech:
    a: float = 0.3
    b: float = 0.5
    A: float = 1.0

    def __post_init__(self):
        if self.a <= 0 or self.b <= 0 or self.A <= 0:
            raise ValueError("a, b and A must be positive")

    # --- technology ---------------------------------------------------------------
    def output(self, x1, x2):
        return self.A * np.maximum(x1, 0.0) ** self.a * np.maximum(x2, 0.0) ** self.b

    @property
    def returns_to_scale(self) -> float:
        """Degree of homogeneity a + b: > 1 increasing, = 1 constant, < 1 decreasing."""
        return self.a + self.b

    def rts_label(self) -> str:
        s = self.returns_to_scale
        if np.isclose(s, 1.0):
            return "constant returns to scale"
        return "increasing returns to scale" if s > 1 else "decreasing returns to scale"

    def mrts(self, x1, x2):
        """Marginal rate of technical substitution MP1/MP2."""
        return (self.a / self.b) * (x2 / x1)

    def x2_on_isoquant(self, y, x1):
        return (y / (self.A * np.asarray(x1, dtype=float) ** self.a)) ** (1.0 / self.b)

    # --- long-run cost (J&R 3.3) ----------------------------------------------------
    def _k(self, w1, w2):
        s = self.a + self.b
        return (self.a / (s * w1)) ** self.a * (self.b / (s * w2)) ** self.b

    def cost(self, w1, w2, y):
        """c(w, y): each input gets its exponent's share of total cost."""
        return (y / (self.A * self._k(w1, w2))) ** (1.0 / (self.a + self.b))

    def conditional_demands(self, w1, w2, y):
        c = self.cost(w1, w2, y)
        s = self.a + self.b
        return self.a * c / (s * w1), self.b * c / (s * w2)

    def average_cost(self, w1, w2, y):
        return self.cost(w1, w2, y) / y

    def marginal_cost(self, w1, w2, y):
        return self.cost(w1, w2, y) / ((self.a + self.b) * y)

    # --- short-run cost (x2 fixed) -----------------------------------------------------
    def sr_input(self, y, x2bar):
        """With x2 fixed, the technology alone fixes x1: no optimisation."""
        return (y / (self.A * x2bar**self.b)) ** (1.0 / self.a)

    def sr_cost(self, w1, w2, y, x2bar):
        return w1 * self.sr_input(y, x2bar) + w2 * x2bar

    def sr_marginal_cost(self, w1, w2, y, x2bar):
        return w1 * self.sr_input(y, x2bar) / (self.a * y)

    # --- profit (J&R 3.5) -----------------------------------------------------------------
    def has_profit_max(self) -> bool:
        return self.a + self.b < 1

    def supply(self, p, w1, w2):
        """Long-run output supply y(p, w). Needs decreasing returns (a + b < 1)."""
        if not self.has_profit_max():
            raise ValueError("No interior profit maximum unless a + b < 1")
        base = self.A * (self.a * p / w1) ** self.a * (self.b * p / w2) ** self.b
        return base ** (1.0 / (1.0 - self.a - self.b))

    def input_demands(self, p, w1, w2):
        y = self.supply(p, w1, w2)
        return self.a * p * y / w1, self.b * p * y / w2

    def profit(self, p, w1, w2):
        """pi(p, w) = (1 - a - b) p y(p, w)."""
        return (1.0 - self.a - self.b) * p * self.supply(p, w1, w2)

    def sr_supply(self, p, w1, x2bar):
        base = self.A * (self.a * p / w1) ** self.a * x2bar**self.b
        return base ** (1.0 / (1.0 - self.a))

    def sr_profit(self, p, w1, w2, x2bar):
        return (1.0 - self.a) * p * self.sr_supply(p, w1, x2bar) - w2 * x2bar
