# Lesson 12 · Computing equilibrium and welfare {#sec-welfare}

::: {.lesson-meta}
Jehle & Reny, Sections 5.2-5.3 · Interactive: excess demand and multiple equilibria ·
Notebook: [Markets](https://colab.research.google.com/github/miguel-arias-sv/micro-theory-lab/blob/main/notebooks/3-markets.ipynb)
:::

**In one sentence.** An equilibrium is a zero of the excess demand function, theory tells us one exists and that it is
efficient, but not that it is unique, and that is exactly where computing helps.

## Existence

With $p_2 = 1$, equilibrium is a zero of one function, $z_1(p_1)$. Under the standard assumptions (continuous,
strictly increasing, strictly quasi-concave utilities; positive total endowments), excess demand is:

- **continuous** in prices,
- **homogeneous of degree zero**,
- satisfies **Walras' law** $p\cdot z(p) = 0$,
- and **explodes near the boundary**: when a price goes to zero, someone wants an unbounded amount of that good.

So $z_1 > 0$ for very small $p_1$ and $z_1 < 0$ for very large $p_1$. A continuous function that changes sign has a zero
(the intermediate value theorem in one dimension; a fixed-point theorem with many goods, J&R 5.2).

## Uniqueness is not guaranteed

Nothing above says $z_1$ crosses zero **once**. When income effects are strong, excess demand can bend back. The app
uses two consumers who each own one good and see the goods as strong complements (CES, $\rho = -3$):
$z_1$ crosses zero at $p_1 \approx 0.26$, $1$ and $3.85$. Three equilibria, three different allocations.

::: {.callout-note title="How the computer finds them"}
Evaluate $z_1$ on a fine grid of prices (log scale), keep every interval where its sign changes, and refine each one
with a root finder (Brent's method). This is the method in `microlab.ExchangeEconomy.equilibria`.
:::

## Welfare theorems

- **First Welfare Theorem:** if preferences are strictly increasing, every Walrasian equilibrium allocation is Pareto
  efficient (and in the core). Markets do not waste gains from trade.
- **Second Welfare Theorem:** with convex preferences (and, with production, convex technologies), any Pareto-efficient
  allocation can be reached as a Walrasian equilibrium after suitable lump-sum transfers of endowments. Efficiency and
  distribution can be separated.
- **With production** (J&R 5.3): firms maximise profit at equilibrium prices, consumers own the firms' profits, and
  both theorems carry over.

## See it move

::: {.content-visible when-format="pdf"}
![Excess demand for good 1 in the example economy crosses zero three times.](../../figures/12-excess-demand.png){width=75%}
:::

::: {.content-visible when-format="html" .column-page-right}
<iframe class="app" src="../../apps/12-excess-demand/" loading="lazy" title="Excess demand app"></iframe>
<p class="app-links"><a href="../../apps/12-excess-demand/" target="_blank">Open the app full screen</a> <a href="../../apps/12-excess-demand/edit/" target="_blank">See and edit its code</a></p>
:::

**Try this.**

1. Raise $\rho$ toward $-0.5$ (weaker complements). The three equilibria merge into one.
2. Lower the weight on the owned good. Find the value where the outer equilibria appear.
3. Look at the slope of $z_1$ at each root. The middle one slopes up: it is unstable under a simple price-adjustment
   rule (raise the price when excess demand is positive).

## Check yourself

<details class="solution"><summary>Why does Walras' law hold even away from equilibrium?</summary>

Each consumer's demand exhausts their income: $p\cdot x^i(p) = p\cdot e^i$. Summing over consumers,
$p\cdot\sum_i (x^i(p) - e^i) = p\cdot z(p) = 0$ at every price, in equilibrium or not.

</details>
