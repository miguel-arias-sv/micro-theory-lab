from shiny import App, render, ui

from _common import family_inputs, page
from microlab import make_preferences
from microlab.plots import plot_consumer_choice

app_ui = page(
    "The consumer's problem",
    "The consumer picks the best bundle on the budget line. With smooth convex preferences that is where "
    "an indifference curve just touches the budget line (MRS = p1/p2). Try perfect substitutes to see a corner, "
    "and perfect complements to see a kink.",
    family_inputs("Cobb-Douglas")
    + [
        ui.input_slider("p1", "price of good 1, p1", 0.2, 5.0, 1.0, step=0.1),
        ui.input_slider("p2", "price of good 2, p2", 0.2, 5.0, 1.0, step=0.1),
        ui.input_slider("y", "income y", 1.0, 50.0, 10.0, step=0.5),
    ],
    ui.output_plot("fig", height="480px"),
    ui.output_ui("demand"),
    book="Jehle & Reny, Section 1.3 (the consumer's problem)",
)


def server(input, output, session):
    def prefs():
        return make_preferences(input.family(), input.a(), input.b(), input.rho())

    @render.plot
    def fig():
        return plot_consumer_choice(prefs(), input.p1(), input.p2(), input.y())

    @render.ui
    def demand():
        x1, x2 = prefs().marshallian(input.p1(), input.p2(), input.y())
        share = input.p1() * x1 / input.y()
        return ui.p(
            ui.strong("Marshallian demand: "),
            f"x1 = {float(x1):.4g}, x2 = {float(x2):.4g}. Share of income on good 1: {float(share):.1%}. ",
            "Cobb-Douglas keeps this share fixed at a/(a+b) whatever the prices.",
        )


app = App(app_ui, server)
