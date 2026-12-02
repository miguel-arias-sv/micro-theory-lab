# Lesson 9 · Profit {#sec-profit}

::: {.lesson-meta}
Jehle & Reny, Section 3.5 (Definition 3.7, Theorems 3.7-3.9) · Interactive: supply, profit function and Hotelling's lemma ·
Notebook: [Producer theory](https://colab.research.google.com/github/miguel-arias-sv/micro-theory-lab/blob/main/notebooks/2-producer.ipynb)
:::

**In one sentence.** A price-taking firm produces until price equals marginal cost, and its profit function, like the
expenditure and cost functions, hides the supply and input demands in its derivatives.

## Two routes to the same answer

$$\pi(p,w) = \max_{x \ge 0}\ p f(x) - w\cdot x \qquad \text{(Definition 3.7)}$$

1. **Directly** over inputs: $p\,\partial f/\partial x_i = w_i$ (value of the marginal product = input price).
2. **In two steps**: first the cheapest way to make each $y$, then $\max_y\ p y - c(w,y)$, so $p = \partial c/\partial y$.

Both give the same profit (proved in exercise 6 of [Exercise set 2](../../exercises/set-2-producer.md)).

**Theorem 3.7 (properties of $\pi$).** Increasing in $p$, decreasing in $w$, homogeneous of degree one in $(p,w)$,
**convex** in $(p,w)$, and **Hotelling's lemma**:

$$\frac{\partial \pi}{\partial p} = y(p,w), \qquad -\frac{\partial \pi}{\partial w_i} = x_i(p,w).$$

**Theorem 3.8.** Supply slopes up in its own price, input demand slopes down in its own price, and the substitution
matrix is symmetric and positive semidefinite. Unlike the consumer, there is no income effect to spoil the signs.

**Theorem 3.9.** With an input fixed, the short-run profit function has the same properties in the variables that can move.

::: {.callout-warning title="Why exams use decreasing returns or the short run"}
With constant or increasing returns ($a + b \ge 1$) there is no interior maximum: if price is above the cost of a
unit, profit grows without bound; below it, the firm makes nothing. The app shows this when you push $a + b$ to 1.
:::

::: {.callout-tip title="Shortcut: multiply each first-order condition by its input"}
For $y = x_1^{a}x_2^{b}$: $a p x_1^{a-1}x_2^{b} = w_1$ times $x_1$ gives $w_1x_1 = a\,p\,y$. So
$\pi = p y - w_1x_1 - w_2x_2 = (1 - a - b)\,p\,y$, and output solves
$y^{1-a-b} = \left(\frac{a p}{w_1}\right)^{a}\left(\frac{b p}{w_2}\right)^{b}$.
:::

## Worked example

$a = \tfrac14$, $b = \tfrac12$, $w = (1,2)$, $p = 16$: $\ y^{1/4} = 4^{1/4}\cdot 4^{1/2}$, so $y = 64$;
$x_1 = \tfrac14\cdot16\cdot64 = 256$, $x_2 = \tfrac12\cdot 16\cdot 64/2 = 256$; $\pi = \tfrac14\cdot 16\cdot 64 = 256$.

## See it move

::: {.content-visible when-format="pdf"}
![The example. Left: output where $p = MC$; the shaded area is profit. Right: the profit function is convex in $p$ and its slope is supply.](../../figures/09-profit.png)
:::

::: {.content-visible when-format="html" .column-page-right}
<iframe class="app tall" src="../../apps/09-profit/" loading="lazy" title="Profit app"></iframe>
<p class="app-links"><a href="../../apps/09-profit/" target="_blank">Open the app full screen</a> <a href="../../apps/09-profit/edit/" target="_blank">See and edit its code</a></p>
:::

**Try this.**

1. Raise $p$: the tangent on the right gets steeper (more supply). The profit function curves up: it is convex.
2. Move $a + b$ toward 1. Supply explodes, then the app tells you the maximum no longer exists.

## Check yourself

<details class="solution"><summary>Why is the profit function convex in prices?</summary>

Fix the plan $(x, y)$ that is optimal at $(p,w)$. At other prices, keeping that plan gives profit linear in prices.
Re-optimising can only do better, so $\pi$ lies above each such line: convex. (The mirror image of "$e$ is concave".)

</details>
