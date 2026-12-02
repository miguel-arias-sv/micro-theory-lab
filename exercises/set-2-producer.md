# Exercise set 2 · Producer theory {#sec-set2}

Each exercise has numbered **steps**, a **shortcut** box with the only theory you need, a **what changes if** box with variations, and a folded **solution**. Try the steps first, then open the solution.

## Exercise 1 of 6 · Cost function, constant returns

$$y=x_1^{\alpha}x_2^{1-\alpha},\qquad 0<\alpha<1$$

Find the cost function $c(w_1,w_2,y)$ and the conditional input demands. Show that long-run average cost (LAC) and long-run marginal cost (LMC) are constant and equal.

**Step 1.** Call total cost $c$. Write the spending on each input.

$$w_1x_1=\alpha\,c\qquad\qquad w_2x_2=(1-\alpha)\,c$$

::: {.callout-tip title="Shortcut"}
**Cobb-Douglas = each input gets its exponent's share of total cost.** It is the same rule as for the consumer.
Solve for total cost $c$ first. Don't carry $x_1$ through roots and exponents.
:::

**Step 2.** So $x_1=\dfrac{\alpha c}{w_1}$ and $x_2=\dfrac{(1-\alpha)c}{w_2}$. Put both into the technology. $c^{\alpha}c^{1-\alpha}=c$ comes out.

$$y=c\left(\frac{\alpha}{w_1}\right)^{\alpha}\left(\frac{1-\alpha}{w_2}\right)^{1-\alpha}$$

**Step 3.** Solve for $c$: flip the two brackets.

**Step 4.** Conditional demands: put $c$ back into Step 2.

**Step 5.** $LAC=c/y$ and $LMC=\partial c/\partial y$. Both are the bracket in front of $y$.

::: {.callout-tip title="Shortcut"}
Constant returns ⇒ cost is $y$ times the cost of one unit. So LAC = LMC = cost of one unit, with no $y$ in it.
:::

::: {.callout-note title="What changes if..."}
- **Returns not constant**, $y=x_1^{\alpha}x_2^{\beta}$: shares become $\frac{\alpha}{\alpha+\beta}$ and $\frac{\beta}{\alpha+\beta}$, and
  $c=(\alpha+\beta)\left[y\left(\frac{w_1}{\alpha}\right)^{\alpha}\left(\frac{w_2}{\beta}\right)^{\beta}\right]^{\frac{1}{\alpha+\beta}}$.
  If $\alpha+\beta<1$, marginal cost **rises** with $y$. If $\alpha+\beta>1$, it falls.
- **Short run** (one input fixed): Exercise 3.
:::

<details class="solution"><summary>Solution</summary>

$$c(w_1,w_2,y)=y\left(\frac{w_1}{\alpha}\right)^{\alpha}\left(\frac{w_2}{1-\alpha}\right)^{1-\alpha}$$

$$x_1(w,y)=y\left(\frac{\alpha\,w_2}{(1-\alpha)\,w_1}\right)^{1-\alpha}\qquad x_2(w,y)=y\left(\frac{(1-\alpha)\,w_1}{\alpha\,w_2}\right)^{\alpha}$$

$$LAC=LMC=\left(\frac{w_1}{\alpha}\right)^{\alpha}\left(\frac{w_2}{1-\alpha}\right)^{1-\alpha}\quad\text{(no } y\text{: constant and equal)}$$

</details>

\newpage

## Exercise 2 of 6 · A special case: $y=\sqrt{x_1}\sqrt{x_2}$

Derive the cost function and show $LAC=LMC$, constant. Then the numbers: $w=(4,9)$, $y=10$.

**Step 1.** Both exponents are $\tfrac12$: spend the same on each input.

$$w_1x_1=w_2x_2=\frac{c}{2}$$

**Step 2.** Put $x_1=\dfrac{c}{2w_1}$ and $x_2=\dfrac{c}{2w_2}$ into the technology. Write $\sqrt{x_1}\sqrt{x_2}=\sqrt{x_1x_2}$: one root only.

$$y=\sqrt{\frac{c}{2w_1}\cdot\frac{c}{2w_2}}=\frac{c}{2\sqrt{w_1w_2}}$$

