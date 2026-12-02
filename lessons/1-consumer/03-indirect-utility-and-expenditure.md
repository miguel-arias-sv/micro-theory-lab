# Lesson 3 · Indirect utility and expenditure {#sec-vexp}

::: {.lesson-meta}
Jehle & Reny, Section 1.4 (Theorems 1.6 and 1.7) · Interactive: Marshallian vs Hicksian demand, with the theorems
checked live · Notebook: [Consumer theory](https://colab.research.google.com/github/miguel-arias-sv/micro-theory-lab/blob/main/notebooks/1-consumer.ipynb)
:::

**In one sentence.** Two value functions summarise the consumer: the best utility money can buy, $v(p,y)$, and the
least money that buys a given utility, $e(p,u)$, and their derivatives give back the demands.

## Two problems, one consumer

| | Utility maximisation | Expenditure minimisation |
|---|---|---|
| Problem | $\max u(x)$ s.t. $p\cdot x \le y$ | $\min p\cdot x$ s.t. $u(x) \ge u$ |
| Solution | Marshallian demand $x(p,y)$ | Hicksian demand $x^h(p,u)$ |
| Value | indirect utility $v(p,y)$ | expenditure function $e(p,u)$ |
| Envelope result | **Roy's identity** $x_i = -\dfrac{\partial v/\partial p_i}{\partial v/\partial y}$ | **Shephard's lemma** $x_i^h = \dfrac{\partial e}{\partial p_i}$ |

**Theorem 1.6 (properties of $v$).** Continuous; homogeneous of degree zero in $(p,y)$; strictly increasing in $y$;
decreasing in $p$; quasi-convex in $(p,y)$; and Roy's identity.

**Theorem 1.7 (properties of $e$).** Zero at the lowest utility; continuous; strictly increasing in $u$ and unbounded
above; increasing in $p$; homogeneous of degree **one** in $p$; **concave** in $p$; and Shephard's lemma.

::: {.callout-note title="Why is e concave in prices?"}
Fix the bundle that was cheapest at $p$. If prices change and the consumer kept that bundle, spending would change
linearly. They can only do better by re-optimising, so $e$ lies below each of those straight lines: concave.
Shephard's lemma is the envelope theorem applied to the same argument.
:::

## Worked example (Cobb-Douglas)

$u = x_1^{1/2}x_2^{1/2}$, $p = (1,4)$, $y = 16$.

- Demands (shares $\tfrac12$): $x = (8, 2)$. Indirect utility: $v(p,y) = \dfrac{y}{2\sqrt{p_1p_2}} = 4$.
- Expenditure: invert $v$ in $y$, $\ e(p,u) = 2u\sqrt{p_1p_2} = 16$ at $u = 4$. Same income: duality (Lesson 4).
- Hicksian demand by Shephard: $x_1^h = \partial e/\partial p_1 = u\sqrt{p_2/p_1} = 8$. Same bundle as Marshallian at this point.
- Roy: $-\dfrac{\partial v/\partial p_1}{\partial v/\partial y} = -\dfrac{-v/(2p_1)}{v/y} = \dfrac{y}{2p_1} = 8$.

## See it move

The left panel draws both demand curves for good 1. They cross at today's price. The Hicksian curve is steeper here:
it shows only the substitution effect. The right panel is $e$ as a function of $p_1$: concave, and its slope at today's
price is exactly the Hicksian demand. Below the graph, a table checks Roy, Shephard, duality and Slutsky numerically.

::: {.content-visible when-format="pdf"}
![Cobb-Douglas with equal shares at $p=(1,4)$, $y=16$. Left: Marshallian and Hicksian demand for good 1. Right: $e(p,u)$ in $p_1$, tangent slope $x_1^h = 8$.](../../figures/03-demand-curves.png)
:::

::: {.content-visible when-format="html" .column-page-right}
<iframe class="app tall" src="../../apps/03-demand-curves/" loading="lazy" title="Demand curves app"></iframe>
<p class="app-links"><a href="../../apps/03-demand-curves/" target="_blank">Open the app full screen</a> <a href="../../apps/03-demand-curves/edit/" target="_blank">See and edit its code</a></p>
:::

**Try this.**

1. Switch to quasi-linear preferences. The two demand curves lie on top of each other. Why? (Lesson 4.)
2. CES with $\rho = -3$ (strong complements): the Hicksian curve becomes very steep. Little room to substitute.
3. Watch the table while you move everything. Every row stays green: these are theorems, not coincidences.

## Check yourself

<details class="solution"><summary>Show that $e(p,u)$ is homogeneous of degree one in $p$ for Cobb-Douglas.</summary>

$e(tp, u) = 2u\sqrt{tp_1\,tp_2} = t \cdot 2u\sqrt{p_1p_2}$. Intuition: if all prices double, the same bundle stays
cheapest and costs twice as much.

</details>

<details class="solution"><summary>Why does Roy's identity need the minus sign and the division by $\partial v/\partial y$?</summary>

A price rise of $dp_1$ costs the consumer $x_1\,dp_1$ dollars (envelope theorem). In utility, that is
$x_1\,dp_1 \cdot \partial v/\partial y$, so $\partial v/\partial p_1 = -x_1\,\partial v/\partial y$. Solve for $x_1$.

</details>
