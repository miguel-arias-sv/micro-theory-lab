# Exercise set 1 · Consumer theory {#sec-set1}

Each exercise has numbered **steps**, a **shortcut** box with the only theory you need, a **what changes if** box with variations, and a folded **solution**. Try the steps first, then open the solution.

## Exercise 1 of 6 · Cobb-Douglas demand

$$u(x_1,x_2)=A\,x_1^{\alpha}x_2^{1-\alpha},\qquad 0<\alpha<1,\ A>0$$

Find the Marshallian demands $x_1^*(p,y)$ and $x_2^*(p,y)$.

**Step 1.** Read the exponents: $\alpha$ on good 1, $1-\alpha$ on good 2. They add up to 1.

::: {.callout-tip title="Shortcut"}
**Cobb-Douglas = spend the exponent's share of income on each good.** No Lagrangian.
The constant $A$ never matters.
:::

**Step 2.** Write the spending on each good.

$$p_1x_1=\alpha\,y$$

$$p_2x_2=(1-\alpha)\,y$$

**Step 3.** Divide each line by its price.

::: {.callout-note title="What changes if..."}
- **Exponents don't add to 1**, $u=x_1^{a}x_2^{b}$: the shares are $\frac{a}{a+b}$ and $\frac{b}{a+b}$.
- **Log form**, $u=a\ln x_1+b\ln x_2$: same shares $\frac{a}{a+b}$ and $\frac{b}{a+b}$ (it is Cobb-Douglas in disguise).
- **Income from an endowment** (general equilibrium, Set 3): replace $y$ by $p_1e_1+p_2e_2$.
- **If the question says "use the Lagrangian"**: the two first-order conditions divided give
  $\frac{\alpha}{1-\alpha}\cdot\frac{x_2}{x_1}=\frac{p_1}{p_2}$, so $p_2x_2=\frac{1-\alpha}{\alpha}p_1x_1$; put that in the budget. Same answer.
:::

<details class="solution"><summary>Solution</summary>

$$x_1^*(p,y)=\frac{\alpha\,y}{p_1}\qquad\qquad x_2^*(p,y)=\frac{(1-\alpha)\,y}{p_2}$$

Check: $p_1x_1^*+p_2x_2^*=\alpha y+(1-\alpha)y=y$. The whole budget is spent. No $A$, no $\lambda$ in the answer.

</details>

\newpage

## Exercise 2 of 6 · Indirect utility, expenditure function, Hicksian demand (Cobb-Douglas)

Same utility: $u=A\,x_1^{\alpha}x_2^{1-\alpha}$. Find (a) $v(p,y)$, (b) $e(p,u)$, (c) $x_1^h(p,u)$ and $x_2^h(p,u)$.

**Step 1 (a).** Put the demands of Exercise 1 into $u$.

$$v=A\left(\frac{\alpha y}{p_1}\right)^{\alpha}\left(\frac{(1-\alpha)y}{p_2}\right)^{1-\alpha}$$

**Step 2.** Pull $y$ out: $y^{\alpha}\cdot y^{1-\alpha}=y$.

**Step 3 (b).** Set $v(p,e)=u$ and solve for $e$.

::: {.callout-tip title="Shortcut"}
**Duality:** the least money needed to reach utility $u$ is the income whose best utility is $u$.
So invert $v$, no new minimization problem.
:::

**Step 4 (c).** Hicksian demand = Marshallian demand with income $e(p,u)$: $\ x_1^h=\dfrac{\alpha\,e(p,u)}{p_1}$.

