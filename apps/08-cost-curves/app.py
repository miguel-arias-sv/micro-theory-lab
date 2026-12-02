from shiny import App, render, ui

from _common import page
from microlab import CobbDouglasTech, checks
from microlab.plots import checks_html, plot_cost_curves

app_ui = page(
    "Short-run and long-run cost",
    "In the short run input 2 (the plant) is fixed, so its cost is a fixed cost and only input 1 adjusts. "
    "Each short-run cost curve touches the long-run curve at exactly one output: the one for which that plant "
    "is the right size. The long-run curve is their lower envelope.",
    [
        ui.input_slider("a", "exponent a on input 1", 0.1, 1.2, 0.5, step=0.05),
        ui.input_slider("b", "exponent b on input 2", 0.1, 1.2, 0.5, step=0.05),
        ui.input_slider("w1", "price of input 1, w1", 0.2, 5.0, 1.0, step=0.1),
        ui.input_slider("w2", "price of input 2, w2", 0.2, 5.0, 1.0, step=0.1),
        ui.input_slider("x2bar", "smallest plant size (x2 fixed)", 0.5, 10.0, 1.0, step=0.5),
    ],
    ui.output_plot("fig", height="420px"),
    ui.h5("Theorems at y = 5"),
    ui.output_ui("table"),
    book="Jehle & Reny, Sections 3.3-3.4",
)


def server(input, output, session):
    def tech():
        return CobbDouglasTech(input.a(), input.b())

    @render.plot
    def fig():
        x = input.x2bar()
        return plot_cost_curves(tech(), input.w1(), input.w2(), (x, 2 * x, 4 * x))

    @render.ui
    def table():
        return ui.HTML(checks_html(checks.producer_report(tech(), 1.0, input.w1(), input.w2(), 5.0)[:2]))


app = App(app_ui, server)
