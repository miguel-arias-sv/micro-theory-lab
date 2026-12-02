# Lesson 1 · Preferences and utility {#sec-preferences}

::: {.lesson-meta}
Jehle & Reny, Sections 1.1-1.2 (Definitions 1.1-1.5, Theorems 1.1-1.3) · Interactive: indifference maps ·
Notebook: [Consumer theory](https://colab.research.google.com/github/miguel-arias-sv/micro-theory-lab/blob/main/notebooks/1-consumer.ipynb)
:::

**In one sentence.** A consumer is described by how they rank bundles; a utility function is just a convenient
way to write that ranking down, and only its shape (not its numbers) carries meaning.

## From a ranking to a number

The primitive is a **preference relation** $\succsim$ on the consumption set $X = \mathbb{R}^n_+$:
$x^1 \succsim x^2$ reads "$x^1$ is at least as good as $x^2$" (J&R Definition 1.1). The axioms, in the book's order:

| Axiom | Says | Why it matters |
|---|---|---|
| 1 Completeness | any two bundles can be compared | the consumer can always choose |
| 2 Transitivity | no cycles | choices are consistent |
| 3 Continuity | "at least as good as" sets are closed | rules out lexicographic preferences; gives a continuous utility |
| 4' Local non-satiation | there is always something better nearby | the budget is spent |
| 4 Strict monotonicity | more of every good is better | indifference curves slope down |
| 5' Convexity | mixtures are at least as good | indifference curves bowed toward the origin |
| 5 Strict convexity | mixtures are strictly better | demand is unique |

A **utility function** $u$ represents $\succsim$ when $x^1 \succsim x^2 \iff u(x^1) \ge u(x^2)$ (Definition 1.5).

**Theorem 1.1 (existence).** If $\succsim$ is complete, transitive, continuous and strictly monotonic, there is a
continuous utility function that represents it. The proof builds $u(x)$ as the point on the diagonal that the
consumer finds indifferent to $x$.

**Theorem 1.2 (only the order matters).** If $u$ represents $\succsim$ and $f$ is strictly increasing, then
$f(u(x))$ represents the same preferences. So $x_1x_2$, $\sqrt{x_1x_2}$, $(x_1x_2)^2$ and $\ln x_1 + \ln x_2$ are
the same consumer.

**Theorem 1.3 (axioms become shapes).** $\succsim$ strictly monotonic $\iff$ $u$ strictly increasing;
$\succsim$ convex $\iff$ $u$ quasi-concave; strictly convex $\iff$ strictly quasi-concave.
(The proof of "convex $\iff$ quasi-concave" is exercise 5 in [Exercise set 1](../../exercises/set-1-consumer.md).)

::: {.callout-note title="The classic counterexample"}
**Lexicographic preferences** (rank by good 1, use good 2 only to break ties) are complete, transitive, strictly
monotonic and strictly convex, but **not continuous**, and no utility function can represent them.
:::

## The five families used in this site

| Family | $u(x_1,x_2)$ | $MRS = \dfrac{\partial u/\partial x_1}{\partial u/\partial x_2}$ | Indifference curves |
|---|---|---|---|
| Cobb-Douglas | $x_1^{a}x_2^{b}$ | $\dfrac{a}{b}\dfrac{x_2}{x_1}$ | smooth, never touch the axes |
| CES | $(a x_1^{\rho} + b x_2^{\rho})^{1/\rho}$ | $\dfrac{a}{b}\left(\dfrac{x_1}{x_2}\right)^{\rho-1}$ | elasticity of substitution $\sigma = \frac{1}{1-\rho}$ |
| Perfect substitutes | $a x_1 + b x_2$ | $a/b$ (constant) | straight lines |
| Perfect complements | $\min\{a x_1, b x_2\}$ | not defined at the kink | L-shapes |
| Quasi-linear | $a \ln x_1 + x_2$ | $a/x_1$ | vertical shifts of each other |

CES contains the others as limits: $\rho \to 1$ perfect substitutes, $\rho \to 0$ Cobb-Douglas,
$\rho \to -\infty$ perfect complements.

::: {.callout-tip title="Shortcut: no chain rule for the MRS"}
For CES, the outer power $1/\rho$ multiplies both marginal utilities by the same factor, so it cancels in the ratio.
Work with $a x_1^{\rho} + b x_2^{\rho}$ directly.
:::

## See it move

::: {.content-visible when-format="pdf"}
![Indifference map of $u=(x_1^{-1}+x_2^{-1})^{-1}$, a CES utility with $\sigma = 1/2$.](../../figures/01-indifference-maps.png){width=60%}
:::

::: {.content-visible when-format="html" .column-page-right}
<iframe class="app" src="../../apps/01-indifference-maps/" loading="lazy" title="Indifference maps app"></iframe>
<p class="app-links"><a href="../../apps/01-indifference-maps/" target="_blank">Open the app full screen</a> <a href="../../apps/01-indifference-maps/edit/" target="_blank">See and edit its code</a></p>
:::

**Try this.**

1. CES with $a = b = 1$: slide $\rho$ from $0.9$ down to $-5$. The curves go from nearly straight to nearly L-shaped.
2. Cobb-Douglas with $a = b = 0.5$, then $a = b = 2$. The map looks identical. Which theorem says it must?
3. Quasi-linear: every curve is the previous one moved up. What does that say about income effects on good 1?

## Check yourself

<details class="solution"><summary>Show that $u = (x_1 x_2)^2$ and $v = \ln x_1 + \ln x_2$ represent the same preferences.</summary>

$v = \ln(x_1x_2) = \tfrac12 \ln u$, and $t \mapsto \tfrac12\ln t$ is strictly increasing. By Theorem 1.2 they rank
every pair of bundles the same way.

</details>

<details class="solution"><summary>Why do perfect complements satisfy convexity but not strict convexity?</summary>

Mixing two bundles on the same L (one on the vertical arm, one on the horizontal arm) gives a bundle at least as
good, so convexity holds. But mixing two points on the same arm gives a point on that arm, which is exactly as good,
not strictly better.

</details>
