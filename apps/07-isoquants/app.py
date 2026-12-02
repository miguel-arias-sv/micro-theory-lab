from shiny import App, render, ui

from _common import page
from microlab import CobbDouglasTech
from microlab.plots import plot_isoquants

app_ui = page(
    "Isoquants, returns to scale and the cheapest way to produce",
    "An isoquant collects the input bundles that produce the same output. The firm picks the point where the "
    "isocost line just touches it (MRTS = w1/w2). Watch the spacing of the isoquants for y, 2y: with "
    "increasing returns, doubling output needs less than double the inputs.",
    [
        ui.input_slider("a", "exponent a on input 1", 0.1, 1.2, 0.4, step=0.05),
        ui.input_slider("b", "exponent b on input 2", 0.1, 1.2, 0.6, step=0.05),
        ui.input_slider("w1", "price of input 1, w1", 0.2, 5.0, 1.0, step=0.1),
        ui.input_slider("w2", "price of input 2, w2", 0.2, 5.0, 1.0, step=0.1),
        ui.input_slider("y", "output target y", 0.5, 20.0, 4.0, step=0.5),
    ],
    ui.output_plot("fig", height="500px"),
    book="Jehle & Reny, Sections 3.2-3.3",
)


def server(input, output, session):
    @render.plot
    def fig():
        return plot_isoquants(CobbDouglasTech(input.a(), input.b()), input.w1(), input.w2(), input.y())


app = App(app_ui, server)
