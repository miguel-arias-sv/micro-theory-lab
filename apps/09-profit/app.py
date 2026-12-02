from shiny import App, render, ui

from _common import page
from microlab import CobbDouglasTech, checks
from microlab.plots import checks_html, plot_profit

app_ui = page(
    "Profit maximisation, supply and Hotelling's lemma",
    "A price-taking firm produces where price equals marginal cost. The profit function is convex in the "
    "output price and its slope is the supply (Hotelling's lemma). Set a + b ≥ 1 to see why exams use "
    "decreasing returns or the short run.",
    [
        ui.input_slider("a", "exponent a on input 1", 0.05, 0.9, 0.25, step=0.05),
        ui.input_slider("b", "exponent b on input 2", 0.05, 0.9, 0.5, step=0.05),
        ui.input_slider("p", "output price p", 0.5, 30.0, 16.0, step=0.5),
        ui.input_slider("w1", "price of input 1, w1", 0.2, 5.0, 1.0, step=0.1),
        ui.input_slider("w2", "price of input 2, w2", 0.2, 5.0, 2.0, step=0.1),
    ],
    ui.output_plot("fig", height="420px"),
    ui.output_ui("table"),
    book="Jehle & Reny, Section 3.5",
)


def server(input, output, session):
    def tech():
        return CobbDouglasTech(input.a(), input.b())

    @render.plot
    def fig():
        return plot_profit(tech(), input.p(), input.w1(), input.w2())

    @render.ui
    def table():
        t = tech()
        if not t.has_profit_max():
            return ui.p("With a + b ≥ 1 there is nothing to check: the maximum does not exist.")
        y = t.supply(input.p(), input.w1(), input.w2())
        rows = checks.producer_report(t, input.p(), input.w1(), input.w2(), y)
        return ui.div(ui.h5("The theorems, checked here"), ui.HTML(checks_html(rows)))


app = App(app_ui, server)
