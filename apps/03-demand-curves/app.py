from shiny import App, render, ui

from _common import family_inputs, page
from microlab import checks, make_preferences
from microlab.plots import checks_html, plot_demand_curves

app_ui = page(
    "Indirect utility, expenditure and the two demand curves",
    "The Marshallian curve holds income fixed; the Hicksian curve holds utility fixed. They cross at today's "
    "prices. The table below verifies Roy's identity, Shephard's lemma, duality and the Slutsky equation "
    "numerically, at whatever point you choose.",
    family_inputs("Cobb-Douglas", ["Cobb-Douglas", "CES", "Quasi-linear"])
    + [
        ui.input_slider("p1", "price of good 1, p1", 0.2, 5.0, 1.0, step=0.1),
        ui.input_slider("p2", "price of good 2, p2", 0.2, 5.0, 1.0, step=0.1),
        ui.input_slider("y", "income y", 1.0, 50.0, 10.0, step=0.5),
    ],
    ui.output_plot("fig", height="420px"),
    ui.h5("The theorems, checked at this point"),
    ui.output_ui("table"),
    book="Jehle & Reny, Sections 1.4-1.5 and 2.1",
)


def server(input, output, session):
    def prefs():
        return make_preferences(input.family(), input.a(), input.b(), input.rho())

    @render.plot
    def fig():
        return plot_demand_curves(prefs(), input.p1(), input.p2(), input.y())

    @render.ui
    def table():
        return ui.HTML(checks_html(checks.consumer_report(prefs(), input.p1(), input.p2(), input.y())))


app = App(app_ui, server)
