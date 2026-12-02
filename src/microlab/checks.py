"""Theorems as numerical checks. "AI drafts, theory verifies."

Each function returns (lhs, rhs) or a dict, computed by finite differences on the closed forms,
so a wrong formula anywhere in the package shows up as a mismatch.
"""

from __future__ import annotations

import numpy as np

from .consumer import Preferences
from .producer import CobbDouglasTech


def _d(f, x, h=None):
    h = h or 1e-5 * max(1.0, abs(x))
    return (f(x + h) - f(x - h)) / (2 * h)


# --- consumer ------------------------------------------------------------------------------
def roy(prefs: Preferences, p1, p2, y):
    """Roy's identity: x1(p, y) = -(dv/dp1) / (dv/dy)."""
    dv_dp1 = _d(lambda q: prefs.indirect(q, p2, y), p1)
    dv_dy = _d(lambda m: prefs.indirect(p1, p2, m), y)
    return prefs.marshallian(p1, p2, y)[0], -dv_dp1 / dv_dy


def shephard(prefs: Preferences, p1, p2, u):
    """Shephard's lemma: x1^h(p, u) = de/dp1."""
    return prefs.hicksian(p1, p2, u)[0], _d(lambda q: prefs.expenditure(q, p2, u), p1)


def duality(prefs: Preferences, p1, p2, y):
    """e(p, v(p, y)) = y  and  v(p, e(p, u)) = u."""
    u = prefs.indirect(p1, p2, y)
    return y, prefs.expenditure(p1, p2, u)


def slutsky(prefs: Preferences, p1, p2, y):
    """Slutsky equation: dx1/dp1 = dx1^h/dp1 - x1 dx1/dy, with the Hicksian at u = v(p, y)."""
    u = prefs.indirect(p1, p2, y)
    x1 = prefs.marshallian(p1, p2, y)[0]
    total = _d(lambda q: prefs.marshallian(q, p2, y)[0], p1)
    subst = _d(lambda q: prefs.hicksian(q, p2, u)[0], p1)
    income = _d(lambda m: prefs.marshallian(p1, p2, m)[0], y)
    return total, subst - x1 * income


def slutsky_matrix(prefs: Preferences, p1, p2, y):
    """2x2 substitution matrix s_ij = dx_i^h/dp_j: symmetric and negative semidefinite (J&R Thm 1.15)."""
    u = prefs.indirect(p1, p2, y)
    s = np.empty((2, 2))
    s[0, 0] = _d(lambda q: prefs.hicksian(q, p2, u)[0], p1)
    s[0, 1] = _d(lambda q: prefs.hicksian(p1, q, u)[0], p2)
    s[1, 0] = _d(lambda q: prefs.hicksian(q, p2, u)[1], p1)
    s[1, 1] = _d(lambda q: prefs.hicksian(p1, q, u)[1], p2)
    return s


def budget_balance(prefs: Preferences, p1, p2, y):
    x1, x2 = prefs.marshallian(p1, p2, y)
    return y, p1 * x1 + p2 * x2


def homogeneity(prefs: Preferences, p1, p2, y, t=3.0):
    """Marshallian demand is homogeneous of degree zero in (p, y)."""
    return prefs.marshallian(p1, p2, y), prefs.marshallian(t * p1, t * p2, t * y)


def consumer_report(prefs: Preferences, p1, p2, y):
    """All the consumer checks at one point, as rows (name, lhs, rhs, ok)."""
    u = prefs.indirect(p1, p2, y)
    rows = []
    for name, (lhs, rhs) in [
        ("Budget balancedness: y = p·x", budget_balance(prefs, p1, p2, y)),
        ("Duality: e(p, v(p, y)) = y", duality(prefs, p1, p2, y)),
        ("Roy's identity: x₁ = −v_p₁ / v_y", roy(prefs, p1, p2, y)),
        ("Shephard's lemma: x₁ʰ = ∂e/∂p₁", shephard(prefs, p1, p2, u)),
        ("Slutsky: ∂x₁/∂p₁ = ∂x₁ʰ/∂p₁ − x₁ ∂x₁/∂y", slutsky(prefs, p1, p2, y)),
    ]:
        lhs, rhs = float(np.squeeze(lhs)), float(np.squeeze(rhs))
        rows.append((name, lhs, rhs, bool(np.isclose(lhs, rhs, rtol=1e-4, atol=1e-6))))
    return rows


# --- producer ------------------------------------------------------------------------------
def shephard_cost(tech: CobbDouglasTech, w1, w2, y):
    """dc/dw1 = conditional demand x1(w, y)."""
    return tech.conditional_demands(w1, w2, y)[0], _d(lambda q: tech.cost(q, w2, y), w1)


def hotelling(tech: CobbDouglasTech, p, w1, w2):
    """dpi/dp = y(p, w)  and  -dpi/dw1 = x1(p, w)."""
    y = tech.supply(p, w1, w2)
    x1 = tech.input_demands(p, w1, w2)[0]
    return (y, _d(lambda q: tech.profit(q, w1, w2), p)), (x1, -_d(lambda q: tech.profit(p, q, w2), w1))


def envelope_cost(tech: CobbDouglasTech, w1, w2, y):
    """Long-run cost equals short-run cost when x2 is fixed at its long-run optimum (and is below otherwise)."""
    x2_star = tech.conditional_demands(w1, w2, y)[1]
    return tech.cost(w1, w2, y), tech.sr_cost(w1, w2, y, x2_star)


def producer_report(tech: CobbDouglasTech, p, w1, w2, y):
    rows = []
    pairs = [
        ("Shephard's lemma (cost): ∂c/∂w₁ = x₁(w, y)", shephard_cost(tech, w1, w2, y)),
        ("Envelope: c(w, y) = c_SR(w, y; x₂*)", envelope_cost(tech, w1, w2, y)),
    ]
    if tech.has_profit_max():
        (y_, dpi), (x1, dpw) = hotelling(tech, p, w1, w2)
        pairs += [("Hotelling: ∂π/∂p = y(p, w)", (y_, dpi)), ("Hotelling: −∂π/∂w₁ = x₁(p, w)", (x1, dpw))]
    for name, (lhs, rhs) in pairs:
        lhs, rhs = float(lhs), float(rhs)
        rows.append((name, lhs, rhs, bool(np.isclose(lhs, rhs, rtol=1e-4, atol=1e-6))))
    return rows
