"""Choice under uncertainty: expected utility, certainty equivalent, risk premium (Jehle & Reny 2.4)."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class CRRA:
    """u(w) = w^(1-g)/(1-g), and ln(w) when g = 1. Relative risk aversion is the constant g."""

    g: float = 1.0
    name = "CRRA"

    def u(self, w):
        w = np.asarray(w, dtype=float)
        if np.isclose(self.g, 1.0):
            return np.log(w)
        return w ** (1 - self.g) / (1 - self.g)

    def u_inv(self, v):
        v = np.asarray(v, dtype=float)
        if np.isclose(self.g, 1.0):
            return np.exp(v)
        return ((1 - self.g) * v) ** (1.0 / (1 - self.g))

    def absolute_risk_aversion(self, w):
        return self.g / np.asarray(w, dtype=float)

    def relative_risk_aversion(self, w):
        return self.g + 0 * np.asarray(w, dtype=float)


@dataclass
class CARA:
    """u(w) = -exp(-r w). Absolute risk aversion is the constant r."""

    r: float = 0.05
    name = "CARA"

    def u(self, w):
        return -np.exp(-self.r * np.asarray(w, dtype=float))

    def u_inv(self, v):
        return -np.log(-np.asarray(v, dtype=float)) / self.r

    def absolute_risk_aversion(self, w):
        return self.r + 0 * np.asarray(w, dtype=float)

    def relative_risk_aversion(self, w):
        return self.r * np.asarray(w, dtype=float)


def lottery_summary(util, outcomes, probs):
    """Expected value, expected utility, certainty equivalent and risk premium of a lottery."""
    outcomes = np.asarray(outcomes, dtype=float)
    probs = np.asarray(probs, dtype=float)
    if not np.isclose(probs.sum(), 1.0) or np.any(probs < 0):
        raise ValueError("probabilities must be non-negative and sum to 1")
    ev = float(probs @ outcomes)
    eu = float(probs @ util.u(outcomes))
    ce = float(util.u_inv(eu))
    return {"expected value": ev, "expected utility": eu, "certainty equivalent": ce, "risk premium": ev - ce}
