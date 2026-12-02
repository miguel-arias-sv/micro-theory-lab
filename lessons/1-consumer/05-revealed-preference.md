# Lesson 5 · Revealed preference and integrability {#sec-warp}

::: {.lesson-meta}
Jehle & Reny, Sections 2.2-2.3 (Theorems 2.5-2.6, Definition 2.1) · Interactive: a WARP checker ·
Notebook: [Consumer theory](https://colab.research.google.com/github/miguel-arias-sv/micro-theory-lab/blob/main/notebooks/1-consumer.ipynb)
:::

**In one sentence.** Instead of assuming a utility function and deriving choices, start from observed choices and ask
whether **any** utility function could have produced them.

## Two directions

Lessons 1-4 go **from preferences to demand**. Revealed preference and integrability go back:

- **Revealed preference** (J&R 2.3) starts from a finite list of observed choices.
- **Integrability** (J&R 2.2) starts from a whole demand function $x(p,y)$.

## The Weak Axiom of Revealed Preference

If bundle $x^0$ was chosen at prices $p^0$ when $x^1$ was also affordable ($p^0 \cdot x^1 \le p^0 \cdot x^0$), then
$x^0$ is **revealed preferred** to $x^1$. **WARP** (Definition 2.1) says the reverse can never also be revealed:

$$p^0\cdot x^1 \le p^0 \cdot x^0 \ \text{ and } \ x^0 \ne x^1 \quad\Longrightarrow\quad p^1 \cdot x^0 > p^1 \cdot x^1.$$

A utility-maximising consumer with strictly convex preferences always satisfies WARP. WARP alone already implies
that the substitution matrix is negative semidefinite. Symmetry needs more: with more than two goods, the
**Strong Axiom** (no revealed-preference cycles of any length) is what guarantees a utility function exists.

## Integrability

**Theorem 2.5.** If a demand system is budget balanced ($p\cdot x(p,y) = y$) and its Slutsky matrix is symmetric, it is
automatically homogeneous of degree zero.

**Theorem 2.6 (integrability).** A continuously differentiable $x(p,y)$ that is budget balanced and has a symmetric,
negative semidefinite Slutsky matrix is the demand of some increasing, quasi-concave utility function.

So the restrictions of Lesson 4 are not just consequences of utility maximisation: they are **all** of them.
Any demand system that passes these tests can be "integrated" back to a utility function.

## Worked example: a violation

| Observation | Prices | Chosen bundle | Spending | Cost of the other bundle at these prices |
|---|---|---|---|---|
| A | $(1, 2)$ | $(2, 4)$ | 10 | $1\cdot4 + 2\cdot2 = 8$ |
| B | $(2, 1)$ | $(4, 2)$ | 10 | $2\cdot2 + 1\cdot4 = 8$ |

Each bundle was affordable when the other was chosen, and they differ: WARP fails. No utility function, however
strange, explains both choices.

## See it move

::: {.content-visible when-format="pdf"}
![The example: each budget line passes above the other observation, so WARP is violated.](../../figures/05-revealed-preference.png){width=65%}
:::

::: {.content-visible when-format="html" .column-page-right}
<iframe class="app tall" src="../../apps/05-revealed-preference/" loading="lazy" title="Revealed preference app"></iframe>
<p class="app-links"><a href="../../apps/05-revealed-preference/" target="_blank">Open the app full screen</a> <a href="../../apps/05-revealed-preference/edit/" target="_blank">See and edit its code</a></p>
:::

**Try this.**

1. Start from the default (WARP holds). Move bundle B toward A's budget line until the verdict turns red.
2. Make the two price vectors equal. When can two different choices at the same prices be consistent?
3. With the example's prices, move A to $(5, 2.5)$. Does WARP hold now? Read the table to see which costs changed.

## Check yourself

<details class="solution"><summary>Can a Cobb-Douglas consumer ever violate WARP?</summary>

No. Cobb-Douglas preferences are strictly convex, so each budget has a unique best bundle. If $x^0$ was chosen when
$x^1$ was affordable, then $u(x^0) > u(x^1)$, and $x^1$ cannot be chosen when $x^0$ is affordable.

</details>
