from shiny import App, render, ui

from _common import family_inputs, page
from microlab import make_preferences, slutsky_decomposition
from microlab.plots import plot_slutsky

app_ui = page(
    "Income and substitution effects",
    "Raise the price of good 1. First give the consumer just enough income to stay on the old indifference "
    "curve: the move A → B is the substitution effect. Then take that compensation away: B → C is the income "
    "effect. With quasi-linear preferences the income effect on good 1 vanishes.",
    family_inputs("Cobb-Douglas", ["Cobb-Douglas", "CES", "Quasi-linear", "Perfect complements"])
    + [
        ui.input_slider("p1_old", "old price of good 1", 0.2, 5.0, 1.0, step=0.1),
        ui.input_slider("p1_new", "new price of good 1", 0.2, 5.0, 2.0, step=0.1),
        ui.input_slider("p2", "price of good 2", 0.2, 5.0, 1.0, step=0.1),
        ui.input_slider("y", "income y", 1.0, 50.0, 12.0, step=0.5),
    ],
    ui.output_plot("fig", height="500px"),
    ui.output_ui("story"),
    book="Jehle & Reny, Section 1.5 (Slutsky equation)",
)


def server(input, output, session):
    def prefs():
        return make_preferences(input.family(), input.a(), input.b(), input.rho())

    @render.plot
    def fig():
        return plot_slutsky(prefs(), input.p1_old(), input.p1_new(), input.p2(), input.y())

    @render.ui
    def story():
        d = slutsky_decomposition(prefs(), input.p1_old(), input.p1_new(), input.p2(), input.y())
        return ui.p(
            f"Good 1 goes from {float(d['x_old'][0]):.4g} to {float(d['x_new'][0]):.4g}. "
            f"Substitution effect {d['substitution']:+.4g}, income effect {d['income']:+.4g}. "
            f"Compensation needed to keep the old utility: income {d['compensating_income']:.4g} "
            f"instead of {input.y():.4g}."
        )


app = App(app_ui, server)
