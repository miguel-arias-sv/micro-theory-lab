"""Shared layout pieces for the micro-theory-lab apps (copied next to each app.py at build time)."""

# Shinylive loads browser packages by scanning the app's top-level files for imports; it does not look inside
# the bundled microlab package. These imports make sure numpy, scipy and matplotlib are loaded.
import matplotlib  # noqa: F401
import numpy  # noqa: F401
import scipy  # noqa: F401
from shiny import ui

FAMILIES = ["Cobb-Douglas", "CES", "Perfect substitutes", "Perfect complements", "Quasi-linear"]

CSS = """
body { font-family: system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif; }
.lede { color: #625856; margin-bottom: .6rem; }
.note { color: #625856; font-size: .85em; }
.bslib-sidebar-layout > .sidebar { background: #faf6f4; }
.irs--shiny .irs-bar { background: #8d1216; border-color: #8d1216; }
.irs.irs--shiny .irs-handle { background-color: #8d1216; }
.irs.irs--shiny .irs-handle:hover, .irs.irs--shiny .irs-handle.state_hover { background: #821119; }
.irs.irs--shiny .irs-handle:focus-visible, .irs.irs--shiny .irs-handle:active { background-color: #821119; border-color: #821119; color: #821119; box-shadow: 0 0 0 .25rem rgba(141, 18, 22, .25); }
.irs--shiny .irs-single, .irs--shiny .irs-from, .irs--shiny .irs-to { background: #8d1216; }
a { color: #8d1216; }
:root { --bs-primary: #8d1216; --bs-primary-rgb: 141, 18, 22; }
"""


def figure(fig, alt="graph"):
    """Show a matplotlib figure as a PNG drawn at its own size and layout (the same as the tested static figures).

    We do not use @render.plot: it resizes the figure to the browser box and switches its layout engine, which can
    collapse axes on the first render. A fixed-size image that scales with the page is more robust.
    """
    import base64
    import io

    import matplotlib.pyplot as plt

    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=144, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    data = base64.b64encode(buf.getvalue()).decode("ascii")
    return ui.img(src=f"data:image/png;base64,{data}", alt=alt, style="width:100%;max-width:980px;height:auto;")


def page(title, lede, sidebar, *main, book=""):
    foot = ui.p(
        f"Theory: {book}. " if book else "",
        "Formulas: the open-source microlab package. Runs fully in your browser.",
        class_="note",
    )
    return ui.page_sidebar(
        ui.sidebar(*sidebar, width=310),
        ui.tags.style(CSS),
        ui.p(lede, class_="lede"),
        *main,
        foot,
        title=title,
        fillable=False,
    )


def family_inputs(default="Cobb-Douglas", families=FAMILIES):
    return [
        ui.input_select("family", "Preferences", families, selected=default),
        ui.input_slider("a", "a (weight or exponent on good 1)", 0.1, 3.0, 0.5, step=0.05),
        ui.panel_conditional(
            "input.family !== 'Quasi-linear'",
            ui.input_slider("b", "b (weight or exponent on good 2)", 0.1, 3.0, 0.5, step=0.05),
        ),
        ui.panel_conditional(
            "input.family === 'CES'",
            ui.input_slider("rho", "ρ (CES; substitution elasticity 1/(1−ρ))", -5.0, 0.95, 0.5, step=0.05),
        ),
    ]
