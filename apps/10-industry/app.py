from shiny import App, render, ui

from _common import page
from microlab import CompetitiveIndustry
from microlab.plots import plot_industry

app_ui = page(
    "A competitive industry: short run and long run",
    "Identical firms with cost F + k·y². In the short run the number of firms is fixed and they may make "
    "profits or losses. In the long run firms enter while profit is positive and leave while it is negative, "
    "so the price ends at the minimum of average cost.",
    [
        ui.input_slider("n", "number of firms now", 1, 120, 10, step=1),
        ui.input_slider("F", "fixed cost F", 1.0, 64.0, 16.0, step=1.0),
        ui.input_slider("k", "cost curvature k", 0.1, 4.0, 1.0, step=0.1),
        ui.input_slider("d0", "demand intercept", 50.0, 400.0, 200.0, step=10.0),
        ui.input_slider("d1", "demand slope", 1.0, 20.0, 5.0, step=0.5),
    ],
    ui.output_plot("fig", height="420px"),
    book="Jehle & Reny, Section 4.1-4.2 (perfect competition)",
)


def server(input, output, session):
    @render.plot
    def fig():
        ind = CompetitiveIndustry(input.F(), input.k(), input.d0(), input.d1())
        return plot_industry(ind, input.n())


app = App(app_ui, server)
