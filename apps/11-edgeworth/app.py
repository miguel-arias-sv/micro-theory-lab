from shiny import App, render, ui

from _common import page
from microlab import CobbDouglasExchange
from microlab.plots import plot_edgeworth

app_ui = page(
    "The Edgeworth box",
    "Two consumers trade from their endowments. The Walrasian price makes the budget line through the "
    "endowment touch both consumers' indifference curves at the same point. That point is on the contract "
    "curve (Pareto efficiency) and in the core (both beat their endowment). Defaults: exercise set 3.",
    [
        ui.input_slider("a1", "consumer 1: share α₁ spent on good 1", 0.05, 0.95, 0.5, step=0.01),
        ui.input_slider("a2", "consumer 2: share α₂ spent on good 1", 0.05, 0.95, 0.33, step=0.01),
        ui.input_slider("e11", "consumer 1 owns of good 1", 0.0, 30.0, 18.0, step=0.5),
        ui.input_slider("e12", "consumer 1 owns of good 2", 0.0, 30.0, 4.0, step=0.5),
        ui.input_slider("e21", "consumer 2 owns of good 1", 0.0, 30.0, 3.0, step=0.5),
        ui.input_slider("e22", "consumer 2 owns of good 2", 0.0, 30.0, 6.0, step=0.5),
    ],
    ui.output_plot("fig", height="560px"),
    ui.output_ui("summary"),
    book="Jehle & Reny, Sections 5.1-5.2",
)


def server(input, output, session):
    def econ():
        e11, e21 = max(input.e11(), 0.01), max(input.e21(), 0.0)
        e12, e22 = max(input.e12(), 0.0), max(input.e22(), 0.01)
        return CobbDouglasExchange((input.a1(), input.a2()), [(e11, e12), (e21, e22)])

    @render.plot
    def fig():
        return plot_edgeworth(econ())

    @render.ui
    def summary():
        e = econ()
        p = e.price()
        (x11, x12), (x21, x22) = e.allocation(p)
        z = e.excess_demand(p)
        return ui.p(
            ui.strong(f"p1/p2 = {p:.4g}. "),
            f"Consumer 1 gets ({x11:.4g}, {x12:.4g}); consumer 2 gets ({x21:.4g}, {x22:.4g}). ",
            f"Excess demand at this price: ({z[0]:.1e}, {z[1]:.1e}). Only market 1 was cleared by hand: "
            "Walras' law cleared market 2.",
        )


app = App(app_ui, server)
