"""Matplotlib figures shared by the apps, the static figures in the lessons, and the notebooks.

Each function draws on a fresh figure (or on axes you pass) and returns the figure.
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from .consumer import CobbDouglas, Leontief, Preferences, slutsky_decomposition
from .equilibrium import CobbDouglasExchange, CompetitiveIndustry, ExchangeEconomy
from .producer import CobbDouglasTech

INK = "#211a1a"
MUTED = "#625856"
GRID = "#e6dcd9"
ACCENT = "#8d1216"  # portfolio palette red
ORANGE = "#d9861f"
GREEN = "#2f7d6d"
PURPLE = "#4f5d75"
RED = "#dc2626"
FILL = "#f6e3df"

plt.rcParams.update(
    {
        "figure.dpi": 110,
        "savefig.dpi": 160,
        "font.size": 10,
        "axes.edgecolor": MUTED,
        "axes.labelcolor": INK,
        "axes.titleweight": "bold",
        "axes.titlesize": 11,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.color": GRID,
        "grid.linewidth": 0.6,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "legend.frameon": False,
        "legend.fontsize": 9,
    }
)


def _fig(ax=None, ncols=1, size=(6.2, 4.6)):
    if ax is not None:
        return ax.figure, ax
    fig, axes = plt.subplots(1, ncols, figsize=size, constrained_layout=True)
    return fig, axes


def _pt(ax, x, y, color, label=None, size=46, zorder=5):
    ax.scatter([x], [y], s=size, color=color, zorder=zorder, edgecolor="white", linewidth=1.2, label=label)


def draw_indifference(ax, prefs: Preferences, u, xmax, ymax, color=ACCENT, lw=1.8, ls="-", label=None, origin=None):
    """Draw the indifference curve u(x) = u. With origin=(E1, E2) it is drawn for consumer 2 of an Edgeworth box."""
    if isinstance(prefs, Leontief):
        kx, ky = u / prefs.a, u / prefs.b
        xs = np.array([kx, kx, xmax * 1.5])
        ys = np.array([ymax * 1.5, ky, ky])
    else:
        xs = np.linspace(xmax * 1e-3, xmax * 1.5, 600)
        ys = prefs.x2_on_indifference(u, xs)
    if origin is not None:
        xs, ys = origin[0] - xs, origin[1] - ys
    ax.plot(xs, ys, color=color, lw=lw, ls=ls, label=label)


# ------------------------------------------------------------------------------------------
# Lesson 0: math toolkit
# ------------------------------------------------------------------------------------------
def plot_segment_test(a=0.6, b=0.6, xa=(1.0, 4.0), xb=(4.0, 1.0)):
    """Walk along the segment from xb to xa: concave needs f above the chord, quasi-concave only above the min."""
    f = CobbDouglas(a, b)
    t = np.linspace(0, 1, 200)
    xa, xb = np.asarray(xa), np.asarray(xb)
    pts = np.outer(t, xa) + np.outer(1 - t, xb)
    vals = f.utility(pts[:, 0], pts[:, 1])
    fa, fb = f.utility(*xa), f.utility(*xb)
    chord = t * fa + (1 - t) * fb
    low = np.full_like(t, min(fa, fb))
    fig, ax = _fig()
    ax.fill_between(t, low, vals, where=vals >= low, color=FILL, alpha=0.7, lw=0)
    ax.plot(t, vals, color=ACCENT, lw=2.2, label=r"$f(t\,x^a+(1-t)\,x^b)$")
    ax.plot(t, chord, color=ORANGE, lw=1.6, ls="--", label=r"chord $t f(x^a)+(1-t) f(x^b)$")
    ax.plot(t, low, color=PURPLE, lw=1.6, ls=":", label=r"$\min\{f(x^a), f(x^b)\}$")
    concave = bool(np.all(vals >= chord - 1e-9))
    quasi = bool(np.all(vals >= low - 1e-9))
    ax.set_xlabel("t (0 = bundle b, 1 = bundle a)")
    ax.set_ylabel("value")
    ax.set_title(
        f"f = x1^{a:.2g} x2^{b:.2g}:  above chord: {'yes' if concave else 'NO'}  ·  above min: {'yes' if quasi else 'NO'}"
    )
    ax.legend(loc="lower center")
    return fig


# ------------------------------------------------------------------------------------------
# Consumer theory
# ------------------------------------------------------------------------------------------
def plot_indifference_map(prefs: Preferences, n=6, xmax=10.0):
    fig, ax = _fig(size=(5.6, 5.0))
    levels = np.linspace(0.15, 0.85, n)
    ref = prefs.utility(levels * xmax, levels * xmax)
    cmap = plt.get_cmap("Reds")
    for i, u in enumerate(np.atleast_1d(ref)):
        draw_indifference(ax, prefs, u, xmax, xmax, color=cmap(0.35 + 0.6 * i / max(n - 1, 1)))
    ax.plot([0, xmax], [0, xmax], color=GRID, lw=1, ls="--")
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, xmax)
    ax.set_xlabel("$x_1$")
    ax.set_ylabel("$x_2$")
    ax.set_title(f"{prefs.name}:  ${prefs.latex()}$")
    # No forced aspect: Shiny may first render into a zero-width box, which collapses an equal-aspect axes.
    return fig


def plot_consumer_choice(prefs: Preferences, p1=1.0, p2=1.0, y=10.0):
    x1, x2 = prefs.marshallian(p1, p2, y)
    u = prefs.utility(x1, x2)
    xmax, ymax = 1.15 * y / p1, 1.15 * y / p2
    fig, ax = _fig(size=(6.0, 4.8))
    ax.fill_between([0, y / p1], [y / p2, 0], color=FILL, alpha=0.8, lw=0, label="budget set")
    ax.plot([0, y / p1], [y / p2, 0], color=INK, lw=1.6, label=f"budget: {p1:.2g}·x1 + {p2:.2g}·x2 = {y:.3g}")
    for scale, alpha in [(0.6, 0.35), (1.35, 0.35)]:
        draw_indifference(ax, prefs, u * scale, xmax, ymax, color=ACCENT, lw=1.1, ls="--")
        ax.lines[-1].set_alpha(alpha)
    draw_indifference(ax, prefs, u, xmax, ymax, color=ACCENT, lw=2.2, label=f"indifference curve, u = {float(u):.3g}")
    _pt(ax, x1, x2, ORANGE, label=f"x* = ({float(x1):.3g}, {float(x2):.3g})", size=70)
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.set_xlabel("$x_1$")
    ax.set_ylabel("$x_2$")
    ax.set_title("Utility maximisation: best affordable bundle")
    ax.legend(loc="upper right")
    return fig


def plot_demand_curves(prefs: Preferences, p1=1.0, p2=1.0, y=10.0):
    """Left: Marshallian vs Hicksian demand for good 1. Right: e(p, u) in p1, tangent slope = Hicksian (Shephard)."""
    u = prefs.indirect(p1, p2, y)
    grid = np.linspace(0.25 * p1, 3.0 * p1, 200)
    xm = np.array([prefs.marshallian(q, p2, y)[0] for q in grid])
    xh = np.array([prefs.hicksian(q, p2, u)[0] for q in grid])
    ee = np.array([prefs.expenditure(q, p2, u) for q in grid])
    x1 = prefs.marshallian(p1, p2, y)[0]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.2), constrained_layout=True)
    a1.plot(xm, grid, color=ACCENT, lw=2.2, label="Marshallian $x_1(p, y)$  (income fixed)")
    a1.plot(xh, grid, color=ORANGE, lw=2.2, ls="--", label="Hicksian $x_1^h(p, u)$  (utility fixed)")
    _pt(a1, x1, p1, INK, size=60)
    a1.set_xlabel("quantity of good 1")
    a1.set_ylabel("$p_1$")
    a1.set_title("Two demand curves through the same point")
    a1.legend(loc="upper right")
    a2.plot(grid, ee, color=PURPLE, lw=2.2, label=f"$e(p_1, p_2, u)$ with u = {float(u):.3g}")
    slope = prefs.hicksian(p1, p2, u)[0]
    span = np.linspace(0.55 * p1, 1.6 * p1, 2)
    a2.plot(span, y + slope * (span - p1), color=ORANGE, lw=1.4, ls="--", label=f"tangent, slope = $x_1^h$ = {float(slope):.3g}")
    _pt(a2, p1, y, INK, size=60)
    a2.set_xlabel("$p_1$")
    a2.set_ylabel("minimum spending")
    a2.set_title("Shephard's lemma: slope of e = Hicksian demand")
    a2.legend(loc="lower right")
    return fig


def plot_slutsky(prefs: Preferences, p1_old=1.0, p1_new=2.0, p2=1.0, y=10.0):
    d = slutsky_decomposition(prefs, p1_old, p1_new, p2, y)
    (xa, ya), (xc, yc), (xn, yn) = d["x_old"], d["x_comp"], d["x_new"]
    m = d["compensating_income"]
    xmax = 1.1 * max(y / min(p1_old, p1_new), m / p1_new)
    ymax = 1.1 * max(y, m) / p2
    fig, ax = _fig(size=(6.4, 5.0))
    ax.plot([0, y / p1_old], [y / p2, 0], color=MUTED, lw=1.4, label=f"old budget (p1 = {p1_old:.2g})")
    ax.plot([0, y / p1_new], [y / p2, 0], color=INK, lw=1.8, label=f"new budget (p1 = {p1_new:.2g})")
    ax.plot([0, m / p1_new], [m / p2, 0], color=ORANGE, lw=1.4, ls="--", label=f"compensated budget, income {m:.3g}")
    draw_indifference(ax, prefs, d["u_old"], xmax, ymax, color=ACCENT, lw=2.0, label="old utility")
    draw_indifference(ax, prefs, d["u_new"], xmax, ymax, color=ACCENT, lw=1.4, ls=":", label="new utility")
    _pt(ax, xa, ya, MUTED, label="A: before")
    _pt(ax, xc, yc, ORANGE, label="B: compensated (Hicksian)")
    _pt(ax, xn, yn, INK, label="C: after (Marshallian)")
    yb = -0.06 * ymax
    ax.annotate("", xy=(xc, yb), xytext=(xa, yb), arrowprops=dict(arrowstyle="->", color=ORANGE, lw=2), annotation_clip=False)
    ax.annotate("", xy=(xn, 2 * yb), xytext=(xc, 2 * yb), arrowprops=dict(arrowstyle="->", color=PURPLE, lw=2), annotation_clip=False)
    ax.text(xa, yb, f" substitution {d['substitution']:+.3g}", color=ORANGE, va="center", fontsize=8.5)
    ax.text(xc, 2 * yb, f" income {d['income']:+.3g}", color=PURPLE, va="center", fontsize=8.5)
    ax.set_xlim(0, xmax)
    ax.set_ylim(2.6 * yb, ymax)
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.set_xlabel("$x_1$")
    ax.set_ylabel("$x_2$")
    ax.set_title(f"Slutsky: total {d['total']:+.3g} = substitution {d['substitution']:+.3g} + income {d['income']:+.3g}")
    ax.legend(loc="upper right", fontsize=8)
    return fig


def plot_warp(p_a=(1.0, 2.0), x_a=(6.0, 2.0), p_b=(2.0, 1.0), x_b=(2.0, 6.0)):
    from .consumer import revealed_preference_check

    r = revealed_preference_check(p_a, x_a, p_b, x_b)
    ma, mb = np.dot(p_a, x_a), np.dot(p_b, x_b)
    fig, ax = _fig(size=(5.8, 5.0))
    for p, m, c, lab in [(p_a, ma, ACCENT, "A"), (p_b, mb, ORANGE, "B")]:
        ax.plot([0, m / p[0]], [m / p[1], 0], color=c, lw=1.8, label=f"budget when {lab} was chosen")
        ax.fill_between([0, m / p[0]], [m / p[1], 0], color=c, alpha=0.08, lw=0)
    _pt(ax, *x_a, ACCENT, label="A", size=70)
    _pt(ax, *x_b, ORANGE, label="B", size=70)
    lim = 1.1 * max(ma / p_a[0], mb / p_b[0], ma / p_a[1], mb / p_b[1])
    ax.set_xlim(0, lim)
    ax.set_ylim(0, lim)
    ax.set_xlabel("$x_1$")
    ax.set_ylabel("$x_2$")
    verdict = "WARP holds" if r["WARP holds"] else "WARP VIOLATED: no utility function can explain these choices"
    ax.set_title(verdict, color=GREEN if r["WARP holds"] else RED)
    ax.legend(loc="upper right")
    return fig


def plot_risk(util, outcomes=(20.0, 80.0), probs=(0.5, 0.5)):
    from .uncertainty import lottery_summary

    s = lottery_summary(util, outcomes, probs)
    lo, hi = min(outcomes), max(outcomes)
    w = np.linspace(max(lo * 0.5, 1e-3), hi * 1.1, 400)
    fig, ax = _fig(size=(6.2, 4.6))
    ax.plot(w, util.u(w), color=ACCENT, lw=2.2, label="utility of wealth u(w)")
    ax.plot([lo, hi], util.u(np.array([lo, hi])), color=MUTED, lw=1.2, ls="--", label="chord between the outcomes")
    ev, eu, ce = s["expected value"], s["expected utility"], s["certainty equivalent"]
    _pt(ax, ev, eu, ORANGE, label=f"lottery: E[w] = {ev:.3g}, E[u] = {eu:.3g}")
    _pt(ax, ce, eu, PURPLE, label=f"certainty equivalent = {ce:.3g}")
    ax.hlines(eu, ce, ev, color=GREEN, lw=3, label=f"risk premium = {s['risk premium']:.3g}")
    ax.set_xlabel("wealth w")
    ax.set_ylabel("u(w)")
    ax.set_title(f"Expected utility with {util.name} utility")
    ax.legend(loc="lower right", fontsize=8.5)
    return fig


# ------------------------------------------------------------------------------------------
# Producer theory
# ------------------------------------------------------------------------------------------
def plot_isoquants(tech: CobbDouglasTech, w1=1.0, w2=1.0, y=4.0):
    x1, x2 = tech.conditional_demands(w1, w2, y)
    c = tech.cost(w1, w2, y)
    lim = 2.2 * max(x1, x2)
    fig, ax = _fig(size=(5.8, 5.0))
    xs = np.linspace(lim * 1e-3, lim * 1.5, 500)
    for k, alpha in [(0.5, 0.45), (1.0, 1.0), (2.0, 0.45)]:
        ax.plot(xs, tech.x2_on_isoquant(k * y, xs), color=ACCENT, lw=2.2 if k == 1 else 1.2, alpha=alpha, label=f"isoquant y = {k * y:.3g}")
    ax.plot([0, c / w1], [c / w2, 0], color=ORANGE, lw=1.6, ls="--", label=f"isocost, total cost {c:.3g}")
    _pt(ax, x1, x2, INK, label=f"cost-minimising inputs ({x1:.3g}, {x2:.3g})", size=60)
    ax.set_xlim(0, lim)
    ax.set_ylim(0, lim)
    ax.set_xlabel("$x_1$")
    ax.set_ylabel("$x_2$")
    ax.set_title(f"y = {tech.A:.2g}·x1^{tech.a:.2g}·x2^{tech.b:.2g}: {tech.rts_label()}")
    ax.legend(loc="upper right", fontsize=8.5)
    return fig


def plot_cost_curves(tech: CobbDouglasTech, w1=1.0, w2=1.0, x2bars=(1.0, 2.0, 4.0), ymax=None):
    if ymax is None:
        # output at which the largest plant is optimal, times 1.8
        ymax = 1.8 * max(_y_for_plant(tech, w1, w2, xb) for xb in x2bars)
    y = np.linspace(ymax * 0.01, ymax, 400)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.2), constrained_layout=True)
    a1.plot(y, tech.cost(w1, w2, y), color=INK, lw=2.6, label="long run c(w, y)")
    a2.plot(y, tech.average_cost(w1, w2, y), color=INK, lw=2.6, label="long-run AC")
    a2.plot(y, tech.marginal_cost(w1, w2, y), color=INK, lw=1.4, ls="--", label="long-run MC")
    cmap = plt.get_cmap("Oranges")
    for i, xb in enumerate(x2bars):
        col = cmap(0.45 + 0.5 * i / max(len(x2bars) - 1, 1))
        a1.plot(y, tech.sr_cost(w1, w2, y, xb), color=col, lw=1.4, label=f"short run, x2 fixed at {xb:.3g}")
        a2.plot(y, tech.sr_cost(w1, w2, y, xb) / y, color=col, lw=1.4)
        ystar = _y_for_plant(tech, w1, w2, xb)
        if ystar <= ymax:
            _pt(a1, ystar, tech.cost(w1, w2, ystar), col, size=30)
    a1.set_ylim(0, 1.2 * tech.cost(w1, w2, ymax))
    a2.set_ylim(0, 2.5 * tech.average_cost(w1, w2, ymax * 0.5) + 1e-9)
    a1.set_xlabel("output y")
    a1.set_ylabel("total cost")
    a1.set_title("Long-run cost = lower envelope of short-run costs")
    a1.legend(loc="upper left", fontsize=8)
    a2.set_xlabel("output y")
    a2.set_ylabel("cost per unit")
    a2.set_title(f"Average and marginal cost ({tech.rts_label()})")
    a2.legend(loc="upper right", fontsize=8)
    return fig


def _y_for_plant(tech: CobbDouglasTech, w1, w2, x2bar):
    """Output for which x2bar is the long-run cost-minimising amount of input 2."""
    # x2(w, y) is increasing in y: solve x2(w, y) = x2bar by bisection on a log scale.
    lo, hi = 1e-8, 1e8
    for _ in range(200):
        mid = np.sqrt(lo * hi)
        if tech.conditional_demands(w1, w2, mid)[1] < x2bar:
            lo = mid
        else:
            hi = mid
    return np.sqrt(lo * hi)


def plot_profit(tech: CobbDouglasTech, p=2.0, w1=1.0, w2=1.0):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.2), constrained_layout=True)
    if not tech.has_profit_max():
        for a in (a1, a2):
            a.text(0.5, 0.5, f"a + b = {tech.a + tech.b:.2g} ≥ 1\nNo interior profit maximum:\n"
                   "profit is 0 or unbounded.\nLower a or b below 1 in total.",
                   ha="center", va="center", transform=a.transAxes, color=RED, fontsize=11)
            a.set_axis_off()
        return fig
    y_star = tech.supply(p, w1, w2)
    y = np.linspace(y_star * 0.02, y_star * 2.2, 400)
    mc, ac = tech.marginal_cost(w1, w2, y), tech.average_cost(w1, w2, y)
    a1.plot(y, mc, color=INK, lw=2.2, label="marginal cost")
    a1.plot(y, ac, color=MUTED, lw=1.6, ls="--", label="average cost")
    a1.axhline(p, color=ORANGE, lw=1.8, label=f"price p = {p:.3g}")
    acs = tech.average_cost(w1, w2, y_star)
    a1.fill_between([0, y_star], acs, p, color=FILL, alpha=0.9, label=f"profit = {tech.profit(p, w1, w2):.3g}")
    _pt(a1, y_star, p, ORANGE, label=f"supply y* = {y_star:.3g}  (p = MC)", size=60)
    a1.set_xlim(0, y.max())
    a1.set_ylim(0, 2.2 * p)
    a1.set_xlabel("output y")
    a1.set_ylabel("price, cost per unit")
    a1.set_title("The firm: produce where price = marginal cost")
    a1.legend(loc="upper left", fontsize=8.5)
    ps = np.linspace(0.2 * p, 2.0 * p, 300)
    a2.plot(ps, [tech.profit(q, w1, w2) for q in ps], color=PURPLE, lw=2.2, label="profit function π(p, w)")
    span = np.linspace(0.6 * p, 1.4 * p, 2)
    a2.plot(span, tech.profit(p, w1, w2) + y_star * (span - p), color=ORANGE, lw=1.4, ls="--", label=f"tangent, slope = y* = {y_star:.3g}")
    _pt(a2, p, tech.profit(p, w1, w2), INK, size=60)
    a2.set_xlabel("output price p")
    a2.set_ylabel("maximum profit")
    a2.set_title("Hotelling: slope of π in p = supply (π is convex)")
    a2.legend(loc="upper left", fontsize=8.5)
    return fig


# ------------------------------------------------------------------------------------------
# Markets
# ------------------------------------------------------------------------------------------
def plot_edgeworth(econ: CobbDouglasExchange, show_core=True):
    E1, E2 = econ.totals
    (e11, e12), (e21, e22) = econ.endowments
    u1, u2 = econ.consumers
    p = econ.price()
    (x11, x12), (x21, x22) = econ.allocation(p)
    h = float(np.clip(6.0 * E2 / E1, 3.4, 7.0))
    # The legend gets its own panel: a legend outside an equal-aspect axes collapses under tight layout (Shiny).
    fig, (ax, lax) = plt.subplots(
        1, 2, figsize=(min(h * E1 / E2, 7.5) + 3.0, h + 0.8), gridspec_kw={"width_ratios": [3, 1.15]},
        constrained_layout=True,
    )
    lax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), E1, E2, fill=False, ec=INK, lw=1.4))
    a = np.linspace(E1 * 1e-3, E1 * (1 - 1e-3), 400)
    ax.plot(a, econ.contract_curve(a), color=GREEN, lw=1.6, label="contract curve (Pareto set)")
    if show_core:
        lo, hi = econ.core_interval()
        ac = np.linspace(lo, hi, 100)
        ax.plot(ac, econ.contract_curve(ac), color=GREEN, lw=6, alpha=0.35, solid_capstyle="round", label="core")
    # Budget line through the endowment, slope -p1/p2.
    xs = np.linspace(0, E1, 2)
    ax.plot(xs, e12 - p * (xs - e11), color=ORANGE, lw=1.6, label=f"budget line, p1/p2 = {p:.3g}")
    draw_indifference(ax, u1, u1.utility(e11, e12), E1, E2, color=ACCENT, lw=1.0, ls=":")
    draw_indifference(ax, u2, u2.utility(e21, e22), E1, E2, color=PURPLE, lw=1.0, ls=":", origin=(E1, E2))
    draw_indifference(ax, u1, u1.utility(x11, x12), E1, E2, color=ACCENT, lw=2.0, label="consumer 1")
    draw_indifference(ax, u2, u2.utility(x21, x22), E1, E2, color=PURPLE, lw=2.0, label="consumer 2", origin=(E1, E2))
    _pt(ax, e11, e12, INK, label=f"endowment ({e11:.3g}, {e12:.3g})", size=60)
    _pt(ax, x11, x12, ORANGE, label=f"equilibrium ({x11:.3g}, {x12:.3g})", size=80)
    ax.set_xlim(0, E1)
    ax.set_ylim(0, E2)
    # No forced aspect: Shiny may first render into a zero-width box, which collapses an equal-aspect axes.
    ax.grid(False)
    ax.text(0.01 * E1, 0.02 * E2, "O¹", ha="left", va="bottom", color=ACCENT, fontweight="bold")
    ax.text(E1, E2, " O²", ha="left", va="bottom", color=PURPLE, fontweight="bold")
    ax.set_xlabel("good 1 for consumer 1 (consumer 2 measures from O², top right)")
    ax.set_ylabel("good 2 for consumer 1")
    ax.set_title("Edgeworth box")
    handles, labels = ax.get_legend_handles_labels()
    lax.legend(handles, labels, loc="center left", fontsize=8.5)
    return fig


def plot_excess_demand(econ: ExchangeEconomy, lo=0.05, hi=20.0):
    ps = np.geomspace(lo, hi, 600)
    z = np.array([econ.excess_demand(q)[0] for q in ps])
    roots = econ.equilibria(lo, hi)
    fig, ax = _fig(size=(6.4, 4.4))
    ax.axhline(0, color=MUTED, lw=1)
    ax.plot(ps, z, color=ACCENT, lw=2.2, label="excess demand for good 1, $z_1(p_1, 1)$")
    for r in roots:
        _pt(ax, r, 0, ORANGE, size=70)
        ax.annotate(f"p1 = {r:.3g}", (r, 0), textcoords="offset points", xytext=(4, 10), color=ORANGE, fontsize=9)
    ax.set_xscale("log")
    lim = np.nanpercentile(np.abs(z), 90)
    ax.set_ylim(-lim, lim)
    ax.set_xlabel("$p_1$ (good 2 is the numeraire, $p_2 = 1$; log scale)")
    ax.set_ylabel("$z_1$")
    n = len(roots)
    ax.set_title(f"{n} Walrasian equilibri{'um' if n == 1 else 'a'}: where the curve crosses zero")
    ax.legend(loc="upper right")
    return fig


def plot_industry(ind: CompetitiveIndustry, n=10):
    p_sr = ind.sr_price(n)
    p_lr = ind.lr_price()
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.2), constrained_layout=True)
    y = np.linspace(0.05, 3 * ind.lr_firm_output(), 300)
    a1.plot(y, 2 * ind.k * y, color=INK, lw=2.2, label="MC = firm supply")
    a1.plot(y, ind.F / y + ind.k * y, color=MUTED, lw=1.6, ls="--", label="AC")
    a1.axhline(p_sr, color=ORANGE, lw=1.6, label=f"short-run price {p_sr:.3g}")
    a1.axhline(p_lr, color=GREEN, lw=1.6, ls=":", label=f"long-run price {p_lr:.3g} (min AC)")
    prof = ind.sr_profit_per_firm(n)
    a1.set_ylim(0, 3 * p_lr)
    a1.set_xlabel("output of one firm")
    a1.set_ylabel("price")
    a1.set_title(f"One firm: short-run profit {prof:+.3g}")
    a1.legend(loc="upper left", fontsize=8.5)
    Q = np.linspace(0, ind.d0, 300)
    a2.plot(Q, (ind.d0 - Q) / ind.d1, color=ACCENT, lw=2.2, label="market demand")
    a2.plot(Q, 2 * ind.k * Q / n, color=INK, lw=1.8, label=f"short-run supply, n = {n}")
    a2.axhline(p_lr, color=GREEN, lw=1.6, ls=":", label=f"long-run supply (free entry): n* = {ind.lr_firms():.3g}")
    _pt(a2, float(ind.demand(p_sr)), p_sr, ORANGE, size=60)
    _pt(a2, float(ind.demand(p_lr)), p_lr, GREEN, size=60)
    a2.set_ylim(0, ind.d0 / ind.d1)
    a2.set_xlabel("market quantity")
    a2.set_ylabel("price")
    a2.set_title("The market: entry and exit move the price to min AC")
    a2.legend(loc="upper right", fontsize=8.5)
    return fig


def checks_html(rows) -> str:
    """Render check rows (name, lhs, rhs, ok) as a small HTML table for the apps."""
    body = "".join(
        f"<tr><td>{n}</td><td>{l:.6g}</td><td>{r:.6g}</td>"
        f"<td style='color:{GREEN if ok else RED};font-weight:600'>{'✓' if ok else '✗'}</td></tr>"
        for n, l, r, ok in rows
    )
    return (
        "<table class='table table-sm' style='font-size:0.9em'>"
        "<thead><tr><th>Theorem</th><th>left side</th><th>right side</th><th></th></tr></thead>"
        f"<tbody>{body}</tbody></table>"
    )
