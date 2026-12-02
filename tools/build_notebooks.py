"""Build the three Colab notebooks in notebooks/ from the cell lists below.

Run from the repository root:  python tools/build_notebooks.py
Each notebook installs microlab from GitHub when it is not already installed, so it runs in Colab as is.
"""

from pathlib import Path

import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
REPO = "miguel-arias-sv/micro-theory-lab"
SITE = "https://miguel-arias-sv.github.io/micro-theory-lab"

SETUP = f"""# Setup: installs the microlab package (about 20 seconds in Colab), then loads it.
try:
    import microlab
except ImportError:
    %pip install -q "git+https://github.com/{REPO}"
    import microlab

import matplotlib.pyplot as plt
from ipywidgets import interact, FloatSlider, IntSlider, Dropdown
from microlab import plots, checks
print("microlab", microlab.__version__)"""


def header(part, lessons):
    return (
        f"# micro-theory-lab · {part}\n\n"
        f"Companion notebook to the lessons at [{SITE}]({SITE}). Every graph comes from the same `microlab` "
        "functions the website apps use. Run the setup cell, then any section. Move the sliders, or change the "
        "numbers in the code and run the cell again.\n\n"
        f"Lessons here: {lessons}. Textbook: Jehle & Reny, *Advanced Microeconomic Theory*, 3rd ed."
    )


def slider(v, lo, hi, step, desc):
    return f'FloatSlider(value={v}, min={lo}, max={hi}, step={step}, description="{desc}", continuous_update=False)'


CONSUMER = [
    ("md", header("Consumer theory", "0-6")),
    ("code", SETUP),
    ("md", "## Lesson 0 · Concave or only quasi-concave?\nAlong the segment between two bundles: concave means above the chord; quasi-concave only means above the lower end."),
    ("code", f"""@interact(a={slider(0.8, 0.1, 2.0, 0.05, "a")}, b={slider(0.8, 0.1, 2.0, 0.05, "b")})
def show(a, b):
    plots.plot_segment_test(a, b, (4.0, 4.0), (1.0, 1.0)); plt.show()"""),
    ("md", "## Lesson 1 · Indifference maps\nFive families. For CES, `rho` near 1 is near-perfect substitutes, very negative `rho` near-perfect complements."),
    ("code", f"""from microlab import make_preferences
families = ["Cobb-Douglas", "CES", "Perfect substitutes", "Perfect complements", "Quasi-linear"]

@interact(family=Dropdown(options=families, value="CES"), a={slider(1.0, 0.1, 3.0, 0.05, "a")},
          b={slider(1.0, 0.1, 3.0, 0.05, "b")}, rho={slider(-1.0, -5.0, 0.95, 0.05, "rho")})
def show(family, a, b, rho):
    plots.plot_indifference_map(make_preferences(family, a, b, rho)); plt.show()"""),
    ("md", "## Lesson 2 · The consumer's problem\nThe best affordable bundle. Cobb-Douglas keeps the spending share on good 1 fixed at a/(a+b)."),
    ("code", f"""@interact(family=Dropdown(options=families, value="Cobb-Douglas"), a={slider(0.25, 0.1, 3.0, 0.05, "a")},
          b={slider(0.75, 0.1, 3.0, 0.05, "b")}, rho={slider(0.5, -5.0, 0.95, 0.05, "rho")},
          p1={slider(1.0, 0.2, 5.0, 0.1, "p1")}, p2={slider(3.0, 0.2, 5.0, 0.1, "p2")}, y={slider(40.0, 1.0, 60.0, 1.0, "y")})
def show(family, a, b, rho, p1, p2, y):
    prefs = make_preferences(family, a, b, rho)
    plots.plot_consumer_choice(prefs, p1, p2, y); plt.show()
    print("Marshallian demand:", tuple(round(float(v), 4) for v in prefs.marshallian(p1, p2, y)))"""),
    ("md", "## Lesson 3 · Indirect utility, expenditure, and the theorems as checks\nThe table compares each side of Roy's identity, Shephard's lemma, duality and Slutsky."),
    ("code", """from microlab import CobbDouglas, CES
prefs = CobbDouglas(0.5)              # try CES(-3) or CES(0.5, 2, 1)
p1, p2, y = 1.0, 4.0, 16.0
print("v(p, y) =", prefs.indirect(p1, p2, y), "  e(p, v) =", prefs.expenditure(p1, p2, prefs.indirect(p1, p2, y)))
for name, lhs, rhs, ok in checks.consumer_report(prefs, p1, p2, y):
    print(f"{'OK ' if ok else 'BAD'} {name:45s} {lhs:12.6f} {rhs:12.6f}")
plots.plot_demand_curves(prefs, p1, p2, y); plt.show()"""),
    ("md", "## Lesson 4 · Slutsky: substitution and income effects"),
    ("code", f"""from microlab import slutsky_decomposition
@interact(family=Dropdown(options=["Cobb-Douglas", "CES", "Quasi-linear", "Perfect complements"], value="Cobb-Douglas"),
          a={slider(0.5, 0.1, 3.0, 0.05, "a")}, b={slider(0.5, 0.1, 3.0, 0.05, "b")}, rho={slider(0.5, -5.0, 0.95, 0.05, "rho")},
          p1_old={slider(1.0, 0.2, 5.0, 0.1, "p1 old")}, p1_new={slider(4.0, 0.2, 5.0, 0.1, "p1 new")},
          p2={slider(4.0, 0.2, 5.0, 0.1, "p2")}, y={slider(16.0, 1.0, 60.0, 1.0, "y")})
def show(family, a, b, rho, p1_old, p1_new, p2, y):
    prefs = make_preferences(family, a, b, rho)
    plots.plot_slutsky(prefs, p1_old, p1_new, p2, y); plt.show()
    d = slutsky_decomposition(prefs, p1_old, p1_new, p2, y)
    print(f"substitution {{d['substitution']:+.4f}}, income {{d['income']:+.4f}}, total {{d['total']:+.4f}}")"""),
    ("md", "## Lesson 5 · Revealed preference (WARP)\nChange the prices and bundles of the two observations."),
    ("code", """from microlab import revealed_preference_check
pA, xA = (1, 2), (2, 4)
pB, xB = (2, 1), (4, 2)
for k, v in revealed_preference_check(pA, xA, pB, xB).items():
    print(f"{k:28s} {v}")
plots.plot_warp(pA, xA, pB, xB); plt.show()"""),
    ("md", "## Lesson 6 · Risk aversion"),
    ("code", f"""from microlab import CRRA, lottery_summary
@interact(gamma={slider(2.0, 0.0, 6.0, 0.1, "gamma")}, lo={slider(20.0, 1.0, 100.0, 1.0, "low")},
          hi={slider(80.0, 2.0, 200.0, 1.0, "high")}, prob={slider(0.5, 0.0, 1.0, 0.05, "P(high)")})
def show(gamma, lo, hi, prob):
    lo, hi = min(lo, hi - 1), max(hi, lo + 1)
    plots.plot_risk(CRRA(gamma), (lo, hi), (1 - prob, prob)); plt.show()
    print(lottery_summary(CRRA(gamma), (lo, hi), (1 - prob, prob)))"""),
]

