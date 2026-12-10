<p><img src="figures/maple-leaf.svg" width="56" alt=""></p>

# micro-theory-lab

**Graduate microeconomic theory you can move.** Thirteen short lessons that follow Jehle and Reny,
*Advanced Microeconomic Theory* (3rd ed.). Each one gives the idea in plain words, a worked example and a live graph:
drag a coefficient and watch indifference curves, cost curves or an Edgeworth box respond. Under the graphs, the
theorems (Roy, Shephard, Slutsky, Hotelling, Walras) are checked with numbers.

**AI drafts, theory verifies.** Read why in [why-theory.md](why-theory.md).

## Start here

| I want to... | Go to | Needs |
|---|---|---|
| Read the lessons and move the graphs | [the website](https://miguel-arias-sv.github.io/micro-theory-lab/) | a browser |
| Print everything | the PDF (download button on the website) | nothing |
| Run and change the code | [Consumer](https://colab.research.google.com/github/miguel-arias-sv/micro-theory-lab/blob/main/notebooks/1-consumer.ipynb) · [Producer](https://colab.research.google.com/github/miguel-arias-sv/micro-theory-lab/blob/main/notebooks/2-producer.ipynb) · [Markets](https://colab.research.google.com/github/miguel-arias-sv/micro-theory-lab/blob/main/notebooks/3-markets.ipynb) notebooks in Colab | a Google account (or any Jupyter) |
| Read a lesson as plain text | [lessons/](lessons/) | nothing |
| Teach with it, or add a lesson | [how-to-use.md](how-to-use.md) | Python 3.10+, Quarto |
| See which book section is where | [book-map.md](book-map.md) | nothing |

## The choice is yours

- **The base needs nothing.** The website runs every app in your browser (Python compiled to WebAssembly):
  no install, no account, no server, nothing sent anywhere.
- **Everything else is optional.** Colab needs a Google account; a local Jupyter does not. The PDF works offline.
- **Limits, plainly.** The apps take 20-30 seconds to load the first time. The lessons summarise the book; they do not
  replace it. Chapters 6-9 of the book (social choice, games, information, auctions) are not covered yet.

## What is inside

```
lessons/     13 lessons in Markdown (0 toolkit, 1-6 consumer, 7-9 producer, 10-12 markets)
exercises/   3 exercise sets with steps, shortcuts, variations and folded solutions
apps/        13 Shiny for Python apps (one per lesson), exported with Shinylive
src/microlab the formulas: one small package used by the apps, figures, notebooks and tests
tests/       the theorems as automated checks, on random parameters
notebooks/   3 Colab notebooks (built by tools/build_notebooks.py)
tools/       build scripts: figures, apps, notebooks
```

## Build it yourself

```bash
pip install -e ".[apps,dev]"
pytest                          # 170+ checks: theorems, worked numbers, apps
python tools/make_figures.py    # static figures (used by the PDF)
quarto render                   # the book, HTML + PDF, into _site/
python tools/build_apps.py      # the apps, into _site/apps/
python -m http.server 8000 --directory _site
```

Every push to `main` runs the tests on Linux, Windows and macOS and republishes the site.

## Credits and license

Lessons cite Jehle, G. A. and Reny, P. J. (2011), *Advanced Microeconomic Theory*, 3rd ed., Pearson, by section and theorem
number; no text from the book is reproduced. Built with [Quarto](https://quarto.org),
[Shiny for Python](https://shiny.posit.co/py/) and [Shinylive](https://shiny.posit.co/py/get-started/shinylive.html).
Drafted with the help of Claude (Anthropic) and checked by the test suite.

Text and figures: CC BY 4.0. Code: MIT. See [LICENSE](LICENSE). To cite: [CITATION.cff](CITATION.cff).