::: {.callout-tip title="Shortcut"}
Using the spending share again avoids taking $\partial e/\partial p_1$ (Shephard's lemma). Both give the same thing.
:::

::: {.callout-note title="What changes if..."}
- **Roy's identity** check, if asked: $x_1^*=-\dfrac{\partial v/\partial p_1}{\partial v/\partial y}$. Here $\dfrac{\alpha v/p_1}{v/y}=\dfrac{\alpha y}{p_1}$ $\checkmark$.
:::

<details class="solution"><summary>Solution</summary>

$$v(p,y)=A\left(\frac{\alpha}{p_1}\right)^{\alpha}\left(\frac{1-\alpha}{p_2}\right)^{1-\alpha}y$$

$$e(p,u)=\frac{u}{A}\left(\frac{p_1}{\alpha}\right)^{\alpha}\left(\frac{p_2}{1-\alpha}\right)^{1-\alpha}$$

$$x_1^h(p,u)=\frac{u}{A}\left(\frac{\alpha\,p_2}{(1-\alpha)\,p_1}\right)^{1-\alpha}\qquad x_2^h(p,u)=\frac{u}{A}\left(\frac{(1-\alpha)\,p_1}{\alpha\,p_2}\right)^{\alpha}$$

Number check ($A=2$, $\alpha=\tfrac14$, $p=(1,3)$, $y=40$): demands $(10,10)$, $v=20$, and $e(p,20)=40$ = the income $\checkmark$.

</details>

\newpage

## Exercise 3 of 6 · CES expenditure function and Hicksian demand

$$u(x_1,x_2)=\left(x_1^{\rho}+x_2^{\rho}\right)^{1/\rho},\qquad 0\neq\rho<1$$

Find $e(p,u)$, $x_1^h(p,u)$ and $x_2^h(p,u)$.

**Step 1.** Name one number once: $\ r=\dfrac{\rho}{\rho-1}$.

::: {.callout-tip title="Shortcut"}
With $r$, every exponent in the answer is short. Two facts you will use: $\ \dfrac{1}{\rho-1}=r-1\ $ and $\ -\dfrac{1}{\rho}=\dfrac1r-1$.
:::

**Step 2.** Tangency: $MRS=\dfrac{p_1}{p_2}$, with

$$MRS=\left(\frac{x_1}{x_2}\right)^{\rho-1}$$

::: {.callout-tip title="Shortcut"}
**No chain rule.** The outside power $1/\rho$ is the same in both marginal utilities, so it cancels in the ratio.
Work with $x_1^{\rho}+x_2^{\rho}$: marginal utilities $\rho x_1^{\rho-1}$ and $\rho x_2^{\rho-1}$, ratio $(x_1/x_2)^{\rho-1}$.
:::

**Step 3.** Solve the tangency for $x_2$: raise both sides to $\frac{1}{\rho-1}$.

$$x_2=x_1\left(\frac{p_2}{p_1}\right)^{r-1}$$

**Step 4.** Put it into the constraint $u^{\rho}=x_1^{\rho}+x_2^{\rho}$ and solve for $x_1$. That is $x_1^h$. By symmetry, swap 1 and 2 for $x_2^h$.

**Step 5.** $e=p_1x_1^h+p_2x_2^h$. Collect: $p_1\cdot p_1^{r-1}=p_1^{r}$.

::: {.callout-note title="What changes if..."}
- **Marshallian instead of Hicksian** (budget instead of a utility target): Exercise 4. Steps 1-3 are identical; only the constraint in Step 4 changes.
:::

<details class="solution"><summary>Solution</summary>

$$x_1^h(p,u)=u\;p_1^{\,r-1}\left(p_1^{r}+p_2^{r}\right)^{\frac1r-1}\qquad x_2^h(p,u)=u\;p_2^{\,r-1}\left(p_1^{r}+p_2^{r}\right)^{\frac1r-1}$$

$$e(p,u)=u\left(p_1^{r}+p_2^{r}\right)^{1/r},\qquad r=\frac{\rho}{\rho-1}$$

Number check ($\rho=-1$ so $r=\tfrac12$; $p=(4,1)$; $u=10$): $x^h=(15,\,30)$, $e=10\,(2+1)^2=90$. Indeed $(15^{-1}+30^{-1})^{-1}=10$ $\checkmark$.

</details>

\newpage

## Exercise 4 of 6 · CES Marshallian demand (variation of Exercise 3)

Same $u=\left(x_1^{\rho}+x_2^{\rho}\right)^{1/\rho}$, but now with income $y$. Find $x_1^*(p,y)$, $x_2^*(p,y)$. Then do the numbers: $\rho=\tfrac12$, $p=(1,2)$, $y=30$.

**Step 1.** Same $r$ and same tangency as Exercise 3:

$$x_2=x_1\left(\frac{p_2}{p_1}\right)^{r-1}$$

**Step 2.** Put it into the **budget** $p_1x_1+p_2x_2=y$:

$$x_1\left[p_1+p_2^{\,r}\,p_1^{\,1-r}\right]=y$$

**Step 3.** Factor $p_1^{1-r}$ out of the bracket: it becomes $p_1^{1-r}\left(p_1^r+p_2^r\right)$. Solve for $x_1$.

**Step 4.** Numbers: $\rho=\tfrac12$ gives $r=-1$.

::: {.callout-note title="What changes if..."}
| | Hicksian (Ex. 3) | Marshallian (Ex. 4) |
|---|---|---|
| Fixed | utility $u$ | income $y$ |
| Tangency | same | same |
| Plug into | $u^{\rho}=x_1^{\rho}+x_2^{\rho}$ | $p_1x_1+p_2x_2=y$ |
:::

<details class="solution"><summary>Solution</summary>

$$x_1^*(p,y)=\frac{p_1^{\,r-1}\,y}{p_1^{r}+p_2^{r}}\qquad\qquad x_2^*(p,y)=\frac{p_2^{\,r-1}\,y}{p_1^{r}+p_2^{r}}$$

Numbers: $p_1^r+p_2^r=1+\tfrac12=\tfrac32$. $\ x_1^*=\dfrac{1\cdot 30}{3/2}=20$, $\ x_2^*=\dfrac{\tfrac14\cdot 30}{3/2}=5$. Budget: $20+2\cdot5=30$ $\checkmark$.

Utility: $(\sqrt{20}+\sqrt5)^2=45$. Duality check: $e(p,45)=45\cdot(\tfrac32)^{-1}=30=y$ $\checkmark$.

</details>

\newpage

## Exercise 5 of 6 · Proof: convex preferences ⟺ quasi-concave utility (J&R Theorem 1.3)

$\succsim$ is complete and transitive on $\mathbb{R}^n_+$, and $u$ represents it: $x^1\succsim x^2 \iff u(x^1)\ge u(x^2)$.
Prove: $\succsim$ is convex $\iff$ $u$ is quasi-concave.

Definitions to write from memory:

- Convex: $x^1\succsim x^0 \Rightarrow tx^1+(1-t)x^0\succsim x^0$ for all $t\in[0,1]$.
- Quasi-concave: $u\left(tx^1+(1-t)x^2\right)\ge \min\{u(x^1),u(x^2)\}$ for all $x^1,x^2$, $t\in[0,1]$.

::: {.callout-tip title="Shortcut"}
**Every line is one translation, bundles ($\succsim$) ⟷ numbers ($\ge$).** Only three reasons are ever used:
"by completeness", "by convexity / quasi-concavity", "because $u$ represents $\succsim$". The mix of the two bundles is at least as good as the **worse** one.
:::

**(⇒) Step 1.** Take arbitrary $x^1,x^2$ and $t\in[0,1]$. By completeness, say $x^1\succsim x^2$ (otherwise swap names).

**Step 2.** Translate: $u(x^1)\ge u(x^2)$, so $\min\{u(x^1),u(x^2)\}=u(x^2)$.

**Step 3.** By convexity (with $x^2$ as $x^0$): $tx^1+(1-t)x^2\succsim x^2$.

**Step 4.** Translate Step 3 into numbers and combine with Step 2.

**(⇐) Step 5.** Take $x^1\succsim x^0$ and $t\in[0,1]$. Translate: $\min\{u(x^1),u(x^0)\}=u(x^0)$.

**Step 6.** By quasi-concavity: $u(tx^1+(1-t)x^0)\ge u(x^0)$. Translate back into bundles.

<details class="solution"><summary>Solution</summary>

**(⇒)** Let $x^1,x^2\in\mathbb{R}^n_+$, $t\in[0,1]$. By completeness, w.l.o.g. $x^1\succsim x^2$, so $u(x^1)\ge u(x^2)$ and $\min\{u(x^1),u(x^2)\}=u(x^2)$.
By convexity, $tx^1+(1-t)x^2\succsim x^2$; since $u$ represents $\succsim$, $u(tx^1+(1-t)x^2)\ge u(x^2)=\min\{u(x^1),u(x^2)\}$. So $u$ is quasi-concave. ∎

**(⇐)** Let $x^1\succsim x^0$, $t\in[0,1]$. Then $u(x^1)\ge u(x^0)$, so $\min\{u(x^1),u(x^0)\}=u(x^0)$.
By quasi-concavity, $u(tx^1+(1-t)x^0)\ge u(x^0)$; since $u$ represents $\succsim$, $tx^1+(1-t)x^0\succsim x^0$. So $\succsim$ is convex. ∎

Transitivity is never used.

</details>

\newpage

## Exercise 6 of 6 · Numbers: what happens when a price rises

$u=\ln x_1+\ln x_2$, prices $p=(1,4)$, income $y=16$.

(a) Demands and utility. (b) $p_1$ rises to 4. With income still 16, new demands? (c) How much income keeps the old utility at the new prices? (d) The Hicksian demand at the new prices.

**Step 1 (a).** Rewrite: $\ln x_1+\ln x_2=2\ln\left(x_1^{1/2}x_2^{1/2}\right)$. Shares $\tfrac12$, $\tfrac12$. Use the Cobb-Douglas level $x_1^{1/2}x_2^{1/2}$ as "utility".

::: {.callout-tip title="Shortcut"}
A log (or any increasing transformation) keeps the same choices. Measure utility with the simplest form, $\sqrt{x_1x_2}$.
:::

**Step 2 (b).** Same shares, new $p_1=4$.

**Step 3 (c).** For $\sqrt{x_1x_2}$ the expenditure function is $e=2u\sqrt{p_1p_2}$ (Exercise 2 with $\alpha=\tfrac12$, $A=1$).

**Step 4 (d).** $x_1^h=\dfrac{\tfrac12\,e}{p_1}$.

::: {.callout-note title="What changes if..."}
Read the answers as one story for good 1: $8 \to 4$ is the **substitution effect** (same utility, good 1 is dearer). $4\to2$ is the **income effect** (income 16 instead of the 32 needed).
:::

<details class="solution"><summary>Solution</summary>

**(a)** $x_1=\dfrac{8}{1}=8$, $\ x_2=\dfrac{8}{4}=2$. Utility level $\sqrt{8\cdot2}=4$ (in log form, $\ln 16$).

**(b)** $x_1=\dfrac{8}{4}=2$, $\ x_2=\dfrac{8}{4}=2$.

**(c)** $e=2\cdot4\cdot\sqrt{4\cdot4}=32$.

**(d)** $x_1^h=\dfrac{16}{4}=4$, $\ x_2^h=\dfrac{16}{4}=4$. Check: $\sqrt{4\cdot4}=4$ $\checkmark$, cost $4\cdot4+4\cdot4=32$ $\checkmark$.

</details>
