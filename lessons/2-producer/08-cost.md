# Lesson 8 · Cost {#sec-cost}

::: {.lesson-meta}
Jehle & Reny, Sections 3.3-3.4 (Definitions 3.5-3.6, Theorems 3.2-3.6) · Interactive: short-run vs long-run cost ·
Notebook: [Producer theory](https://colab.research.google.com/github/miguel-arias-sv/micro-theory-lab/blob/main/notebooks/2-producer.ipynb)
:::

**In one sentence.** The cost function is the firm's version of the expenditure function: the least it must spend to
produce $y$, with exactly the same mathematics and the same envelope tricks.

## The cost function

$$c(w,y) = \min_{x \ge 0}\ w\cdot x \quad \text{s.t.}\quad f(x) \ge y \qquad \text{(Definition 3.5)}$$

The solution $x(w,y)$ is the **conditional input demand** (conditional on output). At an interior optimum,
$MRTS_{12} = w_1/w_2$.

**Theorem 3.2 (properties of $c$).** Zero when $y = 0$; continuous; strictly increasing and unbounded in $y$;
increasing, homogeneous of degree one and **concave** in $w$; and **Shephard's lemma**
$\partial c/\partial w_i = x_i(w,y)$. **Theorem 3.3:** conditional input demands are homogeneous of degree zero in $w$,
with a symmetric, negative semidefinite substitution matrix. Compare with Theorem 1.7: it is the same theorem.

**Theorem 3.4 (homothetic technology).** If $f$ is homothetic, $c(w,y) = h(y)\,c(w,1)$: cost is "cost of one unit"
times a function of output. With constant returns $h(y) = y$, so average and marginal cost are equal and constant.

Duality runs both ways here too: Theorems 3.5-3.6 recover the production function from a cost function.

::: {.callout-tip title="Shortcut: Cobb-Douglas cost shares"}
For $y = x_1^{a}x_2^{b}$, each input gets its share of **total cost**: $w_1x_1 = \frac{a}{a+b}\,c$. Solve for $c$ first:

$$c(w,y) = (a+b)\left[y\left(\frac{w_1}{a}\right)^{a}\left(\frac{w_2}{b}\right)^{b}\right]^{\frac{1}{a+b}}.$$
:::

## Short run vs long run

In the **short run** some input is fixed, say $x_2 = \bar x_2$ (a plant). The short-run (restricted) cost function
(Definition 3.6) is

$$c_{SR}(w, y; \bar x_2) = w_1\,x_1(y; \bar x_2) + w_2 \bar x_2,$$

where, with one variable input, the technology alone fixes $x_1$: no optimisation. $w_2\bar x_2$ is a **fixed cost**.

The long-run cost is the best short-run cost over all plant sizes, $c(w,y) = \min_{\bar x_2} c_{SR}(w,y;\bar x_2)$, so
the long-run curve is the **lower envelope** of the short-run curves. Each short-run curve touches it at the one output
for which its plant is the right size.

## Worked example

$y = \sqrt{x_1 x_2}$, $w = (1,1)$, plant $\bar x_2 = 4$. Short run: $x_1 = y^2/4$, so $c_{SR} = y^2/4 + 4$. Long run: $c = 2y$.
At $y = 4$ both equal 8 (the plant of size 4 is optimal for $y = 4$). At $y = 8$: $c_{SR} = 20 > c = 16$.

## See it move

::: {.content-visible when-format="pdf"}
![Constant returns, $w = (1,1)$, plants of size 1, 4 and 9. Left: each short-run cost curve touches the long-run line once. Right: short-run average costs are U-shaped; the long-run average cost is flat at 2.](../../figures/08-cost-curves.png)
:::

::: {.content-visible when-format="html" .column-page-right}
<iframe class="app tall" src="../../apps/08-cost-curves/" loading="lazy" title="Cost curves app"></iframe>
<p class="app-links"><a href="../../apps/08-cost-curves/" target="_blank">Open the app full screen</a> <a href="../../apps/08-cost-curves/edit/" target="_blank">See and edit its code</a></p>
:::

**Try this.**

1. With $a + b = 1$ the long-run average cost is flat. Set $a + b = 0.7$: now it rises. Set $a + b = 1.3$: it falls.
2. Watch the theorem table: Shephard's lemma and the envelope property hold for any parameters you choose.

## Check yourself

<details class="solution"><summary>Why is short-run cost never below long-run cost?</summary>

In the long run the firm may choose any $x_2$, including $\bar x_2$. So the long-run minimum is over a larger set and
can only be lower or equal.

</details>
