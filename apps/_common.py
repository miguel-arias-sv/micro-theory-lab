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
.lede { color: #4b5563; margin-bottom: .6rem; }
.note { color: #6b7280; font-size: .85em; }
.bslib-sidebar-layout > .sidebar { background: #f8fafc; }
.irs--shiny .irs-bar { background: #2563eb; border-color: #2563eb; }
"""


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
