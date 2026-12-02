# Lesson 2 · The consumer's problem {#sec-ump}

::: {.lesson-meta}
Jehle & Reny, Section 1.3 (Theorem 1.4 sufficiency, Theorem 1.5 differentiable demand) · Interactive: budget line and
tangency · Notebook: [Consumer theory](https://colab.research.google.com/github/miguel-arias-sv/micro-theory-lab/blob/main/notebooks/1-consumer.ipynb)
:::

**In one sentence.** The consumer picks the best bundle they can afford, and with smooth convex preferences that
bundle is where an indifference curve just touches the budget line.

## The problem

$$\max_{x \in \mathbb{R}^n_+}\ u(x) \quad \text{subject to} \quad p \cdot x \le y$$

- **A solution exists** when $u$ is continuous and $p \gg 0$: the budget set is closed and bounded (compact), and a
  continuous function reaches a maximum on a compact set.
- **It is unique** when preferences are strictly convex (strictly quasi-concave $u$).
- **The whole budget is spent** under local non-satiation.

The solution, as a function of prices and income, is the **Marshallian demand** $x(p, y)$.

## Interior solutions: the tangency condition

With the Lagrangian $\mathcal{L} = u(x) + \lambda (y - p\cdot x)$, the first-order conditions are
$\partial u/\partial x_i = \lambda p_i$ for every good. Dividing two of them:

$$MRS_{12} = \frac{\partial u/\partial x_1}{\partial u/\partial x_2} = \frac{p_1}{p_2}.$$

The consumer's personal exchange rate between the goods equals the market's. **Theorem 1.4** says these conditions
are also sufficient when $u$ is continuous, quasi-concave and has non-zero gradient at the point: no second-order
check needed. $\lambda$ is the marginal utility of income.

::: {.callout-tip title="Shortcut: Cobb-Douglas spends fixed shares"}
For $u = x_1^{a}x_2^{b}$ the consumer spends the share $\frac{a}{a+b}$ of income on good 1, whatever the prices:

$$x_1(p,y) = \frac{a}{a+b}\,\frac{y}{p_1}, \qquad x_2(p,y) = \frac{b}{a+b}\,\frac{y}{p_2}.$$

No Lagrangian needed. Logs and powers of a Cobb-Douglas ("disguises") give the same demands (Lesson 1).
:::

## Corners and kinks

The tangency condition fails in two common cases, and the app shows both:

- **Perfect substitutes** $a x_1 + b x_2$: compare utility per dollar, $a/p_1$ vs $b/p_2$, and spend everything on the
  better one. A **corner**: the Kuhn-Tucker conditions hold with one good at zero.
- **Perfect complements** $\min\{a x_1, b x_2\}$: always consume at the kink $a x_1 = b x_2$, so
  $x_1 = \dfrac{y}{p_1 + p_2 a/b}$. No derivative is ever taken.

## Worked example (CES)

$u = (x_1^{\rho} + x_2^{\rho})^{1/\rho}$. Let $r = \rho/(\rho-1)$. Tangency gives $x_2 = x_1 (p_2/p_1)^{r-1}$; put it in
the budget:

$$x_1(p,y) = \frac{p_1^{\,r-1}\,y}{p_1^{r} + p_2^{r}}, \qquad x_2(p,y) = \frac{p_2^{\,r-1}\,y}{p_1^{r} + p_2^{r}}.$$

Numbers: $\rho = \tfrac12$ (so $r=-1$), $p = (1,2)$, $y = 30$ give $x = (20, 5)$, and $20 + 2\cdot 5 = 30$.

## See it move

::: {.content-visible when-format="pdf"}
![Cobb-Douglas $x_1^{1/4}x_2^{3/4}$ at $p=(1,3)$, $y=40$: the consumer buys $(10,10)$.](../../figures/02-consumer-choice.png){width=75%}
:::

::: {.content-visible when-format="html" .column-page-right}
<iframe class="app" src="../../apps/02-consumer-choice/" loading="lazy" title="Consumer choice app"></iframe>
<p class="app-links"><a href="../../apps/02-consumer-choice/" target="_blank">Open the app full screen</a> <a href="../../apps/02-consumer-choice/edit/" target="_blank">See and edit its code</a></p>
:::

**Try this.**

1. Cobb-Douglas: move $p_1$ and watch "share of income on good 1" stay put. Now switch to CES with $\rho = 0.5$:
   the share rises when $p_1$ falls (goods are substitutes, $\sigma = 2 > 1$).
2. Perfect substitutes with $a = b$: lower $p_1$ just below $p_2$ and watch demand jump to the corner.
3. Quasi-linear: raise income. Above a threshold, good 1 does not change at all.

## Check yourself

<details class="solution"><summary>Derive the Cobb-Douglas demand with the Lagrangian and check it matches the shortcut.</summary>

FOCs: $a x_1^{a-1}x_2^{b} = \lambda p_1$ and $b x_1^{a}x_2^{b-1} = \lambda p_2$. Divide: $\frac{a}{b}\frac{x_2}{x_1} = \frac{p_1}{p_2}$, so
$p_2 x_2 = \frac{b}{a} p_1 x_1$. Into the budget: $p_1x_1(1 + b/a) = y$, so $p_1 x_1 = \frac{a}{a+b} y$.

</details>

<details class="solution"><summary>Why is Marshallian demand homogeneous of degree zero in $(p, y)$?</summary>

Multiplying all prices and income by $t > 0$ gives the same budget set $\{x: tp\cdot x \le ty\}$, so the same best bundle.
This is J&R Theorem 1.10, together with budget balancedness $p \cdot x(p,y) = y$.

</details>
