"""Every app builds its UI, and every lesson figure draws without error."""

import importlib.util
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pytest

ROOT = Path(__file__).resolve().parents[1]
APPS = sorted(p for p in (ROOT / "apps").iterdir() if (p / "app.py").exists())

pytest.importorskip("shiny")
sys.path.insert(0, str(ROOT / "apps"))
sys.path.insert(0, str(ROOT / "tools"))


@pytest.mark.parametrize("app_dir", APPS, ids=[p.name for p in APPS])
def test_app_builds(app_dir):
    spec = importlib.util.spec_from_file_location(f"app_{app_dir.name.replace('-', '_')}", app_dir / "app.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.app is not None


def test_every_app_has_a_lesson_and_figure():
    import make_figures

    lessons = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "lessons").rglob("*.md"))
    for app_dir in APPS:
        assert f"apps/{app_dir.name}/" in lessons, f"no lesson embeds {app_dir.name}"
        assert app_dir.name in make_figures.FIGURES, f"no static figure for {app_dir.name}"


@pytest.mark.parametrize("name", [
    "00-segment-test", "01-indifference-maps", "02-consumer-choice", "03-demand-curves", "04-slutsky",
    "05-revealed-preference", "06-risk", "07-isoquants", "08-cost-curves", "09-profit", "10-industry",
    "11-edgeworth", "12-excess-demand",
])
def test_figures_draw(name):
    import make_figures

    fig = make_figures.FIGURES[name]()
    assert fig.axes
    plt.close(fig)


@pytest.mark.parametrize("name", [
    "00-segment-test", "01-indifference-maps", "02-consumer-choice", "03-demand-curves", "04-slutsky",
    "05-revealed-preference", "06-risk", "07-isoquants", "08-cost-curves", "09-profit", "10-industry",
    "11-edgeworth", "12-excess-demand",
])
@pytest.mark.parametrize("size_px", [(300, 560), (420, 440), (520, 500), (900, 560), (1400, 900)])
def test_figures_render_like_shiny(name, size_px):
    """Shiny swaps constrained layout for tight layout and resizes to the output box; the PNG must not be empty."""
    import io

    import make_figures

    fig = make_figures.FIGURES[name]()
    fig.set_layout_engine("tight")
    fig.set_size_inches(size_px[0] / 96, size_px[1] / 96)
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=96)
    plt.close(fig)
    assert buf.tell() > 5000