**Step 3.** Solve for $c$. Then the demands from Step 1.

**Step 4.** Numbers.

::: {.callout-tip title="Shortcut"}
This is Exercise 1 with $\alpha=\tfrac12$. Many problems are a general result with a small change, so check your answer against the general formula.
:::

<details class="solution"><summary>Solution</summary>

$$c(w_1,w_2,y)=2\sqrt{w_1w_2}\;y\qquad x_1=\sqrt{\frac{w_2}{w_1}}\;y\qquad x_2=\sqrt{\frac{w_1}{w_2}}\;y$$

$$LAC=LMC=2\sqrt{w_1w_2}$$

Numbers: $c=2\cdot6\cdot10=120$, $\ x_1=\tfrac32\cdot10=15$, $\ x_2=\tfrac23\cdot10=\tfrac{20}{3}$, $\ LAC=LMC=12$.
Checks: $4\cdot15+9\cdot\tfrac{20}{3}=60+60=120$ $\checkmark$ and $\sqrt{15\cdot\tfrac{20}{3}}=\sqrt{100}=10$ $\checkmark$.

</details>

\newpage

## Exercise 3 of 6 · Short-run cost function (variation)

$y=x_1^{\alpha}\bar{x}_2^{\,1-\alpha}$, where $x_2$ is **fixed** at $\bar{x}_2$. Find the short-run cost function.
Then compare with the long run: $\alpha=\tfrac12$, $\bar{x}_2=4$, $w_1=w_2=1$, at $y=4$ and at $y=8$.

**Step 1.** Nothing to choose. The technology alone tells you how much $x_1$ is needed. Divide by $\bar{x}_2^{\,1-\alpha}$, then raise to $\frac1\alpha$.

$$x_1=\left(\frac{y}{\bar{x}_2^{\,1-\alpha}}\right)^{1/\alpha}$$

::: {.callout-tip title="Shortcut"}
**Short run with one free input: no tangency and no derivative.** One input and one equation.
The fixed input still costs money: $w_2\bar{x}_2$ is a **fixed cost**.
:::

**Step 2.** Short-run cost $=w_1x_1+w_2\bar{x}_2$.

**Step 3.** Numbers. Short run: $y=2\sqrt{x_1}$, so $x_1=\dfrac{y^2}{4}$. Long run (Exercise 2): $c=2y$.

::: {.callout-note title="What changes if..."}
| | Long run | Short run |
|---|---|---|
| Inputs chosen | both | only $x_1$ |
| Method | spending shares | technology alone |
| Fixed cost | none | $w_2\bar{x}_2$ |
| Marginal cost (here) | constant, 2 | rising, $y/2$ |

Short-run cost is never below long-run cost. They are equal at the $y$ for which $\bar{x}_2$ is exactly what the long run would choose.
:::

<details class="solution"><summary>Solution</summary>

$$c_{SR}(w_1,w_2,y;\bar{x}_2)=w_1\left(\frac{y}{\bar{x}_2^{\,1-\alpha}}\right)^{1/\alpha}+w_2\bar{x}_2$$

Numbers: $c_{SR}=\dfrac{y^2}{4}+4$ and $c_{LR}=2y$.

At $y=4$: $c_{SR}=4+4=8=c_{LR}$. Here $\bar{x}_2=4$ is the long-run choice, $\sqrt{w_1/w_2}\cdot4=4$.

At $y=8$: $c_{SR}=16+4=20>c_{LR}=16$.

</details>

\newpage

## Exercise 4 of 6 · Long-run profit function

$$y=x_1^{\alpha}x_2^{\beta},\qquad \alpha+\beta<1$$

Find the profit function $\pi(p,w_1,w_2)$. Numbers: $\alpha=\tfrac14$, $\beta=\tfrac12$, $w=(1,2)$, $p=16$.

**Step 1.** Revenue-share rule for each input:

$$w_1x_1=\alpha\,p\,y\qquad\qquad w_2x_2=\beta\,p\,y$$

