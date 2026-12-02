# Lesson 4 · Duality and the Slutsky equation {#sec-slutsky}

::: {.lesson-meta}
Jehle & Reny, Sections 1.4-1.5 and 2.1 (Theorems 1.8-1.16) · Interactive: income and substitution effects ·
Notebook: [Consumer theory](https://colab.research.google.com/github/miguel-arias-sv/micro-theory-lab/blob/main/notebooks/1-consumer.ipynb)
:::

**In one sentence.** A price change does two things at once, it makes the good relatively dearer and it makes the
consumer poorer, and the Slutsky equation splits the total effect into exactly those two parts.

## Duality: the two problems are mirror images

**Theorem 1.8.** $\ e(p, v(p,y)) = y\ $ and $\ v(p, e(p,u)) = u$. The least money to reach the best utility of income $y$
is $y$ itself.

**Theorem 1.9.** $\ x(p,y) = x^h(p, v(p,y))\ $ and $\ x^h(p,u) = x(p, e(p,u))$. Hicksian demand is Marshallian demand at
the "right" income.

::: {.callout-tip title="Shortcut: get e and Hicksian demand without a new problem"}
To find $e(p,u)$: set $v(p,e) = u$ and solve for $e$. To find $x^h(p,u)$: plug $e(p,u)$ in place of $y$ in the
Marshallian demand. Section 2.1 of J&R shows the converse too: from $e$ you can recover the utility function.
:::

## The Slutsky equation

Differentiate $x_i^h(p,u) = x_i(p, e(p,u))$ with respect to $p_j$ and use Shephard's lemma ($\partial e/\partial p_j = x_j^h = x_j$):

$$\underbrace{\frac{\partial x_i(p,y)}{\partial p_j}}_{\text{total}} \;=\; \underbrace{\frac{\partial x_i^h(p,u)}{\partial p_j}}_{\text{substitution}} \;-\; \underbrace{x_j(p,y)\,\frac{\partial x_i(p,y)}{\partial y}}_{\text{income}}$$

(J&R Theorem 1.11, evaluated at $u = v(p,y)$.) What theory then guarantees:

- **Own substitution effects are never positive** (Theorem 1.12). So the **law of demand** (Theorem 1.13): a normal
  good's demand falls when its price rises. Only an inferior good with a large income effect (a Giffen good) can break it.
- **Substitution effects are symmetric**, $\partial x_i^h/\partial p_j = \partial x_j^h/\partial p_i$ (Theorem 1.14), and the
  substitution (Slutsky) matrix is **negative semidefinite** (Theorems 1.15-1.16). These are testable restrictions on data.

## Worked example in numbers

$u = \ln x_1 + \ln x_2$, $p = (1,4)$, $y = 16$, and $p_1$ rises to 4.

| | Bundle | Good 1 |
|---|---|---|
| A: before | $(8, 2)$, utility level $\sqrt{8\cdot 2} = 4$ | 8 |
| B: compensated, income $e = 2\cdot 4\cdot\sqrt{4\cdot4} = 32$ | $(4, 4)$ | 4 |
| C: after, income 16 | $(2, 2)$ | 2 |

Substitution effect $8 \to 4$, income effect $4 \to 2$, total $-6$.

## See it move

::: {.content-visible when-format="pdf"}
![The example above: substitution effect $-4$ and income effect $-2$.](../../figures/04-slutsky.png){width=80%}

![Quasi-linear utility $2\ln x_1 + x_2$: the whole effect on good 1 is substitution; the income effect is zero.](../../figures/04b-slutsky-quasilinear.png){width=80%}
:::

::: {.content-visible when-format="html" .column-page-right}
<iframe class="app tall" src="../../apps/04-slutsky/" loading="lazy" title="Slutsky decomposition app"></iframe>
<p class="app-links"><a href="../../apps/04-slutsky/" target="_blank">Open the app full screen</a> <a href="../../apps/04-slutsky/edit/" target="_blank">See and edit its code</a></p>
:::

**Try this.**

1. Switch to perfect complements. The substitution effect is exactly zero: B sits on top of A's kink.
2. Quasi-linear: the income effect on good 1 vanishes (as long as income is high enough), so Marshallian = Hicksian.
3. Lower the price instead of raising it. Both arrows flip. Can you make the income effect larger than the substitution
   effect with any family here? (No: all five families have normal goods.)

## Check yourself

<details class="solution"><summary>Check the Slutsky equation for Cobb-Douglas with equal shares at the example point.</summary>

$x_1 = y/(2p_1)$: total $\partial x_1/\partial p_1 = -y/(2p_1^2) = -8$. Income term: $x_1\,\partial x_1/\partial y = 8 \cdot \tfrac12 = 4$.
Substitution: $x_1^h = u\sqrt{p_2/p_1}$, so $\partial x_1^h/\partial p_1 = -\tfrac12 u\sqrt{p_2}\,p_1^{-3/2} = -4$. And $-4 - 4 = -8$.

</details>

<details class="solution"><summary>Why can a Giffen good not exist when preferences are quasi-linear in the other good?</summary>

There is no income effect on good 1, so the total effect equals the substitution effect, which is never positive.

</details>
