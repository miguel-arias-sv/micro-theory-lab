# Lesson 6 · Choice under uncertainty {#sec-risk}

::: {.lesson-meta}
Jehle & Reny, Section 2.4 (Definitions 2.2-2.5, Theorems 2.7-2.8) · Interactive: certainty equivalent and risk premium ·
Notebook: [Consumer theory](https://colab.research.google.com/github/miguel-arias-sv/micro-theory-lab/blob/main/notebooks/1-consumer.ipynb)
:::

**In one sentence.** When outcomes are uncertain, reasonable preferences over gambles can be written as the expected
value of a utility function, and the curvature of that function measures how much the person dislikes risk.

## Expected utility

A **simple gamble** (Definition 2.2) gives outcome $a_i$ with probability $p_i$. Under the von Neumann-Morgenstern
axioms (completeness, transitivity, continuity, monotonicity, substitution, reduction to simple gambles), there is a
utility $u$ on outcomes such that gambles are ranked by

$$U(g) = \sum_i p_i\, u(a_i) \qquad \text{(Theorem 2.7)}.$$

Unlike Lesson 1, this $u$ is **cardinal**: it is unique only up to a positive affine transformation $\alpha + \beta u$,
$\beta > 0$ (Theorem 2.8). A cube or a log of it would change the ranking of gambles.

## Risk aversion

- **Risk averse** (Definition 2.4): prefers the expected value for sure to the gamble, $u(E[w]) > E[u(w)]$.
  For expected utility this is the same as $u$ **concave** (Jensen's inequality).
- **Certainty equivalent** $CE$: the sure amount with $u(CE) = E[u(w)]$. **Risk premium** $P = E[w] - CE$ (Definition 2.5).
- **Arrow-Pratt** measures: absolute $R_a(w) = -u''(w)/u'(w)$, relative $R_r(w) = w\,R_a(w)$.

| Utility | $u(w)$ | $R_a$ | $R_r$ |
|---|---|---|---|
| CRRA | $\dfrac{w^{1-\gamma}}{1-\gamma}$ ($\ln w$ if $\gamma=1$) | $\gamma/w$ (falls with wealth) | $\gamma$ |
| CARA | $-e^{-rw}$ | $r$ | $r w$ |

## Worked example

CRRA with $\gamma = 2$, so $u(w) = -1/w$. A coin flip pays 20 or 80.

$E[w] = 50$, $\ E[u] = -\tfrac12\left(\tfrac{1}{20} + \tfrac{1}{80}\right) = -0.03125$, $\ CE = 1/0.03125 = 32$, risk premium $= 18$.

## See it move

::: {.content-visible when-format="pdf"}
![The example: the certainty equivalent (32) lies well below the expected value (50).](../../figures/06-risk.png){width=75%}
:::

::: {.content-visible when-format="html" .column-page-right}
<iframe class="app" src="../../apps/06-risk/" loading="lazy" title="Risk aversion app"></iframe>
<p class="app-links"><a href="../../apps/06-risk/" target="_blank">Open the app full screen</a> <a href="../../apps/06-risk/edit/" target="_blank">See and edit its code</a></p>
:::

**Try this.**

1. Set $\gamma = 0$: the utility is a straight line and the risk premium is zero (risk neutrality).
2. With CRRA, double both outcomes. The premium doubles too (relative risk aversion is constant).
   With CARA, add 50 to both outcomes: the premium does not change (absolute risk aversion is constant).
3. Move the probability toward 0 or 1. The premium shrinks: less risk, less to pay to avoid it.

## Check yourself

<details class="solution"><summary>Why is "risk averse" the same as "concave u" for an expected-utility maximiser?</summary>

Risk aversion requires $u(\sum p_i a_i) \ge \sum p_i u(a_i)$ for every gamble. For two outcomes this is exactly the
definition of concavity; Jensen's inequality extends it to any number of outcomes.

</details>
