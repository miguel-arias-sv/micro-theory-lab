# Lesson 10 · Competitive markets {#sec-competition}

::: {.lesson-meta}
Jehle & Reny, Sections 4.1 (perfect competition) and 4.3 (equilibrium and welfare) · Interactive: short run and long run
with free entry · Notebook: [Markets](https://colab.research.google.com/github/miguel-arias-sv/micro-theory-lab/blob/main/notebooks/3-markets.ipynb)
:::

**In one sentence.** Put many price-taking firms and consumers in one market: in the short run the price clears the
market for a fixed number of firms, in the long run entry and exit push it to the minimum of average cost.

## Partial equilibrium

Look at one market and hold all other prices fixed. Market demand is the sum of consumers' demands; market supply
is the sum of firms' supplies (each firm supplies along its marginal cost curve, above the shutdown point).

- **Short run:** the number of firms $J$ is fixed, plants are fixed, and firms may earn profits or losses.
  Equilibrium price solves $\sum_j y_j(p) = Q(p)$.
- **Long run:** firms can enter and exit. Entry continues while profit is positive, exit while it is negative.
  With identical firms, the long-run price is the **minimum of average cost** and each firm makes **zero profit**.
  The long-run supply curve is flat at that price.

## The model in the app

Each firm has cost $c(y) = F + k y^2$, so $MC = 2ky$ and $AC = F/y + ky$. Market demand is $Q(p) = d_0 - d_1 p$.

| | Formula | Default numbers ($F = 16$, $k = 1$, $Q = 200 - 5p$) |
|---|---|---|
| Firm supply | $y = p/(2k)$ | |
| Short run with $n$ firms | $n\,\dfrac{p}{2k} = d_0 - d_1 p$ | $n = 10$: $p = 20$, each firm makes 10, profit $+84$ |
| Long-run price | $\min AC = 2\sqrt{Fk}$ at $y = \sqrt{F/k}$ | $p = 8$, each firm makes 4 |
| Long-run number of firms | $Q(p^*)/y^*$ | $160/4 = 40$ |

## Equilibrium and welfare

J&R 4.3 shows that when consumers have quasi-linear utility (no income effects, Lesson 4), the competitive
equilibrium **maximises total surplus**, consumer plus producer. Any tax or price ceiling creates a deadweight loss.
This is the one-market version of the First Welfare Theorem in Lesson 12.

## See it move

::: {.content-visible when-format="pdf"}
![Ten firms: the short-run price (20) is above minimum average cost (8), so firms profit and entry follows until there are 40 firms.](../../figures/10-industry.png)
:::

::: {.content-visible when-format="html" .column-page-right}
<iframe class="app" src="../../apps/10-industry/" loading="lazy" title="Competitive industry app"></iframe>
<p class="app-links"><a href="../../apps/10-industry/" target="_blank">Open the app full screen</a> <a href="../../apps/10-industry/edit/" target="_blank">See and edit its code</a></p>
:::

**Try this.**

1. Raise the number of firms from 10 toward 40 and watch short-run profit fall to zero. Go past 40: losses, so exit.
2. Raise the fixed cost $F$. The long-run price rises and each firm gets bigger ($y^* = \sqrt{F/k}$), so fewer firms fit.
3. Shift demand out. In the short run the price jumps; in the long run it returns to $\min AC$ with more firms.

## Check yourself

<details class="solution"><summary>Why does each firm produce at minimum average cost in the long run?</summary>

Zero profit means $p = AC(y)$, and profit maximisation means $p = MC(y)$. So $AC = MC$, which happens exactly at the
minimum of the average cost curve.

</details>