PRODUCER = [
    ("md", header("Producer theory", "7-9")),
    ("code", SETUP),
    ("md", "## Lesson 7 · Isoquants and returns to scale"),
    ("code", f"""from microlab import CobbDouglasTech
@interact(a={slider(0.5, 0.1, 1.2, 0.05, "a")}, b={slider(0.5, 0.1, 1.2, 0.05, "b")},
          w1={slider(4.0, 0.2, 10.0, 0.1, "w1")}, w2={slider(9.0, 0.2, 10.0, 0.1, "w2")}, y={slider(10.0, 0.5, 30.0, 0.5, "y")})
def show(a, b, w1, w2, y):
    tech = CobbDouglasTech(a, b)
    plots.plot_isoquants(tech, w1, w2, y); plt.show()
    print("cost", round(tech.cost(w1, w2, y), 4), " inputs", tuple(round(v, 4) for v in tech.conditional_demands(w1, w2, y)))"""),
    ("md", "## Lesson 8 · Short-run and long-run cost"),
    ("code", f"""@interact(a={slider(0.5, 0.1, 1.2, 0.05, "a")}, b={slider(0.5, 0.1, 1.2, 0.05, "b")},
          w1={slider(1.0, 0.2, 5.0, 0.1, "w1")}, w2={slider(1.0, 0.2, 5.0, 0.1, "w2")}, plant={slider(1.0, 0.5, 10.0, 0.5, "plant")})
def show(a, b, w1, w2, plant):
    tech = CobbDouglasTech(a, b)
    plots.plot_cost_curves(tech, w1, w2, (plant, 4 * plant, 9 * plant)); plt.show()
    for name, lhs, rhs, ok in checks.producer_report(tech, 1.0, w1, w2, 5.0)[:2]:
        print(f"{{'OK ' if ok else 'BAD'}} {{name}}: {{lhs:.6f}} vs {{rhs:.6f}}")"""),
    ("md", "## Lesson 9 · Profit, supply and Hotelling's lemma\nNeeds a + b < 1."),
    ("code", f"""@interact(a={slider(0.25, 0.05, 0.9, 0.05, "a")}, b={slider(0.5, 0.05, 0.9, 0.05, "b")},
          p={slider(16.0, 0.5, 30.0, 0.5, "p")}, w1={slider(1.0, 0.2, 5.0, 0.1, "w1")}, w2={slider(2.0, 0.2, 5.0, 0.1, "w2")})
def show(a, b, p, w1, w2):
    tech = CobbDouglasTech(a, b)
    plots.plot_profit(tech, p, w1, w2); plt.show()
    if tech.has_profit_max():
        print("supply", round(tech.supply(p, w1, w2), 4), " profit", round(tech.profit(p, w1, w2), 4))"""),
]

