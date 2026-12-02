# Exercise set 3 · General equilibrium in exchange economies {#sec-set3}

Each exercise has numbered **steps**, a **shortcut** box with the only theory you need, a **what changes if** box with variations, and a folded **solution**. Try the steps first, then open the solution.

## Exercise 1 of 6 · Walrasian equilibrium

$$u^1=\sqrt{x_1}\sqrt{x_2},\quad e^1=(18,4)\qquad\qquad u^2=x_1^{1/3}x_2^{2/3},\quad e^2=(3,6)$$

Find a Walrasian equilibrium and the equilibrium allocation.

**Step 1.** Total endowment, the size of the Edgeworth box: $(18+3,\ 4+6)=(21,10)$.

**Step 2.** Each consumer's income is the value of their endowment: $\ p\cdot e^1=18p_1+4p_2$, $\ p\cdot e^2=3p_1+6p_2$.

**Step 3.** Demands for good 1 (spending share × income ÷ price):

$$x_1^1=\frac{\tfrac12(18p_1+4p_2)}{p_1}\qquad\qquad x_1^2=\frac{\tfrac13(3p_1+6p_2)}{p_1}$$

**Step 4.** Set $p_2=1$. Clear **one** market: $\ x_1^1+x_1^2=21$.

::: {.callout-tip title="Shortcut"}
**Only relative prices matter**, so set $p_2=1$ (homogeneity of degree 0). The answer is any multiple of $p^*$.
**Walras' law:** with 2 goods, if market 1 clears, market 2 clears too. So write one equation, not two.
:::

**Step 5.** Multiply through by $6p_1$ and solve for $p_1$.

**Step 6.** Put the prices into all four demands.

**Step 7.** Check: each consumer is better off than at their endowment.

::: {.callout-note title="What changes if..."}
**Why is good 1 cheaper?** Two sources: **tastes** (consumer 2 prefers good 2) and **supply** (21 units of good 1 but only 10 of good 2).
:::

<details class="solution"><summary>Solution</summary>

Step 5: $3(18p_1+4)+2(3p_1+6)=126p_1$, so $60p_1+24=126p_1$ and $p_1=\dfrac{24}{66}=\dfrac{4}{11}$.

**Walrasian equilibrium:** $p^*=\left(\tfrac{4}{11},\,1\right)$, or any multiple, e.g. $(4,11)$.

Incomes: $p\cdot e^1=\tfrac{116}{11}$, $p\cdot e^2=\tfrac{78}{11}$.

**Allocation:** $\ x^1=\left(\tfrac{29}{2},\ \tfrac{58}{11}\right)\approx(14.5,\ 5.27)$, $\ x^2=\left(\tfrac{13}{2},\ \tfrac{52}{11}\right)\approx(6.5,\ 4.73)$. Totals: 21 and 10 $\checkmark$.

**Check:** $u^1=\sqrt{14.5\cdot\tfrac{58}{11}}\approx8.74>\sqrt{18\cdot4}\approx8.49$ and $u^2\approx5.26>3^{1/3}6^{2/3}\approx4.76$ $\checkmark$.

</details>

\newpage

## Exercise 2 of 6 · Same economy, disguised utilities (after J&R exercise 5.11 (c))

$$u^1=(x_1x_2)^2,\quad e^1=(18,4)\qquad\qquad u^2=\ln x_1+2\ln x_2,\quad e^2=(3,6)$$

Find a Walrasian equilibrium and the equilibrium allocation.

**Step 1.** Rewrite both utilities in Cobb-Douglas form.

$$(x_1x_2)^2=\left(x_1^{1/2}x_2^{1/2}\right)^4\qquad\qquad \ln x_1+2\ln x_2=3\ln\left(x_1^{1/3}x_2^{2/3}\right)$$

::: {.callout-tip title="Shortcut"}
**An increasing transformation (a power, a log, times a positive number) does not change choices.**
Same indifference curves, so the same demands and the same equilibrium. This is exactly Exercise 1.
:::

**Step 2.** Write one sentence saying so, then copy the method of Exercise 1.

**Step 3.** Do the utility check with the **original** utilities. The direction of "better off" cannot change.

::: {.callout-note title="What changes if..."}
If a utility looks strange, first try to see a Cobb-Douglas inside it. Powers and logs are the usual disguises.
:::

<details class="solution"><summary>Solution</summary>

