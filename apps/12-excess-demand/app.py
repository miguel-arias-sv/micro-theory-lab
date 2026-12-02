from shiny import App, render, ui

from _common import page
from microlab.examples import multiple_equilibria_economy
from microlab.plots import plot_excess_demand

app_ui = page(
    "Computing equilibrium: how many are there?",
    "An equilibrium price is a zero of excess demand. Existence is guaranteed under mild conditions; "
    "uniqueness is not. Here each consumer owns one good and sees the two goods as strong complements. "
    "Lower ρ (stronger complements) or raise the weight on the owned good and a single crossing splits into three.",
    [
        ui.input_slider("rho", "ρ (both consumers; more negative = stronger complements)", -8.0, -0.2, -3.0, step=0.1),
        ui.input_slider("w", "weight each consumer puts on the good they own", 1.0, 40.0, 20.0, step=0.5),
    ],
    ui.output_plot("fig", height="440px"),
    ui.output_ui("roots"),
    book="Jehle & Reny, Section 5.2 (existence of Walrasian equilibrium)",
)


def server(input, output, session):
    def econ():
        return multiple_equilibria_economy(input.rho(), input.w())

    @render.plot
    def fig():
        return plot_excess_demand(econ())

    @render.ui
    def roots():
        r = econ().equilibria(0.05, 20.0, 1500)
        return ui.p(f"Equilibrium prices p1 (with p2 = 1): {', '.join(f'{x:.4g}' for x in r) or 'none in range'}.")


app = App(app_ui, server)
