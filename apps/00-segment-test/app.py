from shiny import App, render, ui

from _common import page
from microlab.plots import plot_segment_test

app_ui = page(
    "Concave or only quasi-concave?",
    "Walk along the straight line between two bundles. A concave function stays above the chord; "
    "a quasi-concave one only has to stay above the lower of the two end values. "
    "Push the exponents past a + b = 1 and watch concavity fail while quasi-concavity survives.",
    [
        ui.input_slider("a", "exponent a on x1", 0.1, 2.0, 0.6, step=0.05),
        ui.input_slider("b", "exponent b on x2", 0.1, 2.0, 0.6, step=0.05),
        ui.input_slider("xa1", "bundle a: x1", 0.2, 6.0, 1.0, step=0.1),
        ui.input_slider("xa2", "bundle a: x2", 0.2, 6.0, 4.0, step=0.1),
        ui.input_slider("xb1", "bundle b: x1", 0.2, 6.0, 4.0, step=0.1),
        ui.input_slider("xb2", "bundle b: x2", 0.2, 6.0, 1.0, step=0.1),
    ],
    ui.output_plot("fig", height="440px"),
    book="Jehle & Reny, Appendix A1.4 (concave and quasi-concave functions)",
)


def server(input, output, session):
    @render.plot
    def fig():
        return plot_segment_test(input.a(), input.b(), (input.xa1(), input.xa2()), (input.xb1(), input.xb2()))


app = App(app_ui, server)