Same as Exercise 1: $p^*=\left(\tfrac{4}{11},\,1\right)$; $\ x^1=\left(\tfrac{29}{2},\ \tfrac{58}{11}\right)$, $\ x^2=\left(\tfrac{13}{2},\ \tfrac{52}{11}\right)$.

Check in the original utilities: $u^1\approx5845>(18\cdot4)^2=5184$ and $u^2\approx4.98>\ln3+2\ln6\approx4.68$ $\checkmark$.

</details>

\newpage

## Exercise 3 of 6 · Pareto-efficient allocations (J&R 5.11 (a))

Same economy as Exercise 2. Characterise the set of Pareto-efficient allocations.

Write consumer 1's bundle as $(a,b)$. Consumer 2 gets the rest: $(21-a,\ 10-b)$.

**Step 1.** Each consumer's MRS. Use the Cobb-Douglas forms from Exercise 2.

::: {.callout-tip title="Shortcut"}
**Cobb-Douglas MRS, no derivatives:** for $x_1^{a}x_2^{b}$, $\ MRS=\dfrac{a}{b}\cdot\dfrac{x_2}{x_1}$.
:::

$$MRS^1=\frac{b}{a}\qquad\qquad MRS^2=\frac{1}{2}\cdot\frac{10-b}{21-a}$$

**Step 2.** Efficiency inside the box: $MRS^1=MRS^2$. Cross-multiply.

**Step 3.** Solve for $b$ as a function of $a$. That is the contract curve.

**Step 4.** Check: the curve goes from $0^1=(0,0)$ to $0^2=(21,10)$, and the equilibrium of Exercise 2 is on it.

::: {.callout-note title="What changes if..."}
**No derivatives possible** (Leontief, perfect substitutes): the tangency rule does not apply; see Exercise 6.
:::

<details class="solution"><summary>Solution</summary>

Step 2: $2b(21-a)=a(10-b)$, so $42b-ab=10a$ and $b(42-a)=10a$.

**Pareto set:** $\ x^1=\left(a,\ \dfrac{10a}{42-a}\right)$, $\ x^2=\left(21-a,\ 10-\dfrac{10a}{42-a}\right)$, for $0\le a\le21$.

Ends: $a=0$ gives $b=0$, and $a=21$ gives $b=10$ $\checkmark$. Equilibrium: $a=14.5$ gives $b=\dfrac{145}{27.5}=\dfrac{58}{11}$ $\checkmark$, so it is on the curve.

</details>

\newpage

## Exercise 4 of 6 · The core, and "the equilibrium is in the core" (J&R 5.11 (b) and (d))

Same economy. (b) Characterise the core. (d) Verify the Walrasian allocation is in the core.

::: {.callout-tip title="Shortcut"}
**With two consumers, core = Pareto set + each consumer at least as well off as at the endowment.**
Compare with the simplest form of each utility: $x_1x_2$ for consumer 1 and $x_1x_2^2$ for consumer 2.
:::

**Step 1.** Consumer 1, on the contract curve: $\ a\cdot\dfrac{10a}{42-a}\ge18\cdot4=72$. This gives $10a^2+72a-3024\ge0$. Solve with the quadratic formula.

**Step 2.** Consumer 2: $\ (21-a)(10-b)^2\ge3\cdot6^2=108$. On the curve, $10-b=\dfrac{20(21-a)}{42-a}$, so the condition is

$$400\,(21-a)^3\ge108\,(42-a)^2$$

**Step 3.** Find the largest $a$ that passes by trying numbers: $a=15$, $15.2$, $15.5$.

::: {.callout-tip title="Shortcut"}
By hand, a cubic like this is solved by trying values, not by a formula. Say so in one line.
:::

**Step 4 (d).** The equilibrium allocation is on the contract curve (Exercise 3). Both consumers are better off than at the endowment (Exercise 1, Step 7). So it is in the core. You can also check $14.5\in[14.16,\ 15.21]$.

<details class="solution"><summary>Solution</summary>

Step 1: $a\ge\dfrac{-18+6\sqrt{219}}{5}\approx14.16$.

Step 3: $a=15$: $86400\ge78732$ $\checkmark$. $\ a=15.2$: $78045\ge77570$ $\checkmark$. $\ a=15.5$: $66550<75843$ $\times$. So $a\le\approx15.21$.

**Core:** the contract-curve allocations $x^1=\left(a,\ \tfrac{10a}{42-a}\right)$, $x^2=(21-a,\ 10-\tfrac{10a}{42-a})$ with $14.16\le a\le15.21$.

