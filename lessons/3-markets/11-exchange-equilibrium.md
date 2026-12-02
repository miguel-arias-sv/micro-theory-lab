# Lesson 11 · Exchange equilibrium {#sec-exchange}

::: {.lesson-meta}
Jehle & Reny, Sections 5.1-5.2 · Interactive: the Edgeworth box ·
Notebook: [Markets](https://colab.research.google.com/github/miguel-arias-sv/micro-theory-lab/blob/main/notebooks/3-markets.ipynb)
:::

**In one sentence.** With no production, consumers trade from their endowments; a Walrasian equilibrium is a price at
which everyone's wishes add up, and it ends at an efficient allocation that nobody can block.

## Three ideas of a good outcome

Two consumers, two goods, endowments $e^1, e^2$. Every allocation fits in the **Edgeworth box**, of size $e^1 + e^2$.

1. **Pareto efficiency:** no other allocation makes someone better off and nobody worse off. Inside the box this means
   the indifference curves are tangent, $MRS^1 = MRS^2$. The set of such points is the **contract curve**.
2. **The core:** allocations that no group of consumers can block by trading only among themselves. With two
   consumers: the part of the contract curve where **both** do at least as well as at their endowment.
3. **Walrasian equilibrium:** a price vector $p^*$ at which each consumer demands their best bundle with income
   $p^*\cdot e^i$, and all markets clear: aggregate **excess demand** $z(p^*) = 0$.

## Two facts that make computing easy

- **Homogeneity:** demands do not change if all prices are scaled, so only relative prices matter. Set $p_2 = 1$.
- **Walras' law:** $p\cdot z(p) = 0$ at **every** price, because each consumer spends their whole income. So with two
  goods, if market 1 clears, market 2 clears too. Write one equation, not two.

::: {.callout-tip title="Recipe (and a closed form for Cobb-Douglas)"}
Demands with income $p\cdot e^i$ → set $p_2 = 1$ → clear market 1 → solve for $p_1$ → plug back → check each
consumer beats their endowment. With Cobb-Douglas consumers who spend shares $\alpha_i$ on good 1:

$$\frac{p_1}{p_2} = \frac{\sum_i \alpha_i\, e^i_2}{\sum_i (1-\alpha_i)\, e^i_1}.$$
:::

## Worked example

$u^1 = \sqrt{x_1x_2}$, $e^1 = (18, 4)$; $u^2 = x_1^{1/3}x_2^{2/3}$, $e^2 = (3, 6)$. Then
$p_1 = \dfrac{\tfrac12\cdot 4 + \tfrac13\cdot 6}{\tfrac12\cdot 18 + \tfrac23\cdot 3} = \dfrac{4}{11}$.

Allocation: $x^1 = (14.5,\ 58/11)$, $x^2 = (6.5,\ 52/11)$. Contract curve: $x_2^1 = \dfrac{10\,x_1^1}{42 - x_1^1}$; the core is the
stretch $14.16 \le x_1^1 \le 15.21$, and the equilibrium ($14.5$) is inside it. Full derivation: [Exercise set 3](../../exercises/set-3-equilibrium.md).

## See it move

::: {.content-visible when-format="pdf"}
![The example. The budget line through the endowment touches both indifference curves at the equilibrium, which lies on the contract curve, inside the core.](../../figures/11-edgeworth.png)
:::

::: {.content-visible when-format="html" .column-page-right}
<iframe class="app tall" src="../../apps/11-edgeworth/" loading="lazy" title="Edgeworth box app"></iframe>
<p class="app-links"><a href="../../apps/11-edgeworth/" target="_blank">Open the app full screen</a> <a href="../../apps/11-edgeworth/edit/" target="_blank">See and edit its code</a></p>
:::

**Try this.**

1. Give consumer 1 a stronger taste for good 1 ($\alpha_1 \to 0.8$). Good 1 becomes relatively dearer.
2. Move the endowment along the budget line. The price and the equilibrium allocation do not change. Why?
3. Make both consumers identical. The contract curve becomes the diagonal of the box.

## Check yourself

<details class="solution"><summary>Why is a Walrasian equilibrium allocation always in the core (two consumers)?</summary>

Each consumer could have kept their endowment (it is affordable), so they are at least as well off. And at the
equilibrium both MRSs equal $p_1/p_2$, so the indifference curves are tangent: it is on the contract curve.
J&R prove the general version: every Walrasian allocation is in the core.

</details>
