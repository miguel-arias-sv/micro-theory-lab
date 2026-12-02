from shiny import App, render, ui

from _common import family_inputs, page
from microlab import make_preferences
from microlab.plots import plot_indifference_map

app_ui = page(
    "Indifference maps",
    "Each curve is a set of bundles the consumer likes equally. Change the family and the coefficients: "
    "convex curves (bowed toward the origin) mean the consumer likes mixtures. For CES, ρ near 1 gives "
    "near-perfect substitutes and very negative ρ gives near-perfect complements.",
    family_inputs("CES"),
    ui.output_plot("fig", height="520px"),
    book="Jehle & Reny, Section 1.2 (preferences and utility)",
)


def server(input, output, session):
    @render.plot
    def fig():
        prefs = make_preferences(input.family(), input.a(), input.b(), input.rho())
        return plot_indifference_map(prefs)


app = App(app_ui, server)
