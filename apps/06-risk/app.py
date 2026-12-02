from shiny import App, render, ui

from _common import page
from microlab import CARA, CRRA
from microlab.plots import plot_risk

app_ui = page(
    "Risk aversion: certainty equivalent and risk premium",
    "A lottery pays a low or a high amount. A risk-averse person (concave utility) would accept less than the "
    "expected value for sure: that sure amount is the certainty equivalent, and the gap is the risk premium. "
    "Make the utility more curved and the premium grows.",
    [
        ui.input_radio_buttons("kind", "Utility", ["CRRA", "CARA"], selected="CRRA", inline=True),
        ui.panel_conditional("input.kind === 'CRRA'", ui.input_slider("g", "relative risk aversion γ", 0.0, 6.0, 2.0, step=0.1)),
        ui.panel_conditional("input.kind === 'CARA'", ui.input_slider("r", "absolute risk aversion r", 0.005, 0.2, 0.05, step=0.005)),
        ui.input_slider("lo", "low outcome", 1.0, 100.0, 20.0, step=1.0),
        ui.input_slider("hi", "high outcome", 1.0, 200.0, 80.0, step=1.0),
        ui.input_slider("prob", "probability of the high outcome", 0.0, 1.0, 0.5, step=0.05),
    ],
    ui.output_plot("fig", height="460px"),
    book="Jehle & Reny, Section 2.4 (uncertainty)",
)


def server(input, output, session):
    @render.plot
    def fig():
        util = CRRA(input.g()) if input.kind() == "CRRA" else CARA(input.r())
        lo, hi = sorted([input.lo(), input.hi()])
        if lo == hi:
            hi = lo + 1
        return plot_risk(util, (lo, hi), (1 - input.prob(), input.prob()))


app = App(app_ui, server)