**(d)** The equilibrium has $a=14.5$, inside $[14.16,\ 15.21]$, so it is in the core $\checkmark$.

</details>

\newpage

## Exercise 5 of 6 · A new economy (variation: different tastes and endowments)

$$u^1=x_1^{1/4}x_2^{3/4},\quad e^1=(10,0)\qquad\qquad u^2=x_1^{1/2}x_2^{1/2},\quad e^2=(0,10)$$

Find the Walrasian equilibrium and the allocation. Then: what if $e^1=e^2=(5,5)$?

**Step 1.** Box size $(10,10)$. Incomes: $10p_1$ and $10p_2$. Set $p_2=1$.

**Step 2.** Demands for good 1: $\ x_1^1=\dfrac{\tfrac14\cdot10p_1}{p_1}$, $\ x_1^2=\dfrac{\tfrac12\cdot10}{p_1}$.

**Step 3.** Clear market 1: $x_1^1+x_1^2=10$.

**Step 4.** Allocation. Check market 2 adds up to 10 (Walras' law, as a free check).

**Step 5.** New endowments $(5,5)$ each: incomes $5p_1+5$ each. Redo Step 3.

::: {.callout-note title="What changes if..."}
**What moves the price?** Consumer 1 owns all of good 1 but spends only $\tfrac14$ of income on it, so good 1 is offered eagerly and its price falls. When endowments become equal, the price ratio changes even though tastes did not.
:::

<details class="solution"><summary>Solution</summary>

Step 3: $2.5+\dfrac{5}{p_1}=10$, so $p_1=\dfrac{2}{3}$. **Equilibrium:** $p^*=\left(\tfrac23,\,1\right)$, or $(2,3)$.

**Allocation:** $x^1=\left(2.5,\ \tfrac34\cdot\tfrac{20}{3}\right)=(2.5,\ 5)$ and $x^2=\left(\dfrac{5}{2/3},\ 5\right)=(7.5,\ 5)$. Market 2: $5+5=10$ $\checkmark$.

Better off: $u^1>0=u^1(e^1)$ and $u^2=\sqrt{37.5}\approx6.12>0$ $\checkmark$.

**With $e^1=e^2=(5,5)$:** $\left(\tfrac14+\tfrac12\right)\dfrac{5p_1+5}{p_1}=10$, so $15p_1+15=40p_1$ and $p_1=\dfrac35$.

</details>

\newpage

## Exercise 6 of 6 · No derivatives: perfect substitutes meets Leontief

$$u^1=x_1+x_2,\quad e^1=(10,0)\qquad\qquad u^2=\min\{x_1,x_2\},\quad e^2=(0,6)$$

(a) Pareto-efficient allocations. (b) Walrasian equilibrium and allocation.

**Step 1 (a).** Consumer 2 only values matched pairs. Any extra of one good is wasted on them, so it should go to consumer 1, who values every unit.

::: {.callout-tip title="Shortcut"}
**Leontief consumer: efficient allocations put them at a kink, $x_1^2=x_2^2$.** Perfect-substitutes consumer: they buy only the cheaper good, unless the price ratio equals their MRS.
:::

**Step 2 (b).** Try $p_1<p_2$: consumer 1 buys only good 1, all 10 units, but consumer 2 also wants some of it. Excess demand.

**Step 3.** Try $p_1>p_2$: consumer 1 spends $10p_1$ on good 2 and wants more than 10 units, but only 6 exist. Excess demand.

**Step 4.** So $p_1=p_2$. Set both to 1. Consumer 2 buys equal amounts with income 6. Consumer 1 takes what is left.

::: {.callout-note title="What changes if..."}
**If $u^1=x_1+2x_2$:** consumer 1's MRS is $\tfrac12$, so $p_1/p_2=\tfrac12$. With $p=(1,2)$, consumer 2's income is 12 and they buy $(4,4)$. Consumer 1 gets $(6,2)$, which costs $6+4=10$ = their income $\checkmark$.
:::

<details class="solution"><summary>Solution</summary>

**(a)** $x^2=(k,k)$ and $x^1=(10-k,\ 6-k)$, for $0\le k\le6$.

**(b)** $p^*=(1,1)$, or any multiple. Consumer 2: $(3,3)$. Consumer 1: $(7,3)$, which costs $10$ = their income, and they don't mind which good.
Totals $(10,6)$ $\checkmark$. Check: $u^1=10=u^1(e^1)$ (not worse) and $u^2=3>0$ $\checkmark$. The allocation has the form in (a) with $k=3$.

</details>
