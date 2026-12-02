# Lesson 0 · Math toolkit {#sec-math}

::: {.lesson-meta}
Jehle & Reny, Appendix A1 (sets, concavity, quasi-concavity) and A2 (calculus, optimisation, envelope theorem) ·
Interactive: concave vs quasi-concave · Notebook: [Consumer theory](https://colab.research.google.com/github/miguel-arias-sv/micro-theory-lab/blob/main/notebooks/1-consumer.ipynb)
:::

**In one sentence.** Almost every result in this course is an optimisation problem plus one of four tools:
convexity, quasi-concavity, the Lagrangian, and the envelope theorem.

## The four tools

**1. Convex sets** (J&R Definition A1.1). A set $S$ is convex if the segment between any two of its points stays in $S$:
$x^1, x^2 \in S$ and $t \in [0,1]$ imply $t x^1 + (1-t) x^2 \in S$. Budget sets are convex. "Better than" sets of
well-behaved preferences are convex.

**2. Concave and quasi-concave functions** (Definitions A1.22 and A1.24).

$$\text{concave:}\quad f\big(t x^1 + (1-t)x^2\big) \;\ge\; t f(x^1) + (1-t) f(x^2)$$

$$\text{quasi-concave:}\quad f\big(t x^1 + (1-t)x^2\big) \;\ge\; \min\{f(x^1),\, f(x^2)\}$$

Concave means the function stays above the **chord**. Quasi-concave only asks it to stay above the **lower end**.
Every concave function is quasi-concave, not the other way round. Quasi-concavity is the same as saying every
superior set $\{x : f(x) \ge a\}$ is convex, which is exactly what "convex preferences" means for a utility function.

::: {.callout-tip title="The example to remember"}
$f(x_1,x_2) = x_1^{a}x_2^{b}$ is quasi-concave for all $a, b > 0$, but concave only when $a + b \le 1$.
Along the diagonal $f(t,t) = t^{a+b}$, which is convex in $t$ when $a+b>1$.
Utility only needs quasi-concavity (ordinal); production functions and cost functions use concavity (cardinal).
:::

**3. Lagrange and Kuhn-Tucker** (Theorems A2.16 and A2.20). To maximise $f(x)$ subject to $g(x) = 0$, form
$\mathcal{L} = f(x) - \lambda g(x)$ and set the partial derivatives to zero. With inequality constraints and
non-negativity (corner solutions), the Kuhn-Tucker conditions add complementary slackness. Theorem 1.4 in J&R
tells you when these first-order conditions are also **sufficient** in the consumer's problem.

**4. The envelope theorem** (Theorem A2.22). If $V(\alpha) = \max_x f(x,\alpha)$ subject to $g(x,\alpha)=0$, then

$$\frac{dV}{d\alpha} = \frac{\partial \mathcal{L}}{\partial \alpha}\Big|_{x = x^*(\alpha),\ \lambda = \lambda^*(\alpha)}.$$

You do not need to know how $x^*$ moves: only the direct effect of $\alpha$ counts. Roy's identity, Shephard's lemma
and Hotelling's lemma are all this one theorem.

Two more facts used everywhere: **homogeneous functions** (Definition A2.2) and **Euler's theorem** (Theorem A2.7):
if $f$ is homogeneous of degree $k$, then $\sum_i x_i\, \partial f/\partial x_i = k f(x)$.

## See it move

Walk along the straight line between two bundles and compare the function with the chord (concavity) and with
the lower end value (quasi-concavity). Push $a + b$ above 1.

::: {.content-visible when-format="pdf"}
![Along the segment from (1, 1) to (4, 4), $x_1^{0.8}x_2^{0.8}$ falls below the chord (not concave) but stays above the minimum (quasi-concave).](../../figures/00-segment-test.png){width=85%}
:::

::: {.content-visible when-format="html" .column-page-right}
<iframe class="app" src="../../apps/00-segment-test/" loading="lazy" title="Concave or quasi-concave app"></iframe>
<p class="app-links"><a href="../../apps/00-segment-test/" target="_blank">Open the app full screen</a> <a href="../../apps/00-segment-test/edit/" target="_blank">See and edit its code</a></p>
:::

**Try this.**

1. Set $a = b = 0.4$: both tests pass. Now set $a = b = 0.8$ and put the bundles on the diagonal, $(1,1)$ and $(4,4)$.
2. Keep $a = b = 0.8$ and put the bundles at $(1,4)$ and $(4,1)$. Concavity looks fine here: one segment is not a proof.
   Why does a single failing segment disprove concavity, while no number of passing segments proves it?

## Check yourself

<details class="solution"><summary>Is $f(x) = \ln x_1 + \ln x_2$ concave? Quasi-concave?</summary>

Concave: it is a sum of concave functions. So it is also quasi-concave. It represents the same preferences as
$x_1 x_2$, which is not concave (degree 2), a reminder that concavity is not an ordinal property but quasi-concavity is.

</details>

<details class="solution"><summary>Use Euler's theorem to show that a firm with constant returns makes zero profit at prices equal to marginal products.</summary>

With $f$ homogeneous of degree 1, $x_1 f_1 + x_2 f_2 = f(x)$. If $w_i = p f_i$, then cost is $w_1x_1 + w_2x_2 = p(x_1 f_1 + x_2 f_2) = p f(x)$ = revenue.

</details>
