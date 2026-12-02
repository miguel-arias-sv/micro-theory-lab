# Lesson 7 · Production {#sec-production}

::: {.lesson-meta}
Jehle & Reny, Sections 3.1-3.2 (Definitions 3.1-3.4, Theorem 3.1) · Interactive: isoquants and returns to scale ·
Notebook: [Producer theory](https://colab.research.google.com/github/miguel-arias-sv/micro-theory-lab/blob/main/notebooks/2-producer.ipynb)
:::

**In one sentence.** A firm is described by what it can make from its inputs, and the shape of that technology
(substitution between inputs and returns to scale) decides everything about its costs.

## The production function

$y = f(x)$ is the most output the inputs $x$ can produce. J&R assume $f$ is continuous, strictly increasing,
strictly quasi-concave and $f(0) = 0$. The parallel with Lesson 1 is close:

| Consumer | Producer |
|---|---|
| indifference curve | **isoquant** $\{x : f(x) = y\}$ |
| $MRS$ | $MRTS_{12} = \dfrac{\partial f/\partial x_1}{\partial f/\partial x_2}$ |
| utility is ordinal | output is **cardinal**: 2 units really is twice 1 |

**Elasticity of substitution** (Definition 3.2): how fast the input ratio responds to the MRTS,
$\sigma = \dfrac{d\ln(x_2/x_1)}{d\ln MRTS}$. Cobb-Douglas has $\sigma = 1$; CES has $\sigma = 1/(1-\rho)$.

## Returns to scale

Scale all inputs by $t > 1$ (Definition 3.3):

| $f(tx)$ vs $t f(x)$ | Returns | Cobb-Douglas $A x_1^{a}x_2^{b}$ |
|---|---|---|
| $=$ | constant | $a + b = 1$ |
| $>$ | increasing | $a + b > 1$ |
| $<$ | decreasing | $a + b < 1$ |

A homogeneous function of degree $k$ has $f(tx) = t^k f(x)$. **Theorem 3.1 (Shephard):** a production function that
is homogeneous of degree $0 < k \le 1$ and quasi-concave is also **concave**. Returns to scale and concavity are linked.

::: {.callout-tip title="Shortcut: read the spacing of the isoquants"}
Draw the isoquants for $y$, $2y$, $4y$. With constant returns they are evenly spaced along any ray. With increasing
returns they bunch together (doubling output needs less than double the inputs); with decreasing returns they spread out.
:::

## Worked example

$y = \sqrt{x_1}\sqrt{x_2}$ (constant returns). $MRTS = x_2/x_1$. With input prices $w = (4, 9)$, the cheapest way to
make $y = 10$ satisfies $x_2/x_1 = 4/9$ and $\sqrt{x_1x_2} = 10$, so $x = (15, 20/3)$ at cost $4\cdot15 + 9\cdot\tfrac{20}{3} = 120$.

## See it move

::: {.content-visible when-format="pdf"}
![The example: isoquants for $y = 5, 10, 20$ and the cheapest input bundle for $y = 10$.](../../figures/07-isoquants.png){width=65%}
:::

::: {.content-visible when-format="html" .column-page-right}
<iframe class="app" src="../../apps/07-isoquants/" loading="lazy" title="Isoquants app"></iframe>
<p class="app-links"><a href="../../apps/07-isoquants/" target="_blank">Open the app full screen</a> <a href="../../apps/07-isoquants/edit/" target="_blank">See and edit its code</a></p>
:::

**Try this.**

1. Set $a + b = 1$, then $a + b = 1.6$, then $a + b = 0.6$, and watch the gap between the three isoquants.
2. Make input 1 expensive ($w_1 = 4$). The firm moves along the isoquant toward input 2. How far it moves is $\sigma$ at work.

## Check yourself

<details class="solution"><summary>Is $f(x) = (x_1x_2)^{0.4}$ concave? Is $(x_1x_2)^{0.6}$?</summary>

The first is homogeneous of degree 0.8 and quasi-concave, so concave by Theorem 3.1. The second has degree 1.2:
along the ray $x_1 = x_2 = t$ it equals $t^{1.2}$, which is convex, so it is not concave (but still quasi-concave).

</details>