::: {.callout-tip title="Shortcut"}
**Multiply each first-order condition by its input.** $\ \alpha p x_1^{\alpha-1}x_2^{\beta}=w_1$, times $x_1$, gives $\alpha p y=w_1x_1$.
Only the power rule is used, and nothing is solved with fractional exponents.
:::

**Step 2.** Profit in one line: $\ \pi=py-w_1x_1-w_2x_2=(1-\alpha-\beta)\,p\,y$.

**Step 3.** Output: put $x_1=\dfrac{\alpha py}{w_1}$ and $x_2=\dfrac{\beta py}{w_2}$ into the technology, then divide by $y^{\alpha+\beta}$.

$$y^{1-\alpha-\beta}=\left(\frac{\alpha p}{w_1}\right)^{\alpha}\left(\frac{\beta p}{w_2}\right)^{\beta}$$

**Step 4.** Raise to $\frac{1}{1-\alpha-\beta}$. Put $y$ into Step 2.

::: {.callout-note title="What changes if..."}
- **Constant returns, $\alpha+\beta=1$**: there is no interior maximum. If $p$ is below the cost of one unit, the firm produces 0. If $p$ equals it, any output gives profit 0. If $p$ is above it, profit is unbounded. That is why problems use decreasing returns or the **short run** (Exercise 5).
- **Check, if asked (Hotelling):** $\partial\pi/\partial p=y$.
:::

<details class="solution"><summary>Solution</summary>

$$y(p,w)=\left[\left(\frac{\alpha p}{w_1}\right)^{\alpha}\left(\frac{\beta p}{w_2}\right)^{\beta}\right]^{\frac{1}{1-\alpha-\beta}}$$

$$\pi(p,w_1,w_2)=(1-\alpha-\beta)\;p^{\frac{1}{1-\alpha-\beta}}\left(\frac{\alpha}{w_1}\right)^{\frac{\alpha}{1-\alpha-\beta}}\left(\frac{\beta}{w_2}\right)^{\frac{\beta}{1-\alpha-\beta}}$$

Numbers: $y^{1/4}=4^{1/4}\cdot4^{1/2}$, so $y=4^3=64$. Then $x_1=\tfrac14\cdot16\cdot64=256$, $x_2=\tfrac12\cdot16\cdot64/2=256$, and $\pi=\tfrac14\cdot16\cdot64=256$.
Check: $16\cdot64-256-2\cdot256=256$ $\checkmark$.

</details>

\newpage

## Exercise 5 of 6 · Short-run profit function

$$y=x_1^{\alpha}\bar{x}_2^{\,1-\alpha},\qquad 0<\alpha<1,\ \bar{x}_2>0\ \text{fixed}$$

Derive the short-run profit function. Numbers: $\alpha=\tfrac12$, $p=4$, $w_1=w_2=1$, $\bar{x}_2=4$.

**Step 1.** Write profit. Only $x_1$ is chosen. $w_2\bar{x}_2$ is a fixed cost: it lowers profit but does not change the choice.

$$\pi=p\,x_1^{\alpha}\bar{x}_2^{\,1-\alpha}-w_1x_1-w_2\bar{x}_2$$

**Step 2.** One first-order condition (power rule only; $p$, $w_1$, $\bar{x}_2$ are just numbers):

$$\alpha\,p\,x_1^{\alpha-1}\bar{x}_2^{\,1-\alpha}=w_1$$

**Step 3.** Multiply by $x_1$: $\ w_1x_1=\alpha\,p\,y$. So $\ \pi=(1-\alpha)\,p\,y-w_2\bar{x}_2$.

::: {.callout-tip title="Shortcut"}
Same trick as Exercise 4, with one input. Profit = the share of revenue left over minus the fixed cost.
:::

**Step 4.** Output: put $x_1=\dfrac{\alpha py}{w_1}$ into the technology, divide by $y^{\alpha}$, raise to $\frac{1}{1-\alpha}$.

$$y=\left(\frac{\alpha p}{w_1}\right)^{\frac{\alpha}{1-\alpha}}\bar{x}_2$$

**Step 5.** Put $y$ into Step 3.

