# Why theory, now that we have AI {#sec-why}

**Short version: AI drafts, theory verifies.**

Language models can now produce a derivation, a demand function or a whole problem set in seconds. That makes the
**production** of economics material cheap. It does not make it **right**. A plausible-looking expenditure function with
a wrong exponent reads exactly like a correct one. What separates them is theory: the handful of properties every
correct answer must have.

## Theorems are test cases

Every structural result in this course is a check that any claimed answer must pass:

| If someone (or something) hands you... | It must satisfy... | Lesson |
|---|---|---|
| a Marshallian demand $x(p,y)$ | budget balancedness, homogeneity of degree zero, a symmetric negative semidefinite Slutsky matrix | 2, 4 |
| an indirect utility $v(p,y)$ | Roy's identity reproduces the demand | 3 |
| an expenditure function $e(p,u)$ | concave and homogeneous of degree one in $p$; Shephard's lemma; $e(p, v(p,y)) = y$ | 3, 4 |
| a cost function $c(w,y)$ | Shephard's lemma; long-run cost never above short-run cost | 8 |
| a profit function $\pi(p,w)$ | convex; Hotelling's lemma gives supply and input demands | 9 |
| an equilibrium price | excess demand is zero; Walras' law holds at every price | 11, 12 |

This site takes that literally. Every formula lives in one Python package, `microlab`, and an automated test suite
checks each closed form against these theorems on random parameter values, and against brute-force numerical
optimisation. The interactive apps show the same checks live: move a slider and the table of theorems stays green.
If a formula were wrong, a row would turn red.

## How this site was made

Being open about the process is part of the point.

1. **Sources to text.** The relevant chapters of the textbook and course material were converted from PDF to Markdown with
   [BetterMarkItDown](https://github.com/miguel-arias-sv/BetterMarkItDown), a MarkItDown and vision-model pipeline, for private study.
   Those transcriptions are **not** published here: the book is copyrighted. This site only cites it.
2. **Drafting with an AI assistant.** The lesson text, the Python package, the apps and the tests were drafted with
   Claude (Anthropic) in a long working session, starting from worked exercise sets written while studying.
3. **Verification by theory, then by people.** Every formula is tested against the theorems above, and the worked
   numbers in the lessons and exercise sets are test cases too. The text is open for professors and students to check:
   corrections are welcome as issues on the repository.

## What professors get out of it

- **Graphs that move in class.** Ask students to predict what happens before you move the slider.
- **Less time on typesetting, more on ideas.** A new lesson is one Markdown file and, if needed, one short app.
- **Exercises students can check themselves.** The notebooks run every formula; a wrong derivation disagrees with the code.
- **A model for the course's own use of AI.** Students will use these tools anyway. Theory is what lets them check the output.