MARKETS = [
    ("md", header("Markets and equilibrium", "10-12")),
    ("code", SETUP),
    ("md", "## Lesson 10 · A competitive industry, short run and long run"),
    ("code", """from microlab import CompetitiveIndustry
@interact(n=IntSlider(value=10, min=1, max=120, description="firms", continuous_update=False),
          F=FloatSlider(value=16, min=1, max=64, step=1, description="F", continuous_update=False))
def show(n, F):
    ind = CompetitiveIndustry(F=F)
    plots.plot_industry(ind, n); plt.show()
    print(f"short-run price {ind.sr_price(n):.3f}, long-run price {ind.lr_price():.3f}, long-run firms {ind.lr_firms():.2f}")"""),
    ("md", "## Lesson 11 · The Edgeworth box\nTwo Cobb-Douglas consumers. Defaults: exercise set 3."),
    ("code", f"""from microlab import CobbDouglasExchange
@interact(a1={slider(0.5, 0.05, 0.95, 0.01, "alpha 1")}, a2={slider(0.33, 0.05, 0.95, 0.01, "alpha 2")},
          e11={slider(18.0, 0.5, 30.0, 0.5, "e1 good1")}, e12={slider(4.0, 0.0, 30.0, 0.5, "e1 good2")},
          e21={slider(3.0, 0.0, 30.0, 0.5, "e2 good1")}, e22={slider(6.0, 0.5, 30.0, 0.5, "e2 good2")})
def show(a1, a2, e11, e12, e21, e22):
    econ = CobbDouglasExchange((a1, a2), [(e11, e12), (e21, e22)])
    plots.plot_edgeworth(econ); plt.show()
    p = econ.price()
    print("p1/p2 =", round(p, 4), " allocation", [tuple(round(v, 3) for v in x) for x in econ.allocation(p)])
    print("core: consumer 1's good 1 between", tuple(round(v, 3) for v in econ.core_interval()))"""),
    ("md", "## Lesson 12 · Excess demand and multiple equilibria"),
    ("code", f"""from microlab.examples import multiple_equilibria_economy
@interact(rho={slider(-3.0, -8.0, -0.2, 0.1, "rho")}, w={slider(20.0, 1.0, 40.0, 0.5, "weight")})
def show(rho, w):
    econ = multiple_equilibria_economy(rho, w)
    plots.plot_excess_demand(econ); plt.show()
    print("equilibrium p1:", [round(r, 4) for r in econ.equilibria(0.05, 20.0, 1500)])"""),
    ("md", "### Build your own economy\nAny two consumers from `microlab` (Cobb-Douglas, CES, ...), any endowments."),
    ("code", """from microlab import ExchangeEconomy, CES, CobbDouglas
econ = ExchangeEconomy([CES(-2, 1, 1), CobbDouglas(0.3)], [(5, 1), (1, 5)])
for p in econ.equilibria():
    print("p1 =", round(p, 5), " excess demand", econ.excess_demand(p).round(10), " Walras' law", round(econ.walras_law_value(p), 12))"""),
]


def build(name, cells):
    nb = nbf.v4.new_notebook()
    nb.metadata = {
        "kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
        "language_info": {"name": "python"},
        "colab": {"provenance": []},
    }
    nb.cells = [nbf.v4.new_markdown_cell(src) if kind == "md" else nbf.v4.new_code_cell(src) for kind, src in cells]
    path = ROOT / "notebooks" / name
    path.parent.mkdir(exist_ok=True)
    nbf.write(nb, path)
    print("wrote", path.relative_to(ROOT))
    return path


if __name__ == "__main__":
    build("1-consumer.ipynb", CONSUMER)
    build("2-producer.ipynb", PRODUCER)
    build("3-markets.ipynb", MARKETS)
