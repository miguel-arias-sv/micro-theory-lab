# How to use it {#sec-howto}

## In a lecture

- Open a lesson page and use its app full screen (link under each app). It runs in the browser: no installation,
  no server, no account. Each app takes about 20-30 seconds to start while the browser loads Python; after that, moving a slider redraws the graph in about a second.
- A good rhythm: state the result, ask the class to **predict** what happens when a coefficient changes, then move the slider.
- The PDF (download button at the top of the sidebar) has every graph at its default values, for handouts.

## In assignments

- Each part has a notebook (Consumer, Producer, Markets) that opens in Google Colab with one click and runs as is.
  Students change numbers, call the same functions the apps use, and compare with their own derivations.
- The exercise sets in the appendices show a format that works well for practice: steps, a shortcut box, a
  "what changes if" box with variations, and a folded solution.

## Change it, add to it

Everything is plain text in a public repository. To add a lesson:

1. Write `lessons/<part>/<nn>-<topic>.md` (Markdown with LaTeX math) and list it in `_quarto.yml`.
2. If it needs new formulas, add them to `src/microlab/` and a test in `tests/`.
3. If it needs a graph, add a plotting function to `src/microlab/plots.py` and an app in `apps/<nn>-<name>/app.py`
   (about 30 lines of [Shiny for Python](https://shiny.posit.co/py/)).
4. Build and check:

```bash
pip install -e ".[apps,dev]"
pytest                          # the theorems, checked
python tools/make_figures.py    # static figures for the PDF
quarto render                   # the book (HTML + PDF) into _site/
python tools/build_apps.py      # the apps into _site/apps/
python tools/build_notebooks.py # the Colab notebooks
```

Pushing to GitHub runs the tests on Windows, macOS and Linux and publishes the site automatically.

## Run the apps on your computer

```bash
pip install -e ".[apps]"
cd apps/04-slutsky && PYTHONPATH=../../src:.. shiny run app.py
```

## Tools, and the open-source path

| Piece | Today | Fully open-source alternative |
|---|---|---|
| Text and book | Quarto (open source) | same |
| Apps | Shiny for Python + Shinylive (open source), runs in the browser via Pyodide | same |
| Notebooks | Google Colab (free, needs a Google account) | JupyterLite or Binder, any local Jupyter |
| Hosting | GitHub and GitHub Pages | Codeberg / Forgejo pages, any static web host |
