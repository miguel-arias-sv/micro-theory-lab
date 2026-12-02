from shiny import App, render, ui

from _common import page
from microlab import revealed_preference_check
from microlab.plots import plot_warp

app_ui = page(
    "Revealed preference: can a utility function explain these choices?",
    "You observe two choices: bundle A at prices pA and bundle B at prices pB. If B was affordable when A was "
    "chosen, A is revealed preferred to B. The Weak Axiom says that cannot also happen the other way round. "
    "Move the bundles until the budget lines cross the 'wrong' way.",
    [
        ui.h6("Observation A"),
        ui.input_slider("pa1", "pA, good 1", 0.2, 4.0, 1.0, step=0.1),
        ui.input_slider("pa2", "pA, good 2", 0.2, 4.0, 2.0, step=0.1),
        ui.input_slider("xa1", "A: x1", 0.0, 10.0, 6.0, step=0.25),
        ui.input_slider("xa2", "A: x2", 0.0, 10.0, 2.0, step=0.25),
        ui.h6("Observation B"),
        ui.input_slider("pb1", "pB, good 1", 0.2, 4.0, 2.0, step=0.1),
        ui.input_slider("pb2", "pB, good 2", 0.2, 4.0, 1.0, step=0.1),
        ui.input_slider("xb1", "B: x1", 0.0, 10.0, 2.0, step=0.25),
        ui.input_slider("xb2", "B: x2", 0.0, 10.0, 6.0, step=0.25),
    ],
    ui.output_plot("fig", height="500px"),
    ui.output_ui("table"),
    book="Jehle & Reny, Section 2.3 (revealed preference)",
)


def server(input, output, session):
    def args():
        return ((input.pa1(), input.pa2()), (input.xa1(), input.xa2()), (input.pb1(), input.pb2()), (input.xb1(), input.xb2()))

    @render.plot
    def fig():
        return plot_warp(*args())

    @render.ui
    def table():
        r = revealed_preference_check(*args())
        rows = "".join(f"<tr><td>{k}</td><td>{v if isinstance(v, bool) else f'{v:.4g}'}</td></tr>" for k, v in r.items())
        return ui.HTML(f"<table class='table table-sm' style='max-width:520px'>{rows}</table>")


app = App(app_ui, server)
