"""Draw the static figure for each lesson (used by the PDF versions and by GitHub's file view).

Run from the repository root:  python tools/make_figures.py
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from microlab import CES, CRRA, CobbDouglas, CobbDouglasTech, CompetitiveIndustry, QuasiLinear
from microlab.examples import multiple_equilibria_economy, study_set_economy
from microlab import plots

OUT = ROOT / "figures"

FIGURES = {
    "00-segment-test": lambda: plots.plot_segment_test(0.8, 0.8, (4.0, 4.0), (1.0, 1.0)),
    "01-indifference-maps": lambda: plots.plot_indifference_map(CES(-1.0)),
    "02-consumer-choice": lambda: plots.plot_consumer_choice(CobbDouglas(0.25, 0.75), 1.0, 3.0, 40.0),
    "03-demand-curves": lambda: plots.plot_demand_curves(CobbDouglas(0.5), 1.0, 4.0, 16.0),
    "04-slutsky": lambda: plots.plot_slutsky(CobbDouglas(0.5), 1.0, 4.0, 4.0, 16.0),
    "04b-slutsky-quasilinear": lambda: plots.plot_slutsky(QuasiLinear(2.0), 1.0, 2.0, 1.0, 20.0),
    "05-revealed-preference": lambda: plots.plot_warp((1, 2), (2, 4), (2, 1), (4, 2)),
    "06-risk": lambda: plots.plot_risk(CRRA(2.0), (20.0, 80.0), (0.5, 0.5)),
    "07-isoquants": lambda: plots.plot_isoquants(CobbDouglasTech(0.5, 0.5), 4.0, 9.0, 10.0),
    "08-cost-curves": lambda: plots.plot_cost_curves(CobbDouglasTech(0.5, 0.5), 1.0, 1.0, (1.0, 4.0, 9.0)),
    "09-profit": lambda: plots.plot_profit(CobbDouglasTech(0.25, 0.5), 16.0, 1.0, 2.0),
    "10-industry": lambda: plots.plot_industry(CompetitiveIndustry(), 10),
    "11-edgeworth": lambda: plots.plot_edgeworth(study_set_economy()),
    "12-excess-demand": lambda: plots.plot_excess_demand(multiple_equilibria_economy()),
}


def main(names=None):
    OUT.mkdir(exist_ok=True)
    for name, make in FIGURES.items():
        if names and name not in names:
            continue
        fig = make()
        fig.savefig(OUT / f"{name}.png", bbox_inches="tight", facecolor="white")
        plt.close(fig)
        print("wrote", (OUT / f"{name}.png").relative_to(ROOT))


if __name__ == "__main__":
    main(sys.argv[1:])