::: {.callout-note title="What changes if..."}
| | Long run (Ex. 4) | Short run (Ex. 5) |
|---|---|---|
| Revenue-share lines | two | one |
| Profit | $(1-\alpha-\beta)py$ | $(1-\alpha)py-w_2\bar{x}_2$ |
| Can profit be negative? | no (can shut down) | yes (fixed cost is paid anyway) |
| Needs $\alpha+\beta<1$? | yes | no; $\alpha<1$ is enough |
:::

<details class="solution"><summary>Solution</summary>

$$\pi(p,w_1,w_2;\bar{x}_2)=(1-\alpha)\,p\left(\frac{\alpha p}{w_1}\right)^{\frac{\alpha}{1-\alpha}}\bar{x}_2-w_2\bar{x}_2$$

An equivalent way to write it is $(1-\alpha)\,\alpha^{\frac{\alpha}{1-\alpha}}\,p^{\frac{1}{1-\alpha}}\,w_1^{\frac{\alpha}{\alpha-1}}\,\bar{x}_2-w_2\bar{x}_2$. It is the same thing.

Input demand: $\ x_1=\left(\dfrac{\alpha p}{w_1}\right)^{\frac{1}{1-\alpha}}\bar{x}_2$.

Numbers: $\frac{\alpha p}{w_1}=2$, so $y=2\cdot4=8$, $x_1=4\cdot4=16$, and $\pi=\tfrac12\cdot4\cdot8-4=12$. Check: $32-16-4=12$ $\checkmark$.

</details>

\newpage

## Exercise 6 of 6 · Proof: two routes to maximum profit

$c(w,y)$ is the cost function of $f$. $y^*$ solves (1) $\max_{y\ge0}\ py-c(w,y)$, and $x^*$ solves (2) $\max_{x\ge0}\ pf(x)-w\cdot x$.

(a) Show $\hat y=f(x^*)$ solves (1). (b) Show: if $c(w,y^*)=w\cdot\hat x$ and $y^*=f(\hat x)$, then $\hat x$ solves (2). (c) Show $py^*-c(w,y^*)=pf(x^*)-w\cdot x^*$.

::: {.callout-tip title="Shortcut"}
**Two facts do everything:**
(F1) $c(w,f(x))\le w\cdot x$ for any $x$: $x$ is one way to make $f(x)$, and $c$ is the cheapest way.
(F2) An optimal choice is at least as good as any other choice.
:::

**Step 1 (a).** Take any $y\ge0$ and let $x^y$ be its cheapest bundle, so $c(w,y)=w\cdot x^y$ and $f(x^y)\ge y$. Chain:
$py-c(w,y)\le pf(x^y)-w\cdot x^y$, which by (F2) is $\le pf(x^*)-w\cdot x^*$, which by (F1) is $\le p\hat y-c(w,\hat y)$.

**Step 2 (b).** Take any $x\ge0$. Chain: by (F1) $pf(x)-w\cdot x\le pf(x)-c(w,f(x))$. By (F2) that is $\le py^*-c(w,y^*)$, which equals $pf(\hat x)-w\cdot\hat x$.

**Step 3 (c).** By (b), $\hat x$ and $x^*$ both solve (2), so they give the same profit.

<details class="solution"><summary>Solution</summary>

**(a)** For any $y\ge0$:
$py-c(w,y)\le pf(x^y)-w\cdot x^y\le pf(x^*)-w\cdot x^*\le p\hat y-c(w,\hat y)$.
The first $\le$ holds because $f(x^y)\ge y$ and $c(w,y)=w\cdot x^y$. The second is (F2) for problem (2). The third is (F1) with $\hat y=f(x^*)$. So $\hat y$ solves (1). ∎

**(b)** For any $x\ge0$:
$pf(x)-w\cdot x\le pf(x)-c(w,f(x))\le py^*-c(w,y^*)=pf(\hat x)-w\cdot\hat x$.
The first $\le$ is (F1). The second is (F2) for problem (1). The $=$ uses the two hypotheses. So $\hat x$ solves (2). ∎

**(c)** By (b), $\hat x$ solves (2), and so does $x^*$. Two solutions of the same problem give the same value:
$pf(x^*)-w\cdot x^*=pf(\hat x)-w\cdot\hat x=py^*-c(w,y^*)$. ∎

</details>
