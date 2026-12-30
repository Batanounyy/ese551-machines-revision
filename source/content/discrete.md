=== lec1 | lectures | Lecture 1 | Propositional logic and its applications | Lecture 1, 56 slides. Rosen 1.1 and 1.2
## What the course is about
The main textbook is **Rosen, Discrete Mathematics and its Applications, 8th edition** (Epp is the second book). The course has three goals (slide 12):

- **Mathematical reasoning**: read, understand and build mathematical arguments and proofs.
- **Discrete structures**: abstract structures that represent objects and the relations between them, like **sets, relations, graphs and finite state machines**.
- **Applications and modeling**: algorithm design, cryptography, networks, AI, circuit (PCB and IC) design.

## Propositions
A **proposition** is a declarative sentence that is either **true** or **false**, not both. A simple one with no connective is an **atomic proposition**.

| Proposition (atomic) | Not a proposition |
|---|---|
| "The Eiffel Tower is in London." (F) | "Sit down!" (a command) |
| "Paris is the capital of France." (T) | "What time is it?" (a question) |
| "The Sun revolves around the Earth." (F) | "$x+1=2$" (depends on $x$) |
| "$1+0=1$" (T), "$0+0=2$" (F) | "$x+y=z$" (depends on the variables) |

::: rule Building propositions (slide 15)
- **Propositional variables**: $p, q, r, s, \dots$
- **T** is the proposition that is always true. **F** is the proposition that is always false.
- **Compound propositions** are built from other propositions with the connectives: negation $\neg$, conjunction $\land$, disjunction $\lor$, implication $\to$, biconditional $\leftrightarrow$.
:::

## The connectives
| Name | Symbol | Read | True when |
|---|---|---|---|
| Negation | $\neg p$ | not $p$ | $p$ is false |
| Conjunction | $p\land q$ | $p$ and $q$ | **both** true |
| Disjunction | $p\lor q$ | $p$ or $q$ | **at least one** true |
| Exclusive or | $p\oplus q$ | either, not both | they **differ** |
| Implication | $p\to q$ | if $p$ then $q$ | always, **except T → F** |
| Biconditional | $p\leftrightarrow q$ | $p$ if and only if $q$ | they are **the same** |

| $p$ | $q$ | $p\land q$ | $p\lor q$ | $p\oplus q$ | $p\to q$ | $p\leftrightarrow q$ |
|---|---|---|---|---|---|---|
| T | T | T | T | F | T | T |
| T | F | F | T | T | **F** | F |
| F | T | F | T | T | T | F |
| F | F | F | F | F | T | T |

Negation has one input: $p=T$ gives $\neg p=F$, and $p=F$ gives $\neg p=T$.

The slide examples (slides 16 to 18):

- $p$: "The earth is round." Then $\neg p$: "The earth is not round."
- $p$: "It is cold", $q$: "I am wearing a jacket." Then $p\land q$: "It is cold, and I am wearing a jacket."
- $p$: "I am at home", $q$: "It is raining." Then $p\lor q$: "I am at home, or it is raining."

::: rule Inclusive or vs exclusive or (slides 19 and 20)
- **Inclusive or** $p\lor q$: at least one is true, and **both is allowed**. This is the normal OR of logic and Boolean algebra. "Students who have taken CSE321 or MAT161 may take this class": a student who took both can still take it.
- **Exclusive or** $p\oplus q$: one or the other, **not both**. "Soup or salad comes with this entrée": you get one of them, not both.
:::

## Implication (conditional statement)
$p\to q$ is read "if $p$, then $q$". It is called a **conditional statement** or **implication**.

- $p$ is the **hypothesis** (also called the **antecedent** or **premise**).
- $q$ is the **conclusion** (also called the **consequence**).

Slide 22 example: $p$ = "I am at home", $q$ = "It is raining". Then $p\to q$ is "If I am at home, then it is raining." Whenever "I am at home" is true, "It is raining" must also be true for the implication to hold.

::: rule The four rows of p → q (slide 23)
- $T\to T=T$
- $T\to F=F$ (the **only** false row)
- $F\to T=T$
- $F\to F=T$ (we never said what happens when $p$ is false)
:::

::: idea Why is F → anything true?
"If I win the lottery, I will buy a car." If I never win, I did not break the promise. The implication can only fail when the premise happens and the conclusion does not. If the premise is false, the implication is true by default. This is **vacuous truth**.
:::

Real-world examples of $p\to q$ (slide 25): if it is raining, then the ground is wet. If a student studies hard, then they will pass the exam. If a computer is turned on, then it displays an image on the screen. If I am elected, then I will lower taxes. If you get 100% on the final, then you will get an A.

::: rule Many ways to say p → q (slide 26)
"if $p$, then $q$" · "if $p$, $q$" · "$p$ implies $q$" · "$q$ if $p$" · "$q$ when $p$" · "$q$ whenever $p$" · "$q$ follows from $p$" · "$p$ is **sufficient** for $q$" · "$q$ is **necessary** for $p$" · "a necessary condition for $p$ is $q$" · "a sufficient condition for $q$ is $p$" · "**$p$ only if $q$**" · "$q$ unless $\neg p$"
:::
::: watch "Only if" is not "if"
"$p$ only if $q$" means $p\to q$. "$p$ if $q$" means $q\to p$. This was a true/false question in the Fall 2026 midterm.
:::
::: tip Necessary and sufficient
**S**ufficient goes on the left of the arrow (the start). **N**ecessary goes on the right (the needed result).
:::

::: ex Activity: rewrite p → q, and a paradox {Lecture 1, slides 27 to 29}
(1) Rewrite the implication $p\to q$ using OR, and using AND. (2) "This statement is false." Is it a proposition?
---
**Step 1.** With OR: $p\to q$ is false only when $p$ is T and $q$ is F, which is exactly when $\neg p\lor q$ is false. So $p\to q\equiv\neg p\lor q$.

**Step 2.** With AND: apply De Morgan to $\neg p\lor q$. It is $\neg(p\land\neg q)$. So $p\to q\equiv\neg(p\land\neg q)$.

**Step 3.** For the sentence, try "true": then what it says holds, so it is false. Contradiction.

**Step 4.** Try "false": then it is not false, so it is true. Contradiction.

**Step 5.** It has no well-defined truth value. It is a **paradox**, so it is **not** a proposition.
:::

::: rule Two rewrites to memorise
$$p\to q\;\equiv\;\neg p\lor q\;\equiv\;\neg(p\land\neg q)\qquad p\leftrightarrow q\;\equiv\;(p\to q)\land(q\to p)$$
:::

## Converse, inverse, contrapositive
From $p\to q$:

| Name | Form | Equivalent to $p\to q$? |
|---|---|---|
| Converse | $q\to p$ | no |
| Inverse | $\neg p\to\neg q$ | no (it equals the converse) |
| **Contrapositive** | $\neg q\to\neg p$ | **yes** |

::: ex If a student studies hard, then they will pass the exam {Lecture 1, slide 30}
Find the converse, inverse and contrapositive.
---
**Step 1.** Name the parts. $p$: a student studies hard. $q$: they pass the exam.

**Step 2.** Converse $q\to p$: if a student passes the exam, then they studied hard.

**Step 3.** Inverse $\neg p\to\neg q$: if a student does not study hard, then they will not pass the exam.

**Step 4.** Contrapositive $\neg q\to\neg p$: if a student does not pass the exam, then they did not study hard.
:::

## Biconditional
$p\leftrightarrow q$ is read "$p$ **if and only if** $q$" (short: "$p$ iff $q$"). Both directions of implication hold: if $p$ is true then $q$ is true, if $q$ is true then $p$ is true, and if one is false the other is false.

::: rule Biconditional (slides 31 and 32)
$$p\leftrightarrow q\equiv(p\to q)\land(q\to p)$$
It is T when $p$ and $q$ have the same value (TT or FF), and F otherwise.

Other ways to say it: "$p$ is necessary and sufficient for $q$" · "if $p$ then $q$, and conversely" · "$p$ iff $q$".
:::

## Truth tables
- $n$ variables give $2^n$ rows.
- Build one column for each sub-formula, from the inside out, then the whole formula.
- Two propositions are **equivalent** if they always have the same truth value, so their columns match in every row.

::: rule Precedence of logical operators (slide 37)
| Operator | $\neg$ | $\land$ | $\lor$ | $\to$ | $\leftrightarrow$ |
|---|---|---|---|---|---|
| Precedence | 1 | 2 | 3 | 4 | 5 |

So $p\lor q\to\neg r$ means $(p\lor q)\to\neg r$. If you mean $p\lor(q\to\neg r)$, you must write the brackets.
:::

::: ex Truth table of $p\lor q\to\neg r$ {Lecture 1, slide 33}
Build it.
---
**Step 1.** Three variables, so $2^3=8$ rows. List $p,q,r$ in the order TTT down to FFF.

**Step 2.** By precedence the formula is $(p\lor q)\to\neg r$. Make the columns $\neg r$ and $p\lor q$ first.

**Step 3.** The last column is F only where $p\lor q$ is T and $\neg r$ is F.

| $p$ | $q$ | $r$ | $\neg r$ | $p\lor q$ | $p\lor q\to\neg r$ |
|---|---|---|---|---|---|
| T | T | T | F | T | F |
| T | T | F | T | T | T |
| T | F | T | F | T | F |
| T | F | F | T | T | T |
| F | T | T | F | T | F |
| F | T | F | T | T | T |
| F | F | T | F | F | T |
| F | F | F | T | F | T |
:::

::: ex Conditional and contrapositive are equivalent {Lecture 1, slides 34 and 35}
Show with a truth table that $p\to q\equiv\neg q\to\neg p$.
---
**Step 1.** Two variables, so 4 rows. Add the columns $\neg p$ and $\neg q$.

**Step 2.** Fill $p\to q$ and $\neg q\to\neg p$ with the rule "F only for T → F".

| $p$ | $q$ | $\neg p$ | $\neg q$ | $p\to q$ | $\neg q\to\neg p$ |
|---|---|---|---|---|---|
| T | T | F | F | T | T |
| T | F | F | T | F | F |
| F | T | T | F | T | T |
| F | F | T | T | T | T |

**Step 3.** The last two columns are identical in every row, so $p\to q\equiv\neg q\to\neg p$.
:::

::: ex Converse and inverse are not equivalent to p → q {Lecture 1, slide 36}
Show with a truth table that neither the converse nor the inverse is equivalent to $p\to q$.
---
**Step 1.** Make the columns $\neg p$, $\neg q$, then $p\to q$, $\neg p\to\neg q$ and $q\to p$.

| $p$ | $q$ | $\neg p$ | $\neg q$ | $p\to q$ | $\neg p\to\neg q$ | $q\to p$ |
|---|---|---|---|---|---|---|
| T | T | F | F | T | T | T |
| T | F | F | T | **F** | **T** | **T** |
| F | T | T | F | **T** | **F** | **F** |
| F | F | T | T | T | T | T |

**Step 2.** Look at rows 2 and 3. There $p\to q$ differs from both the inverse and the converse. One different row is enough: **not equivalent**.

**Step 3.** Note: the inverse and the converse have identical columns, so they are equivalent to each other.
:::

## Applications of propositional logic (Section 1.2)
The slides list: translating English to logic, system specifications, Boolean searching, logic puzzles, logic circuits, and AI diagnosis (optional). Only the ones below have worked slides.

## Application 1: translate English to logic
1. Identify the atomic propositions and give each a propositional variable.
2. Determine the right logical connectives.

::: ex Harry's or the country {Lecture 1, slide 40}
"If I go to Harry's or to the country, I will not go shopping."
---
**Step 1.** $p$: I go to Harry's. $q$: I go to the country. $r$: I will go shopping.

**Step 2.** The pattern is "if $p$ or $q$ then not $r$".

**Step 3.** $(p\lor q)\to\neg r$
:::
::: ex Internet access only if {Lecture 1, slides 41 and 42}
"You can access the Internet from campus only if you are a computer science major or you are not a freshman."
---
**Step 1.** $a$: you can access the Internet from campus. $c$: you are a computer science major. $f$: you are a freshman.

**Step 2.** "not a freshman" is $\neg f$. "a CS major or not a freshman" is $c\lor\neg f$.

**Step 3.** "$a$ only if (...)" puts $a$ on the left of the arrow.

**Step 4.** $a\to(c\lor\neg f)$
:::

## Application 2: system specifications
Engineers turn requirements written in English into formal specifications that computers and developers can understand.

::: ex Automated reply {Lecture 1, slide 43}
"The automated reply cannot be sent when the file system is full."
---
**Step 1.** $p$: the automated reply can be sent. $q$: the file system is full.

**Step 2.** "$X$ when $q$" means $q\to X$, and here $X$ is "cannot be sent" $=\neg p$.

**Step 3.** $q\to\neg p$ (one possible answer).
:::

::: rule Consistent specifications (slide 44)
A list of propositions is **consistent** if it is possible to assign truth values to the variables so that **each** proposition is true.
:::

::: ex Are these consistent? {Lecture 1, slide 44}
"The diagnostic message is stored in the buffer or it is retransmitted." "The diagnostic message is not stored in the buffer." "If the diagnostic message is stored in the buffer, then it is retransmitted." What if "The diagnostic message is not retransmitted" is added?
---
**Step 1.** $p$: the message is stored in the buffer. $q$: the message is retransmitted. The list is $p\lor q,\ \neg p,\ p\to q$.

**Step 2.** $\neg p$ must be true, so $p=F$.

**Step 3.** Then $p\lor q$ must be true, so $q=T$.

**Step 4.** Check $p\to q$: F → T = T. With $p=F,q=T$ all three are true: **consistent**.

**Step 5.** Add $\neg q$. Now $\neg p$ and $\neg q$ force $p=F,q=F$, and then $p\lor q$ is F. No assignment works: **not consistent**.
:::

## Application 3: logic circuits
- Each input or output signal is 0 or 1: **0 is False, 1 is True**.
- Complicated circuits are built from three basic **gates**:
  - the **inverter** (NOT gate): one input bit $p$, output $\neg p$.
  - the **OR gate**: two input bits, output $p\lor q$.
  - the **AND gate**: two input bits, output $p\land q$.
- To build a bigger circuit, build a circuit for each piece of the output expression and then combine them. Build the inside brackets first.

!fig gates | NOT, AND and OR gates, and the circuit for (p ∧ ¬q) ∨ ¬r.

::: ex The circuit for $(p\land\neg q)\lor\neg r$ {Lecture 1, slide 46}
Describe the circuit.
---
**Step 1.** $q$ goes through an inverter: $\neg q$.

**Step 2.** $p$ and $\neg q$ go into an AND gate: $p\land\neg q$.

**Step 3.** $r$ goes through an inverter: $\neg r$.

**Step 4.** $p\land\neg q$ and $\neg r$ go into an OR gate. The output is $(p\land\neg q)\lor\neg r$.
:::

## Application 4: diagnosing faults (optional AI method)
- **Knowledge base (KB)**: the features the system needs in order to work, written in propositional logic as implications.
- **Observations**: the features the system shows now.
- **Assumables**: atoms like ok_cb1, ok_s1, ok_s2, ok_s3, ok_l1, ok_l2. We assume each component is ok unless we are forced to assume otherwise.
- If all assumables are true and the system works, the KB and the observations are consistent (satisfiable). If the KB, the observations and "everything is ok" contradict each other, some assumables must be false.
- A **diagnosis** is a **minimal set of assumables that must be false** to explain the observations.

The circuit (slides 48 and 49): external power, circuit breaker CB1, switches S1, S2 (two-way), S3, lights L1, L2, wires W0 to W4. Power goes through CB1 to W3. From W3, S1 feeds W1 (up) or W2 (down). S2 takes W1 (up) or W2 (down) and feeds W0, which feeds L1. From W3, S3 (up) feeds W4, which feeds L2. The tasks: (a) which components might be faulty, and which assumptions are inconsistent with the observations? (b) find the minimal sets of faults that explain why the lights are not lit.

::: rule Knowledge base of the circuit (slides 51 and 52)
Facts: live_outside, light_l1, light_l2.

| Rule | Meaning |
|---|---|
| live_outside ∧ ok_cb1 → live_w3 | power passes a working breaker |
| live_w3 ∧ up_s1 ∧ ok_s1 → live_w1 | S1 up sends power to W1 |
| live_w3 ∧ down_s1 ∧ ok_s1 → live_w2 | S1 down sends power to W2 |
| live_w1 ∧ up_s2 ∧ ok_s2 → live_w0 | S2 up takes power from W1 |
| live_w2 ∧ down_s2 ∧ ok_s2 → live_w0 | S2 down takes power from W2 |
| live_w0 → live_l1 | W0 feeds L1 |
| live_w3 ∧ up_s3 ∧ ok_s3 → live_w4 | S3 up sends power to W4 |
| live_w4 → live_l2 | W4 feeds L2 |
| light_l1 ∧ live_l1 ∧ ok_l1 → lit_l1 | a powered, unbroken light is lit |
| light_l2 ∧ live_l2 ∧ ok_l2 → lit_l2 | same for L2 |

Observations (slide 53): up_s1, up_s2, ¬lit_l1, ¬lit_l2.
:::

::: rule How to solve a fault question (Fall 2025 midterm, 6 marks)
1. Name the variables. 2. Write every rule as an implication. 3. List the observations as T or F. 4. Go rule by rule: if the left side is T, the right side must be T. 5. Where a rule gives T but you observe F, one part of its left side must be false: that is the fault. 6. Say what to check first.
:::

::: ex Diagnose the two dark lights {Lecture 1, slides 53 to 55}
Both switches are up and neither light is lit. Find all minimal diagnoses.
---
**Step 1.** Assume every component is ok. Follow L1's path: live_outside and ok_cb1 give live_w3. With up_s1 and ok_s1 we get live_w1. With up_s2 and ok_s2 we get live_w0, so live_l1. With ok_l1 we get lit_l1. But we observe ¬lit_l1: contradiction.

**Step 2.** So at least one of **{ok_cb1, ok_s1, ok_s2, ok_l1}** is false (the conflict for L1).

**Step 3.** Follow L2's path the same way: ok_cb1 gives live_w3, up_s3 and ok_s3 give live_w4, so live_l2, and ok_l2 gives lit_l2. We observe ¬lit_l2. So at least one of **{ok_cb1, ok_s3, ok_l2}** is false (the conflict for L2).

**Step 4.** A diagnosis must break **both** conflicts with as few faults as possible. CB1 is in both, so **{CB1}** alone works.

**Step 5.** Otherwise take one from {S1, S2, L1} and one from {S3, L2}: {S1, S3}, {S1, L2}, {S2, S3}, {S2, L2}, {L1, S3}, {L1, L2}.

**Step 6.** That is **7 possible diagnoses**. The breaker is the only single fault that explains everything, so check it first.
:::

::: watch Two slide details
- Slide 55 lists "Switch 1 and Switch 2" as a diagnosis. S1 and S2 are both on L1's path only, so with them broken L2 would still be lit. The pair that works is **S1 and S3**. Our check of all fault sets gives exactly the 7 sets above.
- Slide 53 only says S1 and S2 are up, but the 7 results also need **S3 up** (step 3). If S3 were down, L2 being dark would need no fault at all. So read the observations as "all three switches up".
:::

## Practice: a truth table generator
::: ex Python truth table generator {Lecture 1, slide 56}
Plan a Python function that prints the truth table of a logical expression.
---
**Step 1.** Take the list of variable names and the expression (for example as a Python function of the variables).

**Step 2.** Loop over all $2^n$ combinations of True and False (`itertools.product([True, False], repeat=n)` gives them in the order TTT to FFF).

**Step 3.** For each row, evaluate the expression. Write $p\to q$ as `(not p) or q`.

**Step 4.** Print each row as T and F.
:::

::: mcq
Q: "You can enter only if you have a ticket." With $e$ = enter and $t$ = ticket, this is...
- $t\to e$
* $e\to t$
- $e\leftrightarrow t$
- $\neg e\to\neg t$
> "Only if" puts the condition on the right of the arrow.
Q: Which is equivalent to $p\to q$?
- $q\to p$
- $\neg p\to\neg q$
* $\neg q\to\neg p$
- $p\land\neg q$
> The contrapositive. $p\land\neg q$ is its negation.
Q: How many rows does the truth table of $(p\lor\neg r)\land(q\lor\neg s)$ have?
- 4
- 8
* 16
- 32
> Four variables: $2^4$.
Q: "If monkeys can fly, then $1+1=3$" is...
* true
- false
- not a proposition
- a contradiction
> False premise, so the implication is true.
:::

=== lec2 | lectures | Lecture 2 | Equivalences, normal forms, proofs and induction | Lecture 2, 33 slides. Rosen 1.3, 1.7 and 5.1
## Three kinds of formula
- **Tautology**: always true, like $p\lor\neg p$.
- **Contradiction**: always false, like $p\land\neg p$.
- **Contingency**: neither a tautology nor a contradiction (sometimes true, sometimes false), like $p$.
- **Satisfiable**: true for at least one assignment. Only a contradiction is not satisfiable.

| $p$ | $\neg p$ | $p\lor\neg p$ | $p\land\neg p$ |
|---|---|---|---|
| T | F | T | F |
| F | T | T | F |

::: rule Logically equivalent (slide 4)
Two compound propositions $p$ and $q$ are **logically equivalent** if $p\leftrightarrow q$ is a **tautology**. We write $p\equiv q$ or $p\Leftrightarrow q$.

Test: they are equivalent **if and only if** their columns in a truth table agree in every row.
:::

::: ex $\neg p\lor q$ is equivalent to $p\to q$ {Lecture 2, slide 4}
Show it with a truth table.
---
**Step 1.** Columns: $p$, $q$, $\neg p$, then $\neg p\lor q$ and $p\to q$.

| $p$ | $q$ | $\neg p$ | $\neg p\lor q$ | $p\to q$ |
|---|---|---|---|---|
| T | T | F | T | T |
| T | F | F | F | F |
| F | T | T | T | T |
| F | F | T | T | T |

**Step 2.** The last two columns agree in every row, so $\neg p\lor q\equiv p\to q$.
:::

::: rule De Morgan's laws (slide 5)
$$\neg(p\land q)\equiv\neg p\lor\neg q\qquad\neg(p\lor q)\equiv\neg p\land\neg q$$
The $\neg$ goes inside and **flips** $\land$ to $\lor$ and $\lor$ to $\land$.
:::

::: ex Prove De Morgan's second law with a truth table {Lecture 2, slide 5}
Show $\neg(p\lor q)\equiv\neg p\land\neg q$.
---
**Step 1.** Columns: $p$, $q$, $\neg p$, $\neg q$, $p\lor q$, $\neg(p\lor q)$, $\neg p\land\neg q$.

| $p$ | $q$ | $\neg p$ | $\neg q$ | $p\lor q$ | $\neg(p\lor q)$ | $\neg p\land\neg q$ |
|---|---|---|---|---|---|---|
| T | T | F | F | T | F | F |
| T | F | F | T | T | F | F |
| F | T | T | F | T | F | F |
| F | F | T | T | F | T | T |

**Step 2.** The last two columns agree in every row, so the law holds.
:::

::: rule Key logical equivalences (slides 6 and 7)
| Law | OR form | AND form |
|---|---|---|
| Identity | $p\lor F\equiv p$ | $p\land T\equiv p$ |
| Domination | $p\lor T\equiv T$ | $p\land F\equiv F$ |
| Idempotent | $p\lor p\equiv p$ | $p\land p\equiv p$ |
| Negation | $p\lor\neg p\equiv T$ | $p\land\neg p\equiv F$ |
| Double negation | $\neg(\neg p)\equiv p$ | |
| Commutative | $p\lor q\equiv q\lor p$ | $p\land q\equiv q\land p$ |
| Associative | $(p\lor q)\lor r\equiv p\lor(q\lor r)$ | $(p\land q)\land r\equiv p\land(q\land r)$ |
| Distributive | $p\lor(q\land r)\equiv(p\lor q)\land(p\lor r)$ | $p\land(q\lor r)\equiv(p\land q)\lor(p\land r)$ |
| **De Morgan** | $\neg(p\lor q)\equiv\neg p\land\neg q$ | $\neg(p\land q)\equiv\neg p\lor\neg q$ |
| Absorption | $p\lor(p\land q)\equiv p$ | $p\land(p\lor q)\equiv p$ |
:::
::: rule Table 7: equivalences with conditionals (slide 8)
$$p\to q\equiv\neg p\lor q\qquad p\to q\equiv\neg q\to\neg p$$
$$p\lor q\equiv\neg p\to q\qquad p\land q\equiv\neg(p\to\neg q)\qquad\neg(p\to q)\equiv p\land\neg q$$
$$(p\to q)\land(p\to r)\equiv p\to(q\land r)\qquad(p\to r)\land(q\to r)\equiv(p\lor q)\to r$$
$$(p\to q)\lor(p\to r)\equiv p\to(q\lor r)\qquad(p\to r)\lor(q\to r)\equiv(p\land q)\to r$$
:::
::: rule Table 8: equivalences with biconditionals (slide 8)
$$p\leftrightarrow q\equiv(p\to q)\land(q\to p)\qquad p\leftrightarrow q\equiv\neg p\leftrightarrow\neg q$$
$$p\leftrightarrow q\equiv(p\land q)\lor(\neg p\land\neg q)\qquad\neg(p\leftrightarrow q)\equiv p\leftrightarrow\neg q$$
:::
::: watch Same arrow, different side
$(p\to r)\land(q\to r)$ gives $(p\lor q)\to r$ with an **OR**, and $(p\to r)\lor(q\to r)$ gives $(p\land q)\to r$ with an **AND**. When the shared letter is on the **right**, the connective flips.
:::

::: ex Equivalence proof, Example 1 {Lecture 2, slide 9}
Show $\neg(p\lor(\neg p\land q))\equiv\neg p\land\neg q$.
---
**Step 1.** $\neg(p\lor(\neg p\land q))\equiv\neg p\land\neg(\neg p\land q)$ (second De Morgan law)

**Step 2.** $\equiv\neg p\land[\neg(\neg p)\lor\neg q]$ (first De Morgan law)

**Step 3.** $\equiv\neg p\land(p\lor\neg q)$ (double negation law)

**Step 4.** $\equiv(\neg p\land p)\lor(\neg p\land\neg q)$ (second distributive law)

**Step 5.** $\equiv F\lor(\neg p\land\neg q)$ (because $\neg p\land p\equiv F$)

**Step 6.** $\equiv(\neg p\land\neg q)\lor F$ (commutative law for disjunction)

**Step 7.** $\equiv\neg p\land\neg q$ (identity law for F) ∎
:::
::: ex Equivalence proof, Example 2: a tautology {Lecture 2, slide 10}
Show $(p\land q)\to(p\lor q)$ is a tautology.
---
**Step 1.** $(p\land q)\to(p\lor q)\equiv\neg(p\land q)\lor(p\lor q)$ (truth table for $\to$, that is $p\to q\equiv\neg p\lor q$)

**Step 2.** $\equiv(\neg p\lor\neg q)\lor(p\lor q)$ (first De Morgan law)

**Step 3.** $\equiv(\neg p\lor p)\lor(\neg q\lor q)$ (associative and commutative laws for disjunction)

**Step 4.** $\equiv T\lor T$ (truth tables, negation law)

**Step 5.** $\equiv T$ (domination law) ∎
:::
::: tip Writing a law proof
Write **one law per line** and name it on the right, as the slides do. Start by removing every arrow with $p\to q\equiv\neg p\lor q$, then push $\neg$ inside with De Morgan.
:::

## Normal forms
::: rule Disjunctive normal form, DNF (slide 11)
A formula is in **DNF** if it is a **disjunction** (OR) of one or more disjuncts, and each disjunct is a **conjunction** (AND) of one or more atoms or negated atoms.

General shape: $(A_1\land A_2\land A_3)\lor(B_1\land B_2)\lor(C_1)$.

DNF is important for **circuit design**. Every compound proposition can be put in DNF.
:::
::: rule Conjunctive normal form, CNF (slide 13)
A formula is in **CNF** if it is a **conjunction of disjunctions** (an AND of ORs). Every proposition can be put in an equivalent CNF.

Get it by (1) eliminating implications, (2) moving negation inwards, (3) using the distributive and associative laws. CNF is important in **resolution theorem proving** in AI.
:::

| | DNF | CNF |
|---|---|---|
| Shape | **OR of ANDs** | **AND of ORs** |
| Example | $(p\land q)\lor(\neg r)$ | $(p\lor r)\land(\neg q\lor r)$ |
| Used in | circuit design | logic proofs, AI theorem proving |
| Get it by | distributing AND | distributing OR |

::: ex DNF of $(p\lor q)\to\neg r$ {Lecture 2, slide 12}
Find the DNF.
---
**Step 1.** Think when it is true: it is true when $r$ is false, or when both $p$ and $q$ are false.

**Step 2.** Same thing with laws: $(p\lor q)\to\neg r\equiv\neg(p\lor q)\lor\neg r$ (arrow to OR).

**Step 3.** $\equiv(\neg p\land\neg q)\lor\neg r$ (De Morgan). This is an OR of ANDs: **DNF**.
:::
::: ex CNF of $\neg(p\to q)\lor(r\to p)$ {Lecture 2, slide 14}
Put it into CNF.
---
**Step 1.** Eliminate the implication signs: $\neg(\neg p\lor q)\lor(\neg r\lor p)$

**Step 2.** Move the negation inwards and remove the double negation: $(p\land\neg q)\lor(\neg r\lor p)$

**Step 3.** Use the distributive and associative laws (OR over AND): $(p\lor\neg r\lor p)\land(\neg q\lor\neg r\lor p)$. This is the slide's answer.

**Step 4.** (Optional clean-up with idempotent law $p\lor p\equiv p$.) $(p\lor\neg r)\land(\neg q\lor\neg r\lor p)$
:::

## Formal proofs
| Technique | Idea (slide 16) |
|---|---|
| Contradiction | Assume the opposite and see what goes wrong. It attacks the assumption. |
| Contrapositive | Instead of proving $P\to Q$, prove $\neg Q\to\neg P$. It reverses the implication correctly. |
| Induction | Prove the first case, then prove that each case leads to the next. It builds a chain. |

| Method | To prove $p\to q$ | Start by writing |
|---|---|---|
| Direct | go from $p$ to $q$ | "Assume $p$." |
| **Contraposition** | prove $\neg q\to\neg p$ | "Assume $\neg q$." |
| **Contradiction** | assume $p$ and $\neg q$, reach an impossibility | "Suppose, for contradiction, that $p$ and $\neg q$." |
| Counterexample | to **disprove** "for all" | one value where it fails |
| **Induction** | for all $n\ge n_0$ | basis, hypothesis, step |

::: rule Proof by contradiction (slide 18)
To prove $p$, find a contradiction $q$ (a statement that is always false) such that $\neg p\to q$ is true. Since $q$ is false and $\neg p\to q$ is true, $\neg p$ must be false, so $p$ is true.

For a conditional $p\to q$: assume **both $p$ and $\neg q$**, and reach a contradiction. It is an **indirect proof**, like contraposition.
:::

::: rule Translate the words first
even: $n=2k$ · odd: $n=2k+1$ · divisible by $d$: $n=dk$ · rational: $\frac pq$ with integers $p,q$ and $q\ne0$ · irrational: not rational. ($k$ is an integer.)
:::

::: ex Example 1: proof by contradiction {Lecture 2, slide 19}
Prove: if $3n+2$ is odd, then $n$ is odd.
---
**Step 1.** Let $p$ be "$3n+2$ is odd" and $q$ be "$n$ is odd". Assume both $p$ and $\neg q$: $3n+2$ is odd **and** $n$ is not odd.

**Step 2.** $n$ is even, so $n=2k$ for some integer $k$.

**Step 3.** $3n+2=3(2k)+2=6k+2=2(3k+1)$.

**Step 4.** So $3n+2=2t$ with $t=3k+1$: $3n+2$ is even. "Even" is the same as "not odd", so this is $\neg p$.

**Step 5.** Both $p$ and $\neg p$ are true: a contradiction. So if $3n+2$ is odd, then $n$ is odd. ∎
:::
::: ex Example 2: three statements are equivalent {Lecture 2, slides 20 and 21}
Show these are equivalent for an integer $n$: $p_1$: $n$ is even. $p_2$: $n-1$ is odd. $p_3$: $n^2$ is even.
---
**Step 1.** Plan: prove the circle $p_1\to p_2$, $p_2\to p_3$, $p_3\to p_1$.

**Step 2.** $p_1\to p_2$ (direct). Suppose $n$ is even: $n=2k$. Then $n-1=2k-1=2(k-1)+1$, which is $2m+1$ with $m=k-1$. So $n-1$ is odd.

**Step 3.** $p_2\to p_3$ (direct). Suppose $n-1$ is odd: $n-1=2k+1$. Then $n=2k+2$ and $n^2=(2k+2)^2=4k^2+8k+4=2(2k^2+4k+2)$. So $n^2$ is even.

**Step 4.** $p_3\to p_1$ (contraposition). Prove "if $n$ is not even, then $n^2$ is not even", that is "if $n$ is odd, then $n^2$ is odd". With $n=2k+1$: $n^2=4k^2+4k+1=2(2k^2+2k)+1$, odd.

**Step 5.** All three conditionals hold, so $p_1, p_2, p_3$ are equivalent. ∎
:::
::: ex Example 3: counterexample {Lecture 2, slide 22}
Show that "Every positive integer is the sum of the squares of two integers" is false.
---
**Step 1.** To disprove a "for all" statement, find one counterexample.

**Step 2.** Try 3. The only perfect squares not exceeding 3 are $0^2=0$ and $1^2=1$.

**Step 3.** Two terms, each 0 or 1, give only $0+0=0$, $0+1=1$, $1+1=2$. None is 3.

**Step 4.** So **3 is a counterexample** and the statement is false.
:::
::: ex Mistakes in proofs: "1 = 2" {Lecture 2, slide 23}
$a$ and $b$ are two equal positive integers. Find the wrong step.

| Step | Reason |
|---|---|
| 1. $a=b$ | Given |
| 2. $a^2=ab$ | Multiply both sides of (1) by $a$ |
| 3. $a^2-b^2=ab-b^2$ | Subtract $b^2$ from both sides of (2) |
| 4. $(a-b)(a+b)=b(a-b)$ | Factor both sides of (3) |
| 5. $a+b=b$ | Divide both sides of (4) by $a-b$ |
| 6. $2b=b$ | Replace $a$ by $b$ in (5) and simplify |
| 7. $2=1$ | Divide both sides of (6) by $b$ |
---
**Step 1.** Check each step. Steps 1 to 4 are valid algebra.

**Step 2.** Step 5 divides by $a-b$. Since $a=b$, $a-b=0$.

**Step 3.** Dividing by zero is not allowed, so **step 5 is the mistake**.
:::

## Mathematical induction
::: idea Climbing an infinite ladder (slide 25)
(1) We can reach the first rung. (2) If we can reach a rung, we can reach the next one. From (1) we reach rung 1, then by (2) rung 2, then rung 3, and so on: we can reach **every** rung, no matter how high.
:::
!fig domino | Knock down the first one, and show that each one knocks down the next.

Dominoes (slide 27): $P(n)$ is "the $n$th domino is knocked over". The first falls, so $P(1)$ is true. Whenever the $k$th falls it knocks over the $(k+1)$st, so $P(k)\to P(k+1)$. Hence all dominoes fall.

::: rule Principle of mathematical induction (slide 26)
To prove $P(n)$ is true for all positive integers $n$:
- **Basis step**: show that $P(1)$ is true.
- **Inductive step**: show that $P(k)\to P(k+1)$ is true for all positive integers $k$. Assume the **inductive hypothesis** that $P(k)$ holds for an arbitrary integer $k$, and show that $P(k+1)$ must be true.
:::
::: rule Template for induction proofs (slide 32, write it like this in the exam)
1. Express the statement as "for all $n\ge b$, $P(n)$" for a fixed integer $b$.
2. Write the words "**Basis Step**". Show that $P(b)$ is true, using the correct value of $b$.
3. Write the words "**Inductive Step**".
4. State the **inductive hypothesis**: "assume that $P(k)$ is true for an arbitrary fixed integer $k\ge b$."
5. Write out what $P(k+1)$ says (what must be proved).
6. Prove $P(k+1)$ **using** $P(k)$. The proof must work for all $k\ge b$, including small values like $k=b$.
7. Clearly end the step, for example "this completes the inductive step."
8. State the conclusion: by mathematical induction, $P(n)$ is true for all integers $n\ge b$.
:::
::: tip How to do step 6
Start from the left side of $P(k+1)$. Take out the last term (or a factor of 2, or the old expression), **use the hypothesis** on the part that looks like $P(k)$, then do algebra until you reach the right side with $k+1$ in place of $n$.
:::

::: ex Summation formula {Lecture 2, slide 28}
Prove $\displaystyle\sum_{i=1}^{n}i=1+2+\dots+n=\frac{n(n+1)}2$ for all positive integers $n$.
---
**Step 1.** Let $P(n)$ be $1+2+\dots+n=\frac{n(n+1)}2$.

**Step 2.** Basis step: $P(1)$ is true since $\frac{1(1+1)}2=1$.

**Step 3.** Inductive step. Hypothesis: $1+2+\dots+k=\frac{k(k+1)}2$.

**Step 4.** Then $1+2+\dots+k+(k+1)=\frac{k(k+1)}2+(k+1)$ (hypothesis).

**Step 5.** $=\frac{k(k+1)+2(k+1)}2=\frac{(k+1)(k+2)}2$, which is the formula for $n=k+1$. So $P(k+1)$ holds.

**Step 6.** By mathematical induction, the formula is true for all positive integers $n$. ∎
:::
::: ex Inequality, Example 1 {Lecture 2, slide 29}
Prove $n<2^n$ for all positive integers $n$.
---
**Step 1.** Let $P(n)$ be $n<2^n$.

**Step 2.** Basis step: $P(1)$ is true since $1<2^1=2$.

**Step 3.** Inductive step. Assume $P(k)$: $k<2^k$ for an arbitrary positive integer $k$. We must show $k+1<2^{k+1}$.

**Step 4.** $k+1<2^k+1$ (hypothesis) $\le2^k+2^k$ (because $1\le2^k$) $=2\cdot2^k=2^{k+1}$.

**Step 5.** So $P(k+1)$ holds, and $n<2^n$ for all positive integers $n$. ∎
:::
::: ex Inequality, Example 2 {Lecture 2, slide 30}
Prove $2^n<n!$ for every integer $n\ge4$.
---
**Step 1.** Let $P(n)$ be $2^n<n!$.

**Step 2.** Basis step: $P(4)$ is true since $2^4=16<4!=24$.

**Step 3.** Inductive step. Assume $P(k)$: $2^k<k!$ for an arbitrary integer $k\ge4$.

**Step 4.** $2^{k+1}=2\cdot2^k<2\cdot k!$ (hypothesis) $<(k+1)\,k!$ (because $2<k+1$) $=(k+1)!$.

**Step 5.** So $P(k+1)$ holds, and $2^n<n!$ for every integer $n\ge4$. ∎
:::
::: watch Start at the right base
Here the basis is $P(4)$, because $P(0)$, $P(1)$, $P(2)$ and $P(3)$ are all false ($1<1$, $2<1$, $4<2$, $8<6$ all fail). Always check where the statement starts.
:::
::: ex Divisibility {Lecture 2, slide 31}
Prove $n^3-n$ is divisible by 3 for every positive integer $n$.
---
**Step 1.** Let $P(n)$ be "$n^3-n$ is divisible by 3".

**Step 2.** Basis step: $P(1)$ is true since $1^3-1=0$, which is divisible by 3.

**Step 3.** Inductive step. Assume $P(k)$: $k^3-k$ is divisible by 3, for an arbitrary positive integer $k$.

**Step 4.** $(k+1)^3-(k+1)=(k^3+3k^2+3k+1)-(k+1)=(k^3-k)+3(k^2+k)$.

**Step 5.** The first term is divisible by 3 by the hypothesis. The second is 3 times an integer. A sum of two multiples of 3 is a multiple of 3, so $(k+1)^3-(k+1)$ is divisible by 3.

**Step 6.** By mathematical induction, $n^3-n$ is divisible by 3 for every positive integer $n$. ∎
:::

::: ex Practice: prove or disprove {Lecture 2, slide 33}
For integers $x$ and $y$: (a) if $xy$ is a multiple of 10, then $x$ is a multiple of 10 or $y$ is a multiple of 10. (b) The contrapositive of (a). (c) The converse of (a). (The slide gives no answer. This solution is checked by us.)
---
**Step 1.** (a) Try a counterexample: $x=2$, $y=5$. Then $xy=10$ is a multiple of 10, but neither 2 nor 5 is. So (a) is **false**.

**Step 2.** (b) Contrapositive: "if $x$ is not a multiple of 10 **and** $y$ is not a multiple of 10, then $xy$ is not a multiple of 10" (De Morgan turns "or" into "and"). It is equivalent to (a), so it is also **false**, with the same counterexample $x=2,y=5$.

**Step 3.** (c) Converse: "if $x$ or $y$ is a multiple of 10, then $xy$ is a multiple of 10". Direct proof: if $x=10k$, then $xy=10(ky)$, a multiple of 10. The case $y=10k$ is the same. So (c) is **true**.
:::

::: mcq
Q: Which formula is **not** satisfiable?
* $(\neg p\lor q)\land p\land\neg q$
- $(p\lor\neg q)\land(q\lor\neg r)\land(r\lor\neg p)$
- $(p\land\neg q)\lor(q\land\neg r)\lor(r\land\neg p)$
- $(p\lor q)\land(\neg p\lor\neg q)$
> $p=T$ and $q=F$ are forced, and then $\neg p\lor q$ is false. It came in the Spring 2026 midterm and the Fall 2025 final.
Q: Contrapositive of "if $x+y\ge2$ then $x\ge1$ or $y\ge1$"?
- if $x+y<2$ then $x<1$ and $y<1$
* if $x<1$ and $y<1$ then $x+y<2$
- if $x<1$ or $y<1$ then $x+y<2$
- if $x\ge1$ or $y\ge1$ then $x+y\ge2$
> Swap and negate. The negation of "or" is "**and**" (De Morgan).
Q: To prove "there is no largest integer" by contradiction, first assume...
- every integer is the largest
* there is a largest integer $N$
- there is no largest integer
- $N+1$ is not an integer
> Then $N+1$ is an integer greater than $N$: contradiction.
Q: A counterexample to "$x^2>x$ for every real $x$"?
- $x=2.5$
- $x=-1.5$
- $x=1.5$
* $x=\frac12$
> $\frac14>\frac12$ is false.
Q: CNF is...
- an OR of ANDs
* an AND of ORs
- always a tautology
- a truth table
> DNF is the OR of ANDs.
:::

=== lec3 | lectures | Lecture 3 | Sets, sequences and relations | Lecture 3, 60 slides. Rosen 2.1, 2.2, 2.4 and 9.1
## Sets
Sets are basic building blocks of discrete maths. They matter for counting, and programming languages have set operations. We use **naive set theory** (no formal axioms).

- A **set** is an **unordered** collection of objects (the students in this class, the chairs in this room).
- The objects are its **elements** or **members**. The set **contains** its elements.
- $a\in A$: $a$ is an element of $A$. $a\notin A$: $a$ is not a member of $A$.

::: rule Roster method (list the elements)
$S=\{a,b,c,d\}$.
- **Order does not matter**: $\{a,b,c,d\}=\{b,c,a,d\}$.
- **Repeats do not count**: $\{a,b,c,d\}=\{a,b,c,b,c,d\}$.
- **Ellipses** $\dots$ are allowed when the pattern is clear: $\{a,b,c,d,\dots,z\}$.
:::
Roster examples (slide 7):
- Vowels in English: $V=\{a,e,i,o,u\}$.
- Odd positive integers less than 10: $O=\{1,3,5,7,9\}$.
- Positive integers less than 100: $S=\{1,2,3,\dots,99\}$.
- Integers less than 0: $S=\{\dots,-3,-2,-1\}$.

::: rule Some important sets
$\mathbb N=\{0,1,2,3,\dots\}$ natural numbers (0 is included) · $\mathbb Z=\{\dots,-2,-1,0,1,2,\dots\}$ integers · $\mathbb Z^+=\{1,2,3,\dots\}$ positive integers · $\mathbb Q$ rationals · $\mathbb R$ reals · $\mathbb R^+$ positive reals · $\mathbb C$ complex numbers
:::

**Set-builder notation** states the property every member must satisfy:
- $S=\{x\mid x\text{ is a positive integer less than }100\}$
- $O=\{x\mid x\text{ is an odd positive integer less than }10\}=\{x\in\mathbb Z^+\mid x\text{ is odd and }x<10\}$
- With a predicate: $S=\{x\mid P(x)\}$, for example $S=\{x\mid \text{Prime}(x)\}$.
- Positive rationals: $\mathbb Q^+=\{x\in\mathbb R\mid x=p/q\text{ for some positive integers }p,q\}$.

::: rule Interval notation
$[a,b]=\{x\mid a\le x\le b\}$ (closed) · $[a,b)=\{x\mid a\le x<b\}$ · $(a,b]=\{x\mid a<x\le b\}$ · $(a,b)=\{x\mid a<x<b\}$ (open). A square bracket includes the end, a round bracket does not.
:::

- **Universal set** $U$: the set of everything under consideration. It may be stated or only implied, and it depends on the context.
- **Empty set** $\varnothing=\{\}$: the set with no elements.
- A **Venn diagram** draws $U$ as a rectangle and each set as a circle inside it. Slide 11 shows $U$ with the circle $V$ of vowels $a,e,i,o,u$ (John Venn, 1834 to 1923).
- **Sets can be elements of sets**: $\{\{1,2,3\},a,\{b,c\}\}$ and $\{\mathbb N,\mathbb Z,\mathbb Q,\mathbb R\}$.

::: watch ∅ is not {∅}
$\varnothing$ has 0 elements. $\{\varnothing\}$ is a box with one thing in it: the empty set. So $|\varnothing|=0$ and $|\{\varnothing\}|=1$, and $\varnothing\ne\{\varnothing\}$.
:::

## Set equality, subsets, cardinality, power sets
::: rule Equality and subsets in logic
- **Equal**: $A=B$ iff they have the same elements: $\forall x\,(x\in A\leftrightarrow x\in B)$.
- By logical equivalence this is $\forall x\,[(x\in A\to x\in B)\land(x\in B\to x\in A)]$, so $A=B$ iff $A\subseteq B$ and $B\subseteq A$.
- **Subset**: $A\subseteq B$ iff $\forall x\,(x\in A\to x\in B)$.
- **Proper subset**: $A\subset B$ iff $A\subseteq B$ and $A\ne B$, that is $\forall x\,(x\in A\to x\in B)\land\exists x\,(x\in B\land x\notin A)$.
:::
Equality examples: $\{1,3,5\}=\{3,5,1\}$ and $\{1,5,5,5,3,3,1\}=\{1,3,5\}$.

| Idea | Meaning |
|---|---|
| $A\subseteq B$ | every element of $A$ is in $B$ |
| $A\subset B$ | proper: $A\subseteq B$ and $A\ne B$ (Venn: circle $A$ inside circle $B$) |
| $A=B$ | $A\subseteq B$ and $B\subseteq A$ |
| $\varnothing\subseteq S$ | true for **every** set $S$, because $x\in\varnothing$ is always false, so the implication is vacuously true |

**Cardinality** $|A|$ of a finite set: the number of **distinct** elements. Slide 17 examples: $|\varnothing|=0$; the English letters $S$ give $|S|=26$; $|\{1,2,3\}|=3$; $|\{\varnothing\}|=1$; the set of integers is **infinite**.

::: rule Counting
$|A|$ = number of distinct elements · $|\mathcal P(A)|=2^{|A|}$ · $|A\times B|=|A|\cdot|B|$ · $|A_1\times\dots\times A_n|=|A_1|\cdots|A_n|$ · $|A\cup B|=|A|+|B|-|A\cap B|$ · relations from $A$ to $B$: $2^{|A||B|}$ · relations on $A$ with $n$ elements: $2^{n^2}$
:::
**Power set** $\mathcal P(A)$: the set of all subsets of $A$. $\mathcal P(\{a,b\})=\{\varnothing,\{a\},\{b\},\{a,b\}\}$. If $|A|=n$ then $|\mathcal P(A)|=2^n$.

## Tuples and Cartesian products
- The **ordered $n$-tuple** $(a_1,a_2,\dots,a_n)$ has $a_1$ first, $a_2$ second, and so on, $a_n$ last.
- Two $n$-tuples are equal iff their corresponding elements are equal.
- 2-tuples are **ordered pairs**. $(a,b)=(c,d)$ iff $a=c$ and $b=d$. So $(1,2)\ne(2,1)$, unlike sets.

::: rule Cartesian product
$A\times B=\{(a,b)\mid a\in A\land b\in B\}$
$A_1\times A_2\times\cdots\times A_n=\{(a_1,a_2,\dots,a_n)\mid a_i\in A_i\text{ for }i=1,2,\dots,n\}$
A subset $R\subseteq A\times B$ is called a **relation** from $A$ to $B$.
:::
Order matters, so usually $A\times B\ne B\times A$.

::: ex Product of two sets {Lecture 3, slide 20}
$A=\{a,b\}$, $B=\{1,2,3\}$. Find $A\times B$.
---
1. Step 1: Take each element of $A$ in turn as the **first** coordinate.
2. Step 2: Pair it with every element of $B$ as the second coordinate.
3. Step 3: $A\times B=\{(a,1),(a,2),(a,3),(b,1),(b,2),(b,3)\}$.
4. Check: $|A\times B|=2\cdot3=6$ pairs.
:::

::: ex Product of three sets {Lecture 3, slide 21}
What is $A\times B\times C$ where $A=\{0,1\}$, $B=\{1,2\}$, $C=\{0,1,2\}$?
---
1. Step 1: Count first: $2\cdot2\cdot3=12$ triples.
2. Step 2: Fix the first coordinate (from $A$), then the second (from $B$), and run the third through $C$.
3. Step 3: $A\times B\times C=\{(0,1,0),(0,1,1),(0,1,2),(0,2,0),(0,2,1),(0,2,2),$ $(1,1,0),(1,1,1),(1,1,2),(1,2,0),(1,2,1),(1,2,2)\}$.
:::

## Set operations
Propositional logic and set theory are both examples of a **Boolean algebra**. Each set operator matches a logic operator. There is always a universal set $U$, and all sets are subsets of $U$.

!fig venn | Union, intersection, difference, complement and symmetric difference.
| Operation | Definition | Logic partner |
|---|---|---|
| $A\cup B$ | $\{x\mid x\in A\lor x\in B\}$: in $A$ **or** in $B$ | $\lor$ |
| $A\cap B$ | $\{x\mid x\in A\land x\in B\}$: in $A$ **and** in $B$ | $\land$ |
| $\overline A$ (also $A^c$) | $U-A=\{x\in U\mid x\notin A\}$ | $\neg$ |
| $A-B=A\cap\overline B$ | $\{x\mid x\in A\land x\notin B\}$ | $p\land\neg q$ |
| $A\oplus B=(A-B)\cup(B-A)$ | in exactly one of them | $\oplus$ |

- Two sets are **disjoint** if $A\cap B=\varnothing$.
- $A-B$ is also called the **complement of $B$ with respect to $A$**.
- Venn shading: union shades both circles; intersection shades only the overlap; complement shades everything outside $A$; $A-B$ shades the part of $A$ outside $B$; $A\oplus B$ shades both circles except the overlap.

::: ex Union, intersection, complement {Lecture 3, slides 24 to 26}
(a) $\{1,2,3\}\cup\{3,4,5\}$. (b) $\{1,2,3\}\cap\{3,4,5\}$. (c) $\{1,2,3\}\cap\{4,5,6\}$. (d) $U$ is the positive integers less than 100. Find the complement of $\{x\mid x>70\}$.
---
1. Step 1 (a): Take everything that is in either set, once: $\{1,2,3,4,5\}$.
2. Step 2 (b): Keep only what is in both: $\{3\}$.
3. Step 3 (c): Nothing is in both: $\varnothing$. So these two sets are **disjoint**.
4. Step 4 (d): Keep the members of $U$ that are not $>70$: $\{x\mid x\le70\}$ (inside $U$, that is $1,\dots,70$).
:::

::: rule Inclusion-exclusion (two sets)
$$|A\cup B|=|A|+|B|-|A\cap B|$$
The overlap is counted twice when you add $|A|+|B|$, so subtract it once.
:::
Slide 28 example: to count students who are math majors **or** CS majors, add the math majors and the CS majors, then subtract the joint math/CS majors. (The formula for $n$ sets comes later, in Chapters 6 and 8.)

::: ex All operations at once {Lecture 3, slides 29 and 30}
$U=\{0,1,\dots,10\}$, $A=\{1,2,3,4,5\}$, $B=\{4,5,6,7,8\}$. Find $A\cup B,\ A\cap B,\ \overline A,\ \overline B,\ A-B,\ B-A,\ A\oplus B$.
---
1. Step 1: $A\cup B=\{1,2,3,4,5,6,7,8\}$, $A\cap B=\{4,5\}$.
2. Step 2: Complements are taken inside $U$: $\overline A=\{0,6,7,8,9,10\}$, $\overline B=\{0,1,2,3,9,10\}$.
3. Step 3: $A-B=\{1,2,3\}$, $B-A=\{6,7,8\}$.
4. Step 4: $A\oplus B=(A-B)\cup(B-A)=\{1,2,3,6,7,8\}$.
:::

::: rule Set identities (same as the laws of logic)
- **Identity** $A\cup\varnothing=A,\ A\cap U=A$
- **Domination** $A\cup U=U,\ A\cap\varnothing=\varnothing$
- **Idempotent** $A\cup A=A,\ A\cap A=A$
- **Complementation** $\overline{\overline A}=A$
- **Commutative** $A\cup B=B\cup A,\ A\cap B=B\cap A$
- **Associative** $A\cup(B\cup C)=(A\cup B)\cup C,\ A\cap(B\cap C)=(A\cap B)\cap C$
- **Distributive** $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$ and $A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$
- **De Morgan** $\overline{A\cup B}=\overline A\cap\overline B,\ \overline{A\cap B}=\overline A\cup\overline B$
- **Absorption** $A\cup(A\cap B)=A,\ A\cap(A\cup B)=A$
- **Complement** $A\cup\overline A=U,\ A\cap\overline A=\varnothing$
:::
**Three ways to prove an identity** (slide 34):
1. Show each side is a subset of the other.
2. Use set-builder notation and the laws of propositional logic.
3. Make a **membership table**: like a truth table, 1 = the element is in the set, 0 = it is not. The identity holds if the two final columns match in every row.

::: ex Membership table {Lecture 3, slide 35}
Construct a membership table to show the distributive law $A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$.
---
1. Step 1: Three sets give $2^3=8$ rows. List $A,B,C$ from 111 down to 000.
2. Step 2: Build the left side: column $B\cap C$ (1 only when both are 1), then $A\cup(B\cap C)$ (1 when either is 1).
3. Step 3: Build the right side: $A\cup B$, $A\cup C$, then their intersection.
4. Step 4: Compare column 5 with column 8.

| $A$ | $B$ | $C$ | $B\cap C$ | $A\cup(B\cap C)$ | $A\cup B$ | $A\cup C$ | $(A\cup B)\cap(A\cup C)$ |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | **1** | 1 | 1 | **1** |
| 1 | 1 | 0 | 0 | **1** | 1 | 1 | **1** |
| 1 | 0 | 1 | 0 | **1** | 1 | 1 | **1** |
| 1 | 0 | 0 | 0 | **1** | 1 | 1 | **1** |
| 0 | 1 | 1 | 1 | **1** | 1 | 1 | **1** |
| 0 | 1 | 0 | 0 | **0** | 1 | 0 | **0** |
| 0 | 0 | 1 | 0 | **0** | 0 | 1 | **0** |
| 0 | 0 | 0 | 0 | **0** | 0 | 0 | **0** |

Columns 5 and 8 (bold) are identical, so the identity holds.
:::

::: rule Generalised unions and intersections
$$\bigcup_{i=1}^nA_i=A_1\cup A_2\cup\dots\cup A_n\qquad\bigcap_{i=1}^nA_i=A_1\cap A_2\cap\dots\cap A_n$$
These are well defined because $\cup$ and $\cap$ are associative.
:::

::: ex Generalised union and intersection {Lecture 3, slide 36}
For $i=1,2,\dots$ let $A_i=\{i,i+1,i+2,\dots\}$. Find $\bigcup_{i=1}^nA_i$ and $\bigcap_{i=1}^nA_i$.
---
1. Step 1: Write the sets: $A_1=\{1,2,3,\dots\}$, $A_2=\{2,3,\dots\}$, ..., $A_n=\{n,n+1,\dots\}$. Each one is inside the one before.
2. Step 2: The union is the biggest one: $\bigcup_{i=1}^nA_i=\{1,2,3,\dots\}$.
3. Step 3: The intersection is the smallest one: $\bigcap_{i=1}^nA_i=\{n,n+1,n+2,\dots\}=A_n$.
:::

## Sequences and recurrences
A **sequence** is an ordered list, such as $1,2,3,5,8$ or $1,3,9,27,81,\dots$

::: rule Sequence, term, string
- A **sequence** is a **function** from a subset of the integers (usually $\{0,1,2,\dots\}$ or $\{1,2,3,\dots\}$) to a set $S$.
- $a_n$ is the image of $n$ (like $f(n)$). $a_n$ is called a **term**.
- A **string** is a **finite** sequence of characters from a finite set (an **alphabet**). The empty string is $\lambda$. The string abcde has length 5.
:::
Slide 40 example: $a_n=\frac1n$ gives $\{a_n\}=\{a_1,a_2,a_3,\dots\}=1,\frac12,\frac13,\frac14,\dots$

::: rule Recurrence relation
- A **recurrence relation** for $\{a_n\}$ expresses $a_n$ in terms of one or more earlier terms $a_0,a_1,\dots,a_{n-1}$, for all integers $n\ge n_0$ ($n_0$ a nonnegative integer).
- A sequence is a **solution** of the recurrence if its terms satisfy it.
- The **initial conditions** give the terms before the first one where the recurrence takes effect.
:::

::: ex Recurrence, one initial condition {Lecture 3, slide 43}
$a_n=a_{n-1}+3$ for $n=1,2,3,\dots$ and $a_0=2$. Find $a_1,a_2,a_3$.
---
1. Step 1: The initial condition is $a_0=2$.
2. Step 2: $a_1=a_0+3=2+3=5$.
3. Step 3: $a_2=a_1+3=5+3=8$.
4. Step 4: $a_3=a_2+3=8+3=11$.
:::

::: ex Recurrence, two initial conditions {Lecture 3, slide 44}
$a_n=a_{n-1}-a_{n-2}$ for $n=2,3,4,\dots$ with $a_0=3$, $a_1=5$. Find $a_2,a_3$.
---
1. Step 1: The initial conditions are $a_0=3$ and $a_1=5$ (two, because the recurrence looks two steps back).
2. Step 2: $a_2=a_1-a_0=5-3=2$.
3. Step 3: $a_3=a_2-a_1=2-5=-3$.
:::

::: rule Fibonacci sequence
Initial conditions $f_0=0,\ f_1=1$. Recurrence $f_n=f_{n-1}+f_{n-2}$.
:::

::: ex Fibonacci terms {Lecture 3, slide 45}
Find $f_2,f_3,f_4,f_5,f_6$.
---
1. Step 1: $f_2=f_1+f_0=1+0=1$.
2. Step 2: $f_3=f_2+f_1=1+1=2$.
3. Step 3: $f_4=f_3+f_2=2+1=3$.
4. Step 4: $f_5=f_4+f_3=3+2=5$.
5. Step 5: $f_6=f_5+f_4=5+3=8$.
:::

Useful sequences (slide 46, Table 1), starting at $n=1$:

| $n$th term | First 10 terms |
|---|---|
| $n^2$ | 1, 4, 9, 16, 25, 36, 49, 64, 81, 100, ... |
| $n^3$ | 1, 8, 27, 64, 125, 216, 343, 512, 729, 1000, ... |
| $n^4$ | 1, 16, 81, 256, 625, 1296, 2401, 4096, 6561, 10000, ... |
| $2^n$ | 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, ... |
| $3^n$ | 3, 9, 27, 81, 243, 729, 2187, 6561, 19683, 59049, ... |
| $n!$ | 1, 2, 6, 24, 120, 720, 5040, 40320, 362880, 3628800, ... |
| $f_n$ | 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, ... |

## Summations and products
::: rule Summation and product notation
$\sum_{j=m}^{n}a_j=\sum_{m\le j\le n}a_j=a_m+a_{m+1}+\dots+a_n$. The variable $j$ is the **index of summation**. It runs through all integers from its **lower limit** $m$ to its **upper limit** $n$.
Product (optional): $\prod_{j=m}^{n}a_j=\prod_{m\le j\le n}a_j=a_m\times a_{m+1}\times\dots\times a_n$.
:::

::: rule Useful sums (slide 49, Table 2)
$$\sum_{k=0}^n ar^k=\frac{ar^{n+1}-a}{r-1}\ (r\ne0,\ r\ne1)\ \text{(geometric series)}\qquad\sum_{k=1}^nk=\frac{n(n+1)}2$$
$$\sum_{k=1}^nk^2=\frac{n(n+1)(2n+1)}6\qquad\sum_{k=1}^nk^3=\frac{n^2(n+1)^2}4$$
$$\sum_{k=0}^{\infty}x^k=\frac1{1-x}\ (|x|<1)\qquad\sum_{k=1}^{\infty}kx^{k-1}=\frac1{(1-x)^2}\ (|x|<1)$$
The finite ones can be proved by induction. The infinite ones need calculus.
:::

::: watch Count the terms before you use a formula
$\sum_{k=0}^n$ has $n+1$ terms and $\sum_{k=1}^n$ has $n$. The geometric formula starts at $k=0$ and has $r^{n+1}$ on top. Example: $\sum_{k=0}^{7}3\cdot2^k=\frac{3\cdot2^8-3}{2-1}=765$.
:::

## Relations
::: rule Binary relations
- A **binary relation from $A$ to $B$** is a subset $R\subseteq A\times B$.
- A **binary relation on $A$** is a subset of $A\times A$ (a relation from $A$ to $A$).
- Relations are more general than functions. A **function** is a relation where **exactly one** element of $B$ is related to each element of $A$.
:::

::: ex Relation from A to B, drawn two ways {Lecture 3, slide 51}
$A=\{0,1,2\}$, $B=\{a,b\}$, $R=\{(0,a),(0,b),(1,a),(2,b)\}$. Show $R$ as a graph and as a table.
---
1. Step 1: Check every pair has its first entry in $A$ and second in $B$. So $R\subseteq A\times B$ is a relation from $A$ to $B$.
2. Step 2 (graph): put $0,1,2$ on the left and $a,b$ on the right. Draw an arrow for each pair: $0\to a$, $0\to b$, $1\to a$, $2\to b$.
3. Step 3 (table): rows are elements of $A$, columns elements of $B$, a × for each pair:

| $R$ | $a$ | $b$ |
|---|---|---|
| 0 | × | × |
| 1 | × | |
| 2 | | × |

4. Note: $R$ is **not a function**, because 0 is related to two elements.
:::

!graph dir | 0 0 0; 1 0 1; 2 0 2; a 2 0.5; b 2 1.5 | 0-a; 0-b; 1-a; 2-b | Slide 51: the relation R from A={0,1,2} to B={a,b}.

Relations on a set (slide 52):
- $A=\{a,b,c\}$: $R=\{(a,a),(a,b),(a,c)\}$ is a relation on $A$.
- $A=\{1,2,3,4\}$, $R=\{(a,b)\mid a\text{ divides }b\}$: $(1,1),(1,2),(1,3),(1,4),(2,2),(2,4),(3,3),(4,4)$.

::: ex How many relations on a set? {Lecture 3, slide 53}
How many relations are there on a set $A$ with $n$ elements?
---
1. Step 1: A relation on $A$ is the same thing as a subset of $A\times A$.
2. Step 2: $A\times A$ has $n^2$ elements.
3. Step 3: A set with $m$ elements has $2^m$ subsets.
4. Step 4: So there are $2^{|A|^2}=2^{n^2}$ relations on $A$. For $n=3$: $2^9=512$.
:::

The six relations on the integers used on slides 54 to 57:
$R_1=\{(a,b)\mid a\le b\}$, $R_2=\{(a,b)\mid a>b\}$, $R_3=\{(a,b)\mid a=b\text{ or }a=-b\}$, $R_4=\{(a,b)\mid a=b\}$, $R_5=\{(a,b)\mid a=b+1\}$, $R_6=\{(a,b)\mid a+b\le3\}$.

::: ex Which relations contain each pair? {Lecture 3, slide 54}
Which of $R_1,\dots,R_6$ contain $(1,1)$, $(1,2)$, $(2,1)$, $(1,-1)$, $(2,2)$?
---
1. Step 1: For each pair, put $a$ and $b$ into each defining condition and keep the relations where it is true.
2. Step 2: $(1,1)$: $1\le1$, $1=1$, $1+1\le3$. In $R_1,R_3,R_4,R_6$.
3. Step 3: $(1,2)$: $1\le2$, $1+2\le3$. In $R_1,R_6$.
4. Step 4: $(2,1)$: $2>1$, $2=1+1$, $2+1\le3$. In $R_2,R_5,R_6$.
5. Step 5: $(1,-1)$: $1>-1$, $1=-(-1)$, $1+(-1)\le3$. In $R_2,R_3,R_6$.
6. Step 6: $(2,2)$: $2\le2$, $2=2$ (and $2+2=4>3$, so not $R_6$). In $R_1,R_3,R_4$.
7. Note: these relations are on an infinite set, and each relation is an infinite set.
:::

::: rule Two properties to test
**Reflexive**: $(a,a)\in R$ for **every** $a\in A$. In symbols: $\forall x\,[x\in U\to(x,x)\in R]$. One missing pair and it fails.
**Symmetric**: whenever $(a,b)\in R$, also $(b,a)\in R$. In symbols: $\forall x\forall y\,[(x,y)\in R\to(y,x)\in R]$.
(**Transitive**, used in the exams: $(a,b)$ and $(b,c)$ in $R$ give $(a,c)\in R$.)
:::
**How to test**: to say **yes**, argue it for all elements. To say **no**, give **one** pair with numbers that breaks the rule, as the slides do.

| Relation on the integers | Reflexive | Symmetric |
|---|---|---|
| $R_1$: $a\le b$ | yes | no ($3\le4$ but $4\not\le3$) |
| $R_2$: $a>b$ | no ($3\not>3$) | no ($4>3$ but $3\not>4$) |
| $R_3$: $a=b$ or $a=-b$ | yes | yes |
| $R_4$: $a=b$ | yes | yes |
| $R_5$: $a=b+1$ | no ($3\ne3+1$) | no ($4=3+1$ but $3\ne4+1$) |
| $R_6$: $a+b\le3$ | no ($4+4\not\le3$) | yes |

$R_6$ fails reflexivity whenever $2a>3$, that is for every $a\ge2$.

More examples (slides 56 and 58):
- On $A=\{1,2,3\}$ a reflexive relation **must include** $(1,1),(2,2),(3,3)$ (it may have more pairs).
- Equality $=$ is reflexive (every number equals itself) and symmetric (if $x=y$ then $y=x$).
- The subset relation $\subseteq$ is reflexive, because $A\subseteq A$ for every set.
- "Greater than" $>$ is not reflexive ($x>x$ is never true) and not symmetric ($5>3$ but $3>5$ is false).

::: watch Empty relation
The **empty relation** on a **non-empty** set is symmetric and transitive (nothing breaks the rule), but **not reflexive** (no $(a,a)$ is in it).
On the **empty set** $A=\varnothing$, the empty relation **is** reflexive, vacuously (slide 55 note): there is no $a$ to check.
:::

::: ex Combining relations {Lecture 3, slide 59}
$A=\{1,2,3\}$, $B=\{1,2,3,4\}$, $R_1=\{(1,1),(2,2),(3,3)\}$, $R_2=\{(1,1),(1,2),(1,3),(1,4)\}$. Find $R_1\cup R_2$, $R_1\cap R_2$, $R_1-R_2$, $R_2-R_1$.
---
1. Step 1: Relations are sets of pairs, so use the normal set operations on the pairs.
2. Step 2: $R_1\cup R_2=\{(1,1),(1,2),(1,3),(1,4),(2,2),(3,3)\}$ (every pair in either, $(1,1)$ once).
3. Step 3: $R_1\cap R_2=\{(1,1)\}$ (the only common pair).
4. Step 4: $R_1-R_2=\{(2,2),(3,3)\}$.
5. Step 5: $R_2-R_1=\{(1,2),(1,3),(1,4)\}$.
:::

::: ex End-of-lecture practice {Lecture 3, slide 60}
1) Prove or disprove: (a) $A\cap(B-A)=A$. (b) $A\cup(B-A)=A\cup B$. (c) $A-B=B-A$. (d) $A\cup B=A\cap B$. 2) Does a sequence starting $-2,1,-1,-2$ satisfy $a_n=2a_{n-1}+a_{n-2}-1$?
---
1. Step 1 (a): $B-A$ has nothing from $A$, so $A\cap(B-A)=\varnothing$. **False** in general. Counterexample $A=\{1\},B=\{2\}$: $A\cap(B-A)=\{1\}\cap\{2\}=\varnothing\ne\{1\}$.
2. Step 2 (b): **True**. $A\cup(B-A)=A\cup(B\cap\overline A)=(A\cup B)\cap(A\cup\overline A)$ (distributive) $=(A\cup B)\cap U$ (complement) $=A\cup B$ (identity).
3. Step 3 (c): **False**: $A=\{1\},B=\{2\}$ gives $A-B=\{1\}\ne\{2\}=B-A$.
4. Step 4 (d): **False**: the same sets give $A\cup B=\{1,2\}\ne\varnothing=A\cap B$.
5. Step 5 (2): Use $a_0=-2,a_1=1$. $a_2=2a_1+a_0-1=2(1)+(-2)-1=-1$ ✓. $a_3=2a_2+a_1-1=2(-1)+1-1=-2$ ✓. **Yes**, the terms satisfy it.
:::

::: mcq
Q: $A=\{\varnothing,\{\varnothing\}\}$. What is $|\mathcal P(A)|$?
- 2
* 4
- 8
- 16
> $A$ has 2 elements, so $2^2=4$.
Q: How many relations are possible on a set with 4 elements?
- $2^4$
- $4^2$
* $2^{16}$
- $4!$
> $2^{n^2}$ with $n=4$.
Q: $|A|=10,|B|=8,|A\cap B|=3$. Then $|A\cup B|$ is...
- 18
* 15
- 21
- 13
> $10+8-3$.
Q: Which relation on the integers is **not** symmetric?
- $a=b$
- $a+b\le3$
* $a\le b$
- $a=b$ or $a=-b$
> $3\le4$ but not $4\le3$.
Q: $A\oplus B$ equals...
- $(A-B)\cap(B-A)$
- $A\cup B$
* $(A\cup B)-(A\cap B)$
- $A\cap B$
> Also $(A-B)\cup(B-A)$.
:::

=== lec4 | lectures | Lecture 4 | Graphs: types, degrees, representation, isomorphism | Lecture 4, 42 slides. Rosen 10.1 to 10.3
## What a graph is
$G=(V,E)$: a non-empty set of **vertices** and a set of **edges**. Only the connections matter, not how you draw it.

- Each edge has one or two vertices, called its **endpoints**. The edge **connects** its endpoints.
- Edge lengths, crossings and the shape of the vertices do not matter. Only who is joined to whom.
- A graph with an infinite vertex set is an **infinite graph**. A finite vertex set gives a **finite graph**. The course uses finite graphs only.

!graph | a 0 0; b 2 0; c 0 1.3; d 2 1.3 | a-b; a-c; a-d; b-d; c-d | A simple graph with 4 vertices and 5 edges.

The slide's own example has 4 vertices and 5 edges: $a$, $b$ on top, $d$, $c$ below, edges $ab$, $dc$, $bc$ and the two crossing diagonals $ac$ and $bd$.

## Kinds of graphs
- **Simple graph**: each edge joins two **different** vertices, and no two edges join the same pair.
- **Multigraph**: may have **multiple edges** between the same two vertices. If $m$ edges join $u$ and $v$, then $\{u,v\}$ is an edge of **multiplicity $m$**.
- **Loop**: an edge from a vertex to itself.
- **Pseudograph**: may have loops **and** multiple edges.
- **Directed graph (digraph)**: every edge is an **ordered pair** $(u,v)$. The edge **starts at $u$** and **ends at $v$**. Graphs whose edges have no order are **undirected**.
- **Simple directed graph**: no loops and no multiple edges.
- **Directed multigraph**: may have multiple directed edges. If $m$ edges go from $u$ to $v$, then $(u,v)$ has multiplicity $m$.

!graph | a 0 0; b 2 0; c 1 1.5 | a-b; a-c; a-c; b-c; b-c; b-b; c-c | Slide 5: a pseudograph with multiple edges (a to c twice, b to c twice) and loops at b and c.

!graph dir | a 0 0; b 2 0; c 1 1.5 | a-b; a-c; b-c; c-b | Slide 7: a simple directed graph with 3 vertices and 4 edges.

!graph dir | a 0 0; b 2 0; c 1 1.5 | a-b; a-c  l; a-c  r; b-c  l; b-c  r; b-b; c-c | Slide 7: a directed multigraph. (a,b) has multiplicity 1 and (b,c) has multiplicity 2.

::: watch No standard words
Books use different names for graph types. Always check which words the question uses. In this course, a loop makes it a pseudograph (undirected) and a "simple" graph has no loops and no multiple edges.
:::

::: rule Name the graph: ask three questions
**Directed? Multiple edges? Loops?**

| Type | Edges | Multiple edges | Loops |
|---|---|---|---|
| Simple graph | undirected | no | no |
| Multigraph | undirected | yes | no |
| Pseudograph | undirected | yes | yes |
| Simple directed graph | directed | no | no |
| Directed multigraph | directed | yes | yes |
| Mixed graph | both | yes | yes |
:::
**Models**: friendship graph (undirected), influence graph (directed), web graph, citation graph, airline routes (directed multigraph), roads (vertices = crossings), computer networks (several links: multigraph, diagnostic loops: pseudograph).

## Graph models
Pick the graph type that keeps the feature that matters.

| Network question | Graph to use |
|---|---|
| Are two data centers linked at all? Links work both ways. | simple graph |
| How many links join two data centers? | multigraph |
| Data centers have diagnostic links to themselves | pseudograph (loops) |
| Several one-way links | directed multigraph |
| Only "is there at least one one-way link?" | directed graph without multiple edges |

In the computer network models the vertices are data centers and the edges are communication links. The slide's simple graph joins SF–LA, SF–Denver, LA–Denver, Denver–Chicago, Chicago–Detroit, Chicago–Washington, Detroit–New York and New York–Washington.

| Model | Vertices | Edges |
|---|---|---|
| Friendship graph | people | undirected: they are friends |
| Collaboration graph | people | undirected: they work together in a set way |
| Influence graph | people | directed: from $x$ to $y$ if $x$ can influence $y$ |
| Web graph | web pages | directed: one page links to another (a snapshot in time) |
| Citation network | research papers | directed: from a paper to each paper it cites |
| Airline network | airports | directed multigraph: one edge per flight, departure to destination |
| Road network | intersections | roads: undirected for two-way, directed for one-way |

Graphs are also used for communication, information, software design, transportation and biological networks.

!graph dir | L 0 0; B 2 0; D 0 1.5; F 1.5 1.5; Y 3 1.5 | B-L; D-L; D-B; D-F; F-B; Y-F; B-Y; Y-B | Slide 13 influence graph. L = Linda, B = Brian, D = Deborah, F = Fred, Y = Yvonne.

::: ex Read the influence graph {Lecture 4, slide 13}
Edges: Brian to Linda, Deborah to Linda, Deborah to Brian, Deborah to Fred, Fred to Brian, Yvonne to Fred, Brian to Yvonne, Yvonne to Brian. Who influences whom?
---
1. Step 1: An arrow from $x$ to $y$ means $x$ can influence $y$. It is a directed graph because influence has a direction.
2. Step 2: Deborah has arrows out to Linda, Brian and Fred and no arrow in. She influences three people and nobody influences her.
3. Step 3: Linda has arrows in (from Brian and Deborah) and none out. She influences nobody.
4. Step 4: Brian and Yvonne have arrows both ways, so they influence each other.
:::

## Degree
- **Adjacent** vertices share an edge. The edge is **incident** with both.
- $N(v)$ is the neighbourhood of $v$.
- $\deg(v)$ = number of edge ends at $v$. **A loop counts twice.**
- Degree 0: isolated. Degree 1: pendant.

::: rule Definitions from the slides
**Adjacent (neighbours)**: $u$ and $v$ are adjacent if an edge $e$ joins them. Then $e$ is **incident with** $u$ and $v$, and $e$ **connects** $u$ and $v$.
**Neighbourhood**: $N(v)$ is the set of all neighbours of $v$. For a set $A\subseteq V$:
$$N(A)=\bigcup_{v\in A}N(v)$$
the vertices adjacent to at least one vertex of $A$.
**Degree** (undirected): $\deg(v)$ is the number of edges incident with $v$, but a **loop adds 2**.
:::

!graph | b 1 0; c 2 0; d 3 0; a 0 1.3; f 1 1.3; e 2 1.3; g 3 1.3 | a-b; a-f; b-c; b-f; b-e; c-f; c-e; c-d; f-e | Slide 18, graph G (simple).

!graph | a 0 0; b 1.5 0; c 3 0; e 0 1.5; d 1.5 1.5 | a-b; a-d; a-e; a-e; b-e; b-d; b-c; b-b; e-d; e-d; e-d | Slide 18, graph H (pseudograph): 2 edges a to e, 3 edges e to d, a loop at b.

::: ex Degrees and neighbourhoods {Lecture 4, slide 18}
Find the degree and neighbourhood of every vertex in $G$ and in $H$ above.
---
1. Step 1 ($G$): Count the edges at each vertex. $\deg(a)=2$, $\deg(b)=\deg(c)=\deg(f)=4$, $\deg(d)=1$, $\deg(e)=3$, $\deg(g)=0$.
2. Step 2 ($G$): List the vertices at the other end of those edges. $N(a)=\{b,f\}$, $N(b)=\{a,c,e,f\}$, $N(c)=\{b,d,e,f\}$, $N(d)=\{c\}$, $N(e)=\{b,c,f\}$, $N(f)=\{a,b,c,e\}$, $N(g)=\emptyset$.
3. Step 3 ($H$): Count multiple edges one by one and a loop as 2. $\deg(a)=4$, $\deg(b)=\deg(e)=6$, $\deg(c)=1$, $\deg(d)=5$.
4. Step 4 ($H$): A neighbour is listed once, even with several edges. The loop makes $b$ its own neighbour. $N(a)=\{b,d,e\}$, $N(b)=\{a,b,c,d,e\}$, $N(c)=\{b\}$, $N(d)=\{a,b,e\}$, $N(e)=\{a,b,d\}$.
5. Check: $G$: $2+4+4+1+3+4+0=18=2\cdot9$ edges. $H$: $4+6+1+5+6=22=2\cdot11$ edges.
:::

## Directed degree
- For an edge $(u,v)$: $u$ is the **initial vertex** and is **adjacent to** $v$. $v$ is the **terminal (end) vertex** and is **adjacent from** $u$. A loop has the same initial and terminal vertex.
- **In-degree** $\deg^-(v)$: edges that end at $v$. **Out-degree** $\deg^+(v)$: edges that start at $v$. A loop adds **1 to each**.

!graph dir | a 0 0; b 1.5 0; c 3 0; e 0 1.5; d 1.5 1.5; f 3 1.5 | a-a; a-b; a-c; c-b; c-c; b-d; a-e; e-a; e-e; e-d; d-e; d-c | Slide 20, directed graph G with 12 edges. f is isolated.

::: ex In-degree and out-degree {Lecture 4, slide 20}
Find $\deg^-$ and $\deg^+$ of every vertex of the directed graph $G$ above.
---
1. Step 1: For $\deg^-(v)$ count the arrow heads at $v$. A loop counts once. $\deg^-(a)=2$, $\deg^-(b)=2$, $\deg^-(c)=3$, $\deg^-(d)=2$, $\deg^-(e)=3$, $\deg^-(f)=0$.
2. Step 2: For $\deg^+(v)$ count the arrows that leave $v$. A loop counts once. $\deg^+(a)=4$, $\deg^+(b)=1$, $\deg^+(c)=2$, $\deg^+(d)=2$, $\deg^+(e)=3$, $\deg^+(f)=0$.
3. Check (Theorem 3): $2+2+3+2+3+0=12$ and $4+1+2+2+3+0=12$, the number of edges.
:::

::: rule Degree theorems
**Handshake** (undirected): $\displaystyle\sum_{v}\deg(v)=2|E|$. So the number of odd-degree vertices is even.
**Directed**: $\displaystyle\sum_v\deg^-(v)=\sum_v\deg^+(v)=|E|$, where $\deg^-$ is **in** and $\deg^+$ is **out**. A loop adds 1 to each.
:::
::: tip Use it as a check
Add all your degrees. If the sum is not $2|E|$, you miscounted.
:::

## Special graphs
!fig special | Complete, cycle, wheel, cube and complete bipartite graphs.
| Graph | Vertices | Edges | Bipartite? |
|---|---|---|---|
| Complete $K_n$ | $n$ | $\frac{n(n-1)}2$ | only $n\le2$ |
| Cycle $C_n$ ($n\ge3$) | $n$ | $n$ | only if $n$ is **even** |
| Wheel $W_n$ | $n+1$ | $2n$ | never |
| Cube $Q_n$ | $2^n$ | $n2^{n-1}$ | always |
| Complete bipartite $K_{m,n}$ | $m+n$ | $mn$ | always |

::: rule Definitions of the special graphs
**Complete graph $K_n$**: the simple graph with exactly one edge between each pair of distinct vertices.
**Cycle $C_n$** ($n\ge3$): vertices $v_1,\dots,v_n$ and edges $\{v_1,v_2\},\{v_2,v_3\},\dots,\{v_{n-1},v_n\},\{v_n,v_1\}$.
**Wheel $W_n$** ($n\ge3$): take $C_n$, add one new vertex, and join it to all $n$ vertices of the cycle.
**$n$-cube $Q_n$**: $2^n$ vertices, one for each bit string of length $n$. Two vertices are joined when their strings differ in **exactly one** bit.
**Complete bipartite $K_{m,n}$**: vertex set split into $V_1$ with $m$ vertices and $V_2$ with $n$ vertices, with an edge from **every** vertex of $V_1$ to **every** vertex of $V_2$ (and none inside a part).
:::

!graph | 10 0 0; 11 1.5 0; 00 0 1.5; 01 1.5 1.5 | 00-01; 00-10; 01-11; 10-11 | $Q_2$: a square on 00, 01, 10, 11.

!graph | 110 1 0; 111 3 0; 010 0 0.6; 011 2 0.6; 100 1 2; 101 3 2; 000 0 2.6; 001 2 2.6 | 000-001; 000-010; 000-100; 001-011; 001-101; 010-011; 010-110; 011-111; 100-101; 100-110; 101-111; 110-111 | $Q_3$: a cube. Each vertex has 3 neighbours, and there are 12 edges.

**Sparse** graph: far fewer edges than the maximum $\frac{n(n-1)}2$ (undirected) or $n(n-1)$ (directed).

## Bipartite graphs
$V$ splits into two sets, and every edge goes **between** them, never inside.

**Definition (slide 25)**: a simple graph is **bipartite** if $V$ can be split into two disjoint sets $V_1$ and $V_2$ so that every edge joins a vertex of $V_1$ to a vertex of $V_2$. Same thing: you can colour the vertices red and blue so that no two adjacent vertices have the same colour.

::: rule Two-colour test
Colour a vertex red, its neighbours blue, their neighbours red, and so on. If two neighbours get the same colour: **not bipartite**. A graph is bipartite exactly when it has **no odd cycle** (a triangle kills it at once). Every tree is bipartite.
:::

!graph | a 0 0; b 1.5 0; d 3 0; c 0 1.5; e 1 1.5; f 2 1.5; g 3 1.5 | a-g; a-f; a-e; a-c; b-f; b-e; b-c; d-g; d-f; d-e; d-c | Slide 25, graph G: red a, b, d on top, blue c, e, f, g below.

!graph | a 1 0; b 2 0; f 0 1; c 3 1; e 1 2; d 2 2 | a-b; a-f; a-e; b-f; b-e; b-c; b-d; f-c; f-e; f-d; c-d; e-d | Slide 25, graph H.

::: ex Is it bipartite? {Lecture 4, slide 25}
Decide whether $G$ and $H$ above are bipartite.
---
1. Step 1 ($G$): Colour $a,b,d$ red and $c,e,f,g$ blue.
2. Step 2 ($G$): Check every edge: $ag, af, ae, ac, bf, be, bc, dg, df, de, dc$ all join red to blue. So $G$ **is bipartite** with $V_1=\{a,b,d\}$, $V_2=\{c,e,f,g\}$.
3. Step 3 ($H$): Colour $a$ red. Its neighbours $f$ and $b$ must be blue.
4. Step 4 ($H$): But $f$ and $b$ are adjacent, so an edge joins two blue vertices. $H$ is **not bipartite** (triangle $a,b,f$).
:::

!graph | v1 0 0; v3 1.5 0; v5 3 0; v2 0.75 1.4; v4 2.25 1.4; v6 3.75 1.4 | v1-v2; v2-v3; v3-v4; v4-v5; v5-v6; v6-v1 | $C_6$ redrawn: $V_1=\{v_1,v_3,v_5\}$ on top, $V_2=\{v_2,v_4,v_6\}$ below.

::: ex C6 is bipartite, C3 is not {Lecture 4, slide 26}
(a) Show that $C_6$ is bipartite. (b) Show that $C_3$ is not bipartite.
---
1. Step 1 (a): Put the odd-numbered vertices in one set: $V_1=\{v_1,v_3,v_5\}$, $V_2=\{v_2,v_4,v_6\}$.
2. Step 2 (a): Each edge $v_1v_2, v_2v_3, v_3v_4, v_4v_5, v_5v_6, v_6v_1$ joins an odd and an even number, so it goes from $V_1$ to $V_2$. $C_6$ is bipartite.
3. Step 3 (b): Split the 3 vertices of $C_3$ into two non-empty sets. One set must hold two vertices.
4. Step 4 (b): In $C_3$ every vertex is joined to every other one, so those two vertices are joined inside one set. $C_3$ is not bipartite.
:::

::: ex Complete bipartite graphs {Lecture 4, slide 27}
Describe $K_{2,3}$ and $K_{3,3}$.
---
1. Step 1: $K_{2,3}$: 2 vertices on one side, 3 on the other. Each of the 2 is joined to all 3. That is $2\cdot3=6$ edges and 5 vertices.
2. Step 2: $K_{3,3}$: 3 and 3, all joined across. That is $3\cdot3=9$ edges and 6 vertices.
3. Step 3: No edge lies inside a side, so every $K_{m,n}$ is bipartite.
:::

**Uses of bipartite graphs (slide 29)**:

| Domain | Set $U$ | Set $V$ | Goal |
|---|---|---|---|
| Job matching | people | jobs | optimal assignment |
| Recommender systems | users | items | suggest new items |
| Network flow | tasks | machines | optimize allocation |
| Text mining | documents | keywords | classification |
| Social networks | actors | movies | community detection |
| Bioinformatics | drugs | diseases | predict associations |
| Cybersecurity | IPs | devices | anomaly detection |

## New graphs from old
**Subgraph**: keep some vertices and edges. **Union** $G_1\cup G_2$: all vertices and all edges of both.

::: rule Union of two simple graphs
$G_1=(V_1,E_1)$ and $G_2=(V_2,E_2)$ give $G_1\cup G_2=(V_1\cup V_2,\ E_1\cup E_2)$. An edge that is in both graphs appears once.
:::

!graph | a 0 0; b 1.5 0; c 3 0; d 0 1.5; e 1.5 1.5 | a-b; b-c; a-d; b-e; d-e; c-e | Slide 30, $G_1$.

!graph | a 0 0; b 1.5 0; c 3 0; d 0 1.5; f 3 1.5 | a-b; b-c; b-d; b-f; c-f | Slide 30, $G_2$.

!graph | a 0 0; b 1.5 0; c 3 0; d 0 1.5; e 1.5 1.5; f 3 1.5 | a-b; b-c; a-d; b-e; d-e; c-e; b-d; b-f; c-f | Slide 30, $G_1\cup G_2$.

::: ex Union of two graphs {Lecture 4, slide 30}
$G_1$: vertices $a,b,c,d,e$, edges $ab, bc, ad, be, de, ce$. $G_2$: vertices $a,b,c,d,f$, edges $ab, bc, bd, bf, cf$. Find $G_1\cup G_2$.
---
1. Step 1: Vertices: $\{a,b,c,d,e\}\cup\{a,b,c,d,f\}=\{a,b,c,d,e,f\}$.
2. Step 2: Edges: take all 6 edges of $G_1$, then add the edges of $G_2$ that are new: $bd, bf, cf$. ($ab$ and $bc$ are already there.)
3. Step 3: $G_1\cup G_2$ has 6 vertices and 9 edges: $ab, bc, ad, be, de, ce, bd, bf, cf$.
:::

## Representing a graph
!graph | a 0 0; b 2 0; c 2 1.5; d 0 1.5 | a-b; a-b; a-b; a-d; a-d; b-d; b-c; c-d; c-d; c-c | The lecture's pseudograph with loops and multiple edges.
**Adjacency list**: for each vertex write its neighbours. Best for sparse graphs.
**Adjacency matrix**: entry $(i,j)$ = number of edges from $v_i$ to $v_j$. For the graph above, order $a,b,c,d$:
$$\begin{bmatrix}0&3&0&2\\3&0&1&1\\0&1&1&2\\2&1&2&0\end{bmatrix}$$
**Incidence matrix**: one row per vertex, one **column per edge**, 1 if the edge touches the vertex.

::: ex Adjacency lists {Lecture 4, slide 32}
(1) Simple graph with edges $ab, ac, ae, cd, ce, de$. (2) Directed graph with edges $a\to b, a\to c, a\to d, a\to e$, loop at $b$, $b\to d$, $c\to a$, loop at $c$, $c\to e$, $e\to b, e\to c, e\to d$. Write the adjacency lists.
---
1. Step 1: Make one row per vertex.
2. Step 2 (undirected): Write every vertex joined to it. Each edge shows up in two rows.

| Vertex | Adjacent vertices |
|---|---|
| $a$ | $b, c, e$ |
| $b$ | $a$ |
| $c$ | $a, d, e$ |
| $d$ | $c, e$ |
| $e$ | $a, c, d$ |

3. Step 3 (directed): Write only the **terminal** vertices of edges that start at it. A loop puts the vertex in its own row.

| Initial vertex | Terminal vertices |
|---|---|
| $a$ | $b, c, d, e$ |
| $b$ | $b, d$ |
| $c$ | $a, c, e$ |
| $d$ | (none) |
| $e$ | $b, c, d$ |
:::

::: rule Adjacency matrix (slide 33)
List the vertices as $v_1,\dots,v_n$ (any order, but say which). $A_G=[a_{ij}]$ is the $n\times n$ zero-one matrix with
$$a_{ij}=\begin{cases}1 & \text{if } \{v_i,v_j\} \text{ is an edge of } G,\\ 0 & \text{otherwise.}\end{cases}$$
For a simple graph it is **symmetric** ($a_{ij}=a_{ji}$) and every diagonal entry $a_{ii}$ is 0.
:::

!graph | a 0 0; b 2 0; c 0 1.5; d 2 1.5 | a-b; a-c; a-d; b-c | Slide 34, example 1.

!graph | a 0 0; b 2 0; d 0 1.5; c 2 1.5 | a-b; a-c; b-d; c-d | Slide 34, example 2.

::: ex Adjacency matrices {Lecture 4, slide 34}
Order the vertices $a,b,c,d$. Example 1 has edges $ab, ac, ad, bc$. Example 2 has edges $ab, ac, bd, cd$. Write each adjacency matrix.
---
1. Step 1: Label rows and columns $a,b,c,d$ in that order.
2. Step 2: For each edge $\{v_i,v_j\}$ put 1 at $(i,j)$ **and** at $(j,i)$. All other entries are 0.
3. Step 3 (example 1): $\begin{bmatrix}0&1&1&1\\1&0&1&0\\1&1&0&0\\1&0&0&0\end{bmatrix}$
4. Step 4 (example 2): $\begin{bmatrix}0&1&1&0\\1&0&0&1\\1&0&0&1\\0&1&1&0\end{bmatrix}$
5. Check: each matrix is symmetric with a zero diagonal, and the row sums are the degrees.
:::

::: tip List or matrix?
A **sparse** graph (few edges compared with all possible ones): use an **adjacency list**. A **dense** graph (a high share of the possible edges): use an **adjacency matrix**.
:::

::: ex Matrix of a pseudograph {Lecture 4, slide 35}
The pseudograph drawn above has 3 edges $ab$, 2 edges $ad$, 1 edge $bc$, 1 edge $bd$, 2 edges $cd$ and a loop at $c$. Write its adjacency matrix with order $a,b,c,d$.
---
1. Step 1: Entry $(i,j)$ = the **number** of edges between $v_i$ and $v_j$. So $(a,b)=(b,a)=3$, $(a,d)=(d,a)=2$, $(c,d)=(d,c)=2$, $(b,c)=(c,b)=1$, $(b,d)=(d,b)=1$.
2. Step 2: A loop at $v_i$ gives **1** at $(i,i)$. So $(c,c)=1$.
3. Step 3: $\begin{bmatrix}0&3&0&2\\3&0&1&1\\0&1&1&2\\2&1&2&0\end{bmatrix}$
:::

::: rule Incidence matrix (slide 36)
Vertices $v_1,\dots,v_n$ and edges $e_1,\dots,e_m$. $M=[m_{ij}]$ is $n\times m$ with
$$m_{ij}=\begin{cases}1 & \text{when edge } e_j \text{ is incident with } v_i,\\ 0 & \text{otherwise.}\end{cases}$$
Rows are vertices, columns are edges.
:::

!graph | v1 0 0; v2 1.5 0; v3 3 0; v4 0.75 1.5; v5 2.25 1.5 | v1-v4 e1; v1-v5 e2; v2-v4 e3; v2-v5 e4; v3-v5 e5; v2-v3 e6 | Slide 37, simple graph with labelled edges.

!graph | v1 0 0; v2 1.5 0; v3 3 0; v4 0.75 1.5; v5 2.25 1.5 | v1-v1 e1; v1-v2 e2; v1-v2 e3; v2-v3 e4; v3-v5 e5; v2-v5 e6; v2-v4 e7; v4-v4 e8 | Slide 37, pseudograph with labelled edges.

::: ex Incidence matrices {Lecture 4, slide 37}
(1) Simple graph: $e_1=v_1v_4$, $e_2=v_1v_5$, $e_3=v_2v_4$, $e_4=v_2v_5$, $e_5=v_3v_5$, $e_6=v_2v_3$. (2) Pseudograph: $e_1$ loop at $v_1$, $e_2,e_3$ both $v_1v_2$, $e_4=v_2v_3$, $e_5=v_3v_5$, $e_6=v_2v_5$, $e_7=v_2v_4$, $e_8$ loop at $v_4$. Write both incidence matrices.
---
1. Step 1: Rows $v_1$ to $v_5$ from top to bottom. Columns $e_1$ to $e_m$ from left to right.
2. Step 2: Go column by column. Put 1 in the rows of the two endpoints of that edge.
3. Step 3 (simple graph, $5\times6$): $\begin{bmatrix}1&1&0&0&0&0\\0&0&1&1&0&1\\0&0&0&0&1&1\\1&0&1&0&0&0\\0&1&0&1&1&0\end{bmatrix}$
4. Step 4 (pseudograph, $5\times8$): a loop has one endpoint, so its column has a **single 1**. Parallel edges $e_2,e_3$ give two equal columns. $\begin{bmatrix}1&1&1&0&0&0&0&0\\0&1&1&1&0&1&1&0\\0&0&0&1&1&0&0&0\\0&0&0&0&0&0&1&1\\0&0&0&0&1&1&0&0\end{bmatrix}$
5. Check: a row sum gives the degree, except that a loop adds only 1 in this matrix.
:::

::: rule Quick checks
- Undirected: the adjacency matrix is **symmetric**. Simple: its diagonal is 0.
- A loop is **1** on the diagonal.
- Directed: row = from, column = to. Row sum = out-degree, column sum = in-degree.
- Incidence matrix: every column has two 1s, or one 1 for a loop. **Label the edges on the drawing first.**
:::

## Isomorphism
Two graphs are **isomorphic** if you can rename the vertices of one to get exactly the other: a one-to-one, onto function $f$ where $a,b$ are adjacent exactly when $f(a),f(b)$ are.

::: rule Definition (slide 38)
Simple graphs $G_1=(V_1,E_1)$ and $G_2=(V_2,E_2)$ are **isomorphic** if there is a one-to-one and onto function $f:V_1\to V_2$ such that $a$ and $b$ are adjacent in $G_1$ **if and only if** $f(a)$ and $f(b)$ are adjacent in $G_2$, for all $a,b\in V_1$. $f$ is an **isomorphism**. Graphs that are not isomorphic are **nonisomorphic**.
Things that must match: the number of vertices and edges, the degrees of corresponding vertices, and the adjacency between vertices.
:::

::: rule How to answer the isomorphism question
1. Same number of vertices? 2. Same number of edges? 3. Same **degree sequence**? 4. Same number of triangles and short cycles? 5. Do the special vertices (odd one out in degree) have the same kind of neighbours?
Any "no": **not isomorphic**, and say which one. All "yes": write a mapping $f$ and **check every edge**.
:::
::: watch Same degrees is not enough
Matching degree sequences do not prove isomorphism. You need the mapping. See the Fall 2025 midterm on the past exams page, where this matters.
:::

!graph | u1 0 0; u2 1.5 0; u3 0 1.5; u4 1.5 1.5 | u1-u2; u1-u3; u2-u4; u3-u4 | Slide 39, graph G.

!graph | v1 0 0; v2 1.5 0; v3 0 1.5; v4 1.5 1.5 | v1-v3; v2-v4; v1-v4; v2-v3 | Slide 39, graph H.

::: ex Build the mapping {Lecture 4, slide 39}
$G$: a 4-cycle $u_1u_2u_4u_3$. $H$ is drawn with $v_1v_4,\ v_1v_3,\ v_2v_3,\ v_2v_4$. Show they are isomorphic.
---
1. Step 1: Both have 4 vertices, 4 edges, all degrees 2.
2. Step 2: $f(u_1)=v_1,\ f(u_2)=v_4,\ f(u_3)=v_3,\ f(u_4)=v_2$. This is one-to-one and onto.
3. Step 3: Edges: $u_1u_2\to v_1v_4$ ✓, $u_1u_3\to v_1v_3$ ✓, $u_2u_4\to v_4v_2$ ✓, $u_3u_4\to v_3v_2$ ✓. Every edge of $G$ goes to an edge of $H$, and both have 4 edges, so $f$ is an isomorphism.
:::
**Uses**: checking that a chip layout matches its schematic, comparing chemical molecules, spotting copied programs.

| Domain | The graph | Why check isomorphism |
|---|---|---|
| Computer vision | features and edges | recognise the same shape or pattern |
| Network engineering | routers and links | compare or verify identical topologies |
| Cybersecurity | IPs and connections | detect repeated attack structures |
| Databases | records and relations | merge or match identical structures |
| Compiler design | program flow | check code equivalence and optimize |
| Social networks | people and interactions | detect repeated community patterns |
| Chemistry | atoms and bonds | identify identical molecules |

**Electronic circuits** (slide 41): vertices are components, edges are connections. Isomorphism checks that a circuit layout matches the original schematic.

!graph | Y 0.75 0; X 2.25 0; Z 0 1.5; W 1.5 1.5; U 3 1.5 | Z-Y; Z-X; Y-W; Y-U; X-W; X-U | Slide 42, Figure 1, redrawn with the degree-3 vertices on top.

!graph | A 0.75 0; B 2.25 0; D 0 1.5; E 1.5 1.5; C 3 1.5 | D-A; D-B; A-E; A-C; E-B; B-C | Slide 42, Figure 2, redrawn the same way.

::: ex Practice: isomorphic? bipartite? {Lecture 4, slide 42}
Figure 1: edges $ZY, ZX, YW, YU, XW, XU$. Figure 2: edges $DA, DB, AE, AC, EB, BC$. Are they isomorphic? Are they bipartite? Justify.
---
1. Step 1: Count. Both have 5 vertices and 6 edges.
2. Step 2: Degrees. Figure 1: $\deg(Y)=\deg(X)=3$, $\deg(Z)=\deg(W)=\deg(U)=2$. Figure 2: $\deg(A)=\deg(B)=3$, $\deg(D)=\deg(E)=\deg(C)=2$. Same degree sequence $3,3,2,2,2$.
3. Step 3: Map degree to same degree: $f(Y)=A$, $f(X)=B$, $f(Z)=D$, $f(W)=E$, $f(U)=C$.
4. Step 4: Check every edge: $ZY\to DA$ ✓, $ZX\to DB$ ✓, $YW\to AE$ ✓, $YU\to AC$ ✓, $XW\to BE$ ✓, $XU\to BC$ ✓. All 6 edges map to edges, so the graphs **are isomorphic**.
5. Step 5: Bipartite. Figure 1: $V_1=\{Y,X\}$, $V_2=\{Z,W,U\}$. Every edge joins $V_1$ to $V_2$, so it is bipartite. In fact it is $K_{2,3}$. Figure 2: $V_1=\{A,B\}$, $V_2=\{D,E,C\}$, also $K_{2,3}$, so it is bipartite too.
:::

::: mcq
Q: Can a simple graph have 15 vertices, each of degree 5?
- yes
* no, $15\times5=75$ is odd
- only if it is connected
- only if it is bipartite
> The degree sum must be even.
Q: Which graph is bipartite?
- $K_5$
- $C_3$
* a path $P_n$
- $K_4$
> The other three contain a triangle.
Q: In a directed graph, a row of the adjacency matrix adds up to...
- the in-degree
* the out-degree
- twice the edges
- 0
> Row = from.
Q: How many edges does $K_6$ have?
- 6
- 12
* 15
- 30
> $6\cdot5/2$.
Q: What does each column of an incidence matrix stand for?
- a vertex
* an edge
- a path
- a degree
> Rows are vertices, columns are edges.
:::

=== lec5 | lectures | Lecture 5 | Paths, connectivity and trees | Lecture 5, 25 slides. Rosen 10.4 and 11.1
## Paths and circuits
- **Path**: a walk along edges. Its **length** is the number of **edges**.
- **Circuit**: a path that starts and ends at the same vertex, length > 0.
- **Simple**: no **edge** is used twice.

**Informal definition (slide 6)**: a path is a sequence of edges that starts at a vertex and travels from vertex to vertex along edges of the graph. On the way it visits the endpoints of those edges. Paths model questions like "can a message be sent between two computers?" and "how do we plan routes for mail delivery?".

!graph | a 0 0; b 1.6 0; c 3.2 0; d 0 1.3; e 1.6 1.3; f 3.2 1.3 | a-b; a-d; a-e; b-e; b-c; b-f; c-d; c-f; d-e; e-f | The lecture's graph.

::: ex Path, circuit or neither? {Lecture 5, slide 7}
In the simple graph above, classify: a, d, c, f, e; d, e, c, a; b, c, f, e, b; a, b, e, d, a, b.
---
1. Step 1: Check that each consecutive pair is joined by an edge. If one pair is not, the list is **not a path**.
2. Step 2: Count the edges. That is the **length** (number of vertices minus 1).
3. Step 3: Check whether an edge repeats (then **not simple**) and whether the list ends where it started (then a **circuit**).

| List | Verdict |
|---|---|
| a, d, c, f, e | simple path, length 4 |
| d, e, c, a | not a path: no edge e–c |
| b, c, f, e, b | circuit, length 4 |
| a, b, e, d, a, b | path of length 5, **not simple** (edge a–b twice) |
:::

## Connectedness
- **Undirected**: connected if there is a path between **every** pair.
- **Directed, strongly connected**: for every pair, a path **both ways**.
- **Directed, weakly connected**: connected once you ignore the arrows.
- Strong implies weak, not the other way.

::: rule Definitions (slides 8 and 9)
**Connected** (undirected): there is a path between every pair of vertices. Otherwise the graph is **disconnected**. To **disconnect** a graph is to remove vertices or edges (or both) so that what is left is disconnected.
**Strongly connected** (directed): for all vertices $a,b$ there is a path from $a$ to $b$ **and** a path from $b$ to $a$.
**Weakly connected** (directed): it is connected when you ignore the directions of all edges.
**Strongly connected implies weakly connected**: ignoring the arrows cannot break a path.
:::

!graph | a 0 0; b 1.5 0; c 0.75 0.9; f 0 1.8; d 1.5 1.8; g 0 2.8; e 1.5 2.8 | a-b; a-c; b-c; c-f; c-d; f-d; f-g; d-e | Slide 8, $G_1$.

!graph | a 0 0; b 1.2 0; c 0.6 1; d 2.4 0; e 3.6 0; f 3 1 | a-b; a-c; d-e; d-f; e-f | Slide 8, $G_2$: two pieces, $\{a,b,c\}$ and $\{d,e,f\}$.

::: ex Connected or not? {Lecture 5, slide 8}
$G_1$ has edges $ab, ac, bc, cf, cd, fd, fg, de$. $G_2$ has edges $ab, ac, de, df, ef$. Which is connected?
---
1. Step 1 ($G_1$): Start at $a$ and spread along edges: $a\to b, c$; $c\to f, d$; $f\to g$; $d\to e$. All 7 vertices are reached.
2. Step 2 ($G_1$): Every vertex is reachable from $a$, so there is a path between any pair (go through $a$). $G_1$ is **connected**.
3. Step 3 ($G_2$): From $a$ you reach only $b$ and $c$. No edge leaves $\{a,b,c\}$.
4. Step 4 ($G_2$): There is no path from $a$ to $f$ (for example). $G_2$ is **not connected**.
:::

!graph dir | a 0 0; b 2 0; c 3 1; e 0 2; d 2 2 | a-b; b-d; b-c; c-d; d-e; e-a | Slide 10, $G$.

!graph dir | a 0 0; b 2 0; c 3 1; e 0 2; d 2 2 | b-a; b-c; c-d; d-b; d-e; e-a | Slide 10, $H$.

::: ex Strongly or weakly connected? {Lecture 5, slide 10}
$G$: $a\to b$, $b\to d$, $b\to c$, $c\to d$, $d\to e$, $e\to a$. $H$: $b\to a$, $b\to c$, $c\to d$, $d\to b$, $d\to e$, $e\to a$. Is each strongly connected? Weakly connected?
---
1. Step 1 ($G$): Follow the arrows: $a\to b\to c\to d\to e\to a$. This closed directed path passes every vertex.
2. Step 2 ($G$): Any vertex reaches any other by going round that circuit. $G$ is **strongly connected**, so it is also weakly connected.
3. Step 3 ($H$): Vertex $a$ has no outgoing edge, so there is no directed path from $a$ to $d$. $H$ is **not strongly connected**.
4. Step 4 ($H$): Ignore the arrows: $a,b,c,d,e$ are all joined in one piece. $H$ is **weakly connected**.
:::

::: tip Fast test for "strongly connected"
Look for a vertex with in-degree 0 or out-degree 0. If there is one, the graph is **not** strongly connected. Otherwise try to find one closed walk through all vertices.
:::

## Counting paths with the matrix
::: rule Number of paths of length r
The number of paths of length $r$ from $v_i$ to $v_j$ is the $(i,j)$ entry of $A^r$.
This holds for directed or undirected graphs, with multiple edges and loops allowed, for any positive integer $r$. $A$ is the adjacency matrix for the order $v_1,\dots,v_n$. (The proof by induction is for reading only.)
:::

!graph | a 0 0; b 2 0; d 0 1.5; c 2 1.5 | a-b; d-c; a-c; b-d | Slide 12, graph $G$.

::: ex Paths of length 2 {Lecture 5, slide 12}
$G$ has edges ab, ac, bd, cd. How many paths of length 2 from $a$ to $d$?
---
1. Step 1: Write $A$ with the order $a,b,c,d$: $A=\begin{bmatrix}0&1&1&0\\1&0&0&1\\1&0&0&1\\0&1&1&0\end{bmatrix}$
2. Step 2: The length is 2, so compute $A^2=A\cdot A$: $A^2=\begin{bmatrix}2&0&0&2\\0&2&2&0\\0&2&2&0\\2&0&0&2\end{bmatrix}$
3. Step 3: $a$ is row 1 and $d$ is column 4. Entry (1, 4) is **2**: the paths a, b, d and a, c, d.
:::

## Trees
A **tree** is a **connected** undirected graph with **no simple circuits**. Equivalent: there is exactly one simple path between any two vertices.

::: rule Tree test (slide 14)
Tree = **connected** + **no simple circuit**.
**Theorem**: an undirected graph is a tree **if and only if** there is a **unique** simple path between any two of its vertices.
:::

!graph | a 0 0; b 2 0; c 1 1; d 0 2; f 2 2; e 3 2 | a-c; b-c; c-d; c-f; e-f | Slide 14, $G_1$.

!graph | a 0 0; b 3 0; c 0 1; e 3 1; d 1 2; f 2 2 | a-c; a-f; b-e; d-f; e-f | Slide 14, $G_2$.

!graph | a 0.75 0; b 0 1; c 1.5 1; d 0.75 1; e 0 2; f 1.5 2 | a-b; a-c; a-d; b-e; c-f; d-e | Slide 14, $G_3$.

!graph | a 0 0; f 0 1.5; b 1.5 0; e 1.5 1.5; d 2.5 0; c 2.5 1.5 | a-f; b-e; b-d; c-e | Slide 14, $G_4$.

::: ex Which graphs are trees? {Lecture 5, slide 14}
On vertices $a,\dots,f$: $G_1$: $ac, bc, cd, cf, ef$. $G_2$: $ac, af, be, df, ef$. $G_3$: $ab, ac, ad, be, cf, de$. $G_4$: $af, be, bd, ce$.
---
1. Step 1: Check **connected**. $G_1$, $G_2$, $G_3$ are connected. $G_4$ splits into $\{a,f\}$ and $\{b,c,d,e\}$, so $G_4$ is **not a tree**.
2. Step 2: Check **no simple circuit**. $G_3$ has the simple circuit $e,b,a,d,e$, so $G_3$ is **not a tree**.
3. Step 3: $G_1$ and $G_2$ are connected with no simple circuit, so they **are trees**.
4. Check: a tree on 6 vertices has $6-1=5$ edges. $G_1$ and $G_2$ have 5. $G_3$ has 6 (one too many, so a circuit). $G_4$ has 4 (too few, so not connected).
:::

**Trees as models (slide 15)**: Cayley introduced trees in 1857 to count the isomers of saturated hydrocarbons (butane and isobutane are the two isomers of $C_4H_{10}$). A computer file system is a tree: the root is the root directory /, internal vertices are directories, leaves are files. An organization chart (President, then vice presidents, then directors) is a tree too. Trees are also used in computer science, chemistry, geology, botany and psychology.

**Rooted tree**: pick one vertex as the **root** and direct every edge away from it. A different root gives a different rooted tree.

!graph tree | a 1.5 0; b 0.5 1; c 1.5 1; d 2.5 1; f 0 2; g 1 2; e 1.5 2 | a-b; a-c; a-d; b-f; b-g; c-e | Slide 16, the tree $T$ drawn with root $a$.

!graph tree | c 1.5 0; a 0.8 1; e 2.2 1; b 0.3 2; d 1.3 2; f 0 3; g 0.8 3 | c-a; c-e; a-b; a-d; b-f; b-g | Slide 16, the same tree with root $c$.

::: ex Same tree, two roots {Lecture 5, slide 16}
The unrooted tree $T$ has edges $ad, ab, ac, bf, bg, ce$. Draw it as a rooted tree with root $a$, then with root $c$.
---
1. Step 1: Put the root at the top. Its neighbours are its children (level 1).
2. Step 2: The other neighbours of each child become its children, one level lower. Every edge now points away from the root.
3. Step 3 (root $a$): $a$ has children $b, c, d$. $b$ has children $f, g$. $c$ has child $e$.
4. Step 4 (root $c$): $c$ has children $a, e$. $a$ has children $b, d$. $b$ has children $f, g$.
:::

!graph tree | a 3 0; b 1.2 1; j 3 1; k 4.6 1; c 0.4 2; e 1.2 2; f 2 2; l 4.6 2; d 0.4 3; g 1.6 3; i 2.5 3; m 4.1 3; n 5.1 3; h 1.6 4 | a-b; a-j; a-k; b-c; b-e; b-f; k-l; c-d; f-g; f-i; l-m; l-n; g-h | Levels 0 to 4. The height is 4.
| Word | Meaning (tree above) |
|---|---|
| Parent / child | $b$ is the parent of $c$, $c$ is a child of $b$ |
| Siblings | same parent: $c,e,f$ |
| Ancestors | everything on the way up to the root: of $h$: $g,f,b,a$ |
| Descendants | everything below: of $f$: $g,i,h$ |
| **Internal** vertex | has at least one child |
| **Leaf** | has no children |
| **Level** | distance from the root (root = 0) |
| **Height** | the largest level |
| Subtree at $v$ | $v$ and all its descendants |

!graph tree | a 2 0; b 0.5 1; f 1.5 1; g 3.2 1; c 0.5 2; h 2.4 2; i 3.2 2; j 4 2; d 0 3; e 1 3; k 2.4 3; l 3.6 3; m 4.4 3 | a-b; a-f; a-g; b-c; c-d; c-e; g-h; g-i; g-j; h-k; j-l; j-m | Slide 17, rooted tree $T$ with root $a$.

::: ex Rooted tree words {Lecture 5, slide 17}
In $T$: $a$ has children $b,f,g$; $b$ has child $c$; $c$ has children $d,e$; $g$ has children $h,i,j$; $h$ has child $k$; $j$ has children $l,m$. (i) Find the parent of $c$, the children of $g$, the siblings of $h$, the ancestors of $e$ and the descendants of $b$. (ii) Find all internal vertices and all leaves. (iii) What is the subtree rooted at $g$?
---
1. Step 1 (parent, children): The parent of $c$ is the vertex just above it: $b$. The children of $g$ are the vertices just below it: $h, i, j$.
2. Step 2 (siblings): Vertices with the same parent as $h$ (which is $g$): $i$ and $j$.
3. Step 3 (ancestors): Walk up from $e$ to the root: $c, b, a$.
4. Step 4 (descendants): Everything below $b$: $c, d, e$.
5. Step 5 (ii): Internal vertices have children: $a, b, c, g, h, j$. Leaves have none: $d, e, f, i, k, l, m$.
6. Step 6 (iii): The subtree at $g$ is $g$ with all its descendants: $g$ has children $h,i,j$; $h$ has child $k$; $j$ has children $l,m$.
7. Check: $6$ internal $+\ 7$ leaves $=13$ vertices.
:::

- **$m$-ary tree**: every internal vertex has **at most** $m$ children. **Full**: **exactly** $m$. Binary: $m=2$, with a left child and a right child.
- **Ordered** tree: the children have an order, left to right.
- **Balanced** tree of height $h$: all leaves are at level $h$ or $h-1$.

::: ex Full m-ary or not? {Lecture 5, slide 18}
Four rooted trees: in $T_1$ every internal vertex has 2 children, in $T_2$ every internal vertex has 3, in $T_3$ every internal vertex has 5, and in $T_4$ some internal vertices have 2 children and others have 3. Which are full $m$-ary trees?
---
1. Step 1: Look only at **internal** vertices (leaves have 0 children and do not count).
2. Step 2: If all of them have the **same** number $m$ of children, the tree is a full $m$-ary tree.
3. Step 3: $T_1$ is a full binary tree. $T_2$ is a full 3-ary tree. $T_3$ is a full 5-ary tree.
4. Step 4: $T_4$ is **not** a full $m$-ary tree for any $m$, because some internal vertices have 2 children and others 3.
:::

::: rule Ordered rooted trees and binary trees (slide 19)
**Ordered rooted tree**: the children of each internal vertex are ordered. They are drawn from left to right.
**Binary tree**: an ordered rooted tree where each internal vertex has at most two children. With two children, the first is the **left child** and the second the **right child**. The tree rooted at the left child is the **left subtree** of the vertex, and the tree rooted at the right child is its **right subtree**.
:::

!graph tree | a 2.5 0; b 1 1; c 4 1; d 0.5 2; e 1.5 2; h 3.3 2; i 4.7 2; f 0 3; g 1 3; j 3.3 3; k 4.2 3; l 5.2 3; m 5.2 4 | a-b; a-c; b-d; b-e; c-h; c-i; d-f; d-g; h-j; i-k; i-l; l-m | Slide 20, binary tree $T$.

::: ex Left and right {Lecture 5, slide 20}
Binary tree $T$: root $a$ with left child $b$ and right child $c$; $b$ has $d$ (left) and $e$ (right); $c$ has $h$ (left) and $i$ (right); $d$ has $f$ (left) and $g$ (right); $h$ has child $j$; $i$ has $k$ (left) and $l$ (right); $l$ has child $m$. (i) Left and right children of $d$? (ii) Left and right subtrees of $c$?
---
1. Step 1 (i): Read the two children of $d$ in order. The left child of $d$ is $f$ and the right child is $g$.
2. Step 2 (ii): The left subtree of $c$ is the tree rooted at its left child $h$: $h$ with its child $j$.
3. Step 3 (ii): The right subtree of $c$ is the tree rooted at its right child $i$: $i$ with left child $k$ and right child $l$, and $l$ has child $m$.
:::

::: rule Tree formulas
A tree with $n$ vertices has $n-1$ edges.
Full $m$-ary tree with $n$ vertices, $i$ internal, $l$ leaves:
$$n=mi+1\qquad l=(m-1)i+1\qquad n=i+l$$
$$i=\frac{n-1}m=\frac{l-1}{m-1}\qquad l=\frac{(m-1)n+1}m\qquad n=\frac{ml-1}{m-1}$$
:::

::: rule The theorems as the slide numbers them (slide 21)
**Theorem 2**: a tree with $n$ vertices has $n-1$ edges.
**Theorem 3**: a full $m$-ary tree with $i$ internal vertices has $n=mi+1$ vertices.
**Theorem 4**: a full $m$-ary tree with
(i) $n$ vertices has $i=\dfrac{n-1}{m}$ internal vertices and $l=\dfrac{(m-1)n+1}{m}$ leaves,
(ii) $i$ internal vertices has $n=mi+1$ vertices and $l=(m-1)i+1$ leaves,
(iii) $l$ leaves has $n=\dfrac{ml-1}{m-1}$ vertices and $i=\dfrac{l-1}{m-1}$ internal vertices.
:::
::: tip You only need two
Remember $n=mi+1$ and $n=i+l$. Everything else follows.
:::
::: ex Use the formulas
(a) A full 3-ary tree has 100 vertices. How many internal vertices and leaves? (b) A full binary tree has 32 leaves. How many vertices?
---
1. (a) $i=\frac{100-1}3=33$, $l=100-33=67$
2. (b) $i=\frac{32-1}{1}=31$, $n=31+32=63$
:::

::: rule Level and height (slide 22)
**Level** of a vertex $v$: the length of the unique path from the root to $v$. The root is at level 0.
**Height** of a rooted tree: the largest level of any vertex.
We want trees whose subtrees have paths of about the same length. Level and height make this precise.
:::

::: ex Levels and height {Lecture 5, slide 23}
In the tree drawn above with levels 0 to 4 (root $a$; $a$ has children $b,j,k$; $b$ has children $c,e,f$; $c$ has $d$; $f$ has $g$ and $i$; $g$ has $h$; $k$ has $l$; $l$ has $m,n$): (i) find the level of each vertex, (ii) find the height.
---
1. Step 1: The root $a$ is at level 0.
2. Step 2: Each child is one level below its parent. Level 1: $b, j, k$. Level 2: $c, e, f, l$. Level 3: $d, g, i, m, n$. Level 4: $h$.
3. Step 3: The height is the largest level: **4**.
:::

::: watch Where vertex i hangs
The slide picture is small, so it is hard to see whether $i$ hangs under $f$ or under $l$. This page draws it under $f$. Its level is 3 either way, so the answers (levels and height) do not change.
:::

::: ex Balanced trees {Lecture 5, slide 24}
A rooted $m$-ary tree of height $h$ is **balanced** if all its leaves are at level $h$ or $h-1$. Which of the slide's trees $T_1$, $T_2$, $T_3$ are balanced?
---
1. Step 1: Find the height $h$ of each tree (its deepest leaf).
2. Step 2: List the levels of all the leaves. Balanced means only the values $h$ and $h-1$ appear.
3. Step 3: $T_1$ and $T_3$ are balanced. $T_2$ is **not**, because it has leaves at levels 2, 3 and 4 (three different levels).
:::

::: mcq
Q: Which list describes a tree with 8 vertices?
- connected, 8 edges
* connected, 7 edges
- 7 edges, not connected
- 9 edges, no circuits
> $n-1$ edges and connected.
Q: The height of a rooted tree is...
- the number of vertices
- the number of leaves
* the largest level of any vertex
- the number of children of the root
> The root is at level 0.
Q: A digraph has a vertex with no outgoing edges (and more than one vertex). It is...
- strongly connected
* not strongly connected
- a tree
- a simple graph
> You can never leave that vertex.
Q: A full binary tree has 15 internal vertices. How many leaves?
- 14
- 15
* 16
- 30
> $l=(m-1)i+1=16$.
Q: The (2,3) entry of $A^4$ counts...
- paths of length 2 from $v_4$ to $v_3$
* paths of length 4 from $v_2$ to $v_3$
- edges between $v_2$ and $v_3$
- circuits of length 4
> Power = length, row = start, column = end.
:::

=== lec6 | lectures | Lecture 6 | Spanning trees and shortest paths | Lecture 6, 31 slides
## Spanning trees
This lecture follows Section 10.6 of Epp's book (exercises 10.6.1 to 10.6.20). You can watch every algorithm run on visualgo.net.

A **spanning tree** of a connected graph $G$ is a subgraph that is a **tree** and contains **every vertex** of $G$. It has exactly $n-1$ edges.

::: rule Definition and theorem (slide 3)
A spanning tree of a connected graph $G$ is a tree that:
1. contains **all vertices** of $G$,
2. is a **subgraph** of $G$ (it only uses edges of $G$),
3. has exactly **$n-1$ edges**, where $n$ is the number of vertices.

**Theorem**: a simple graph is **connected if and only if it has a spanning tree**.
:::
!graph | A 0 0; B 2 0; C 0 1.5; D 2 1.5 | A-B; A-C; B-D | Slide 3: the 4-cycle A-B-D-C with edge C-D removed gives the spanning tree A-B, A-C, B-D.

- A graph is connected if and only if it has a spanning tree.
- Add any edge to it: exactly one cycle appears. Remove any edge: it falls apart.
- To find one: keep deleting an edge of a cycle until no cycle is left.
- $K_n$ with labelled vertices has $n^{n-2}$ spanning trees (Cayley).

::: rule Properties of spanning trees (slide 5)
1. Every connected graph has **at least one** spanning tree.
2. A spanning tree has **no cycles**.
3. Add **any** edge to a spanning tree: **exactly one** cycle is created.
4. Remove **any** edge from a spanning tree: the graph becomes **disconnected**.
5. **Cayley's formula**: the complete graph $K_n$ with $n$ labelled vertices has $n^{n-2}$ different spanning trees. Example: $K_4$ has $4^{2}=16$.
:::

!graph | a 0 0; b 1 0; c 2 0; d 3 0; e 0 1.4; f 1 0.9; g 2 1.4 | a-b; a-e; b-f; c-d; c-f; c-g; e-f; f-g; e-g | Slide 4: 7 vertices, 9 edges. The edge e-g passes under f.
::: ex Find a spanning tree by removing edges {Lecture 6, slide 4}
Edges: a-b, a-e, b-f, c-d, c-f, c-g, e-f, f-g, e-g. Find a spanning tree of this simple graph.
---
1. **Check**: the graph is connected, but it is **not a tree**, because it has simple circuits. It has 7 vertices, so the tree needs $7-1=6$ edges. We have 9, so we must remove 3.
2. **Remove {a, e}** (it is on the circuit a-b-f-e-a). One circuit is gone, but the rest still has a circuit.
3. **Remove {e, f}** (it is on the circuit e-f-g-e).
4. **Remove {c, g}** (it is on the circuit c-f-g-c). Now there are no simple circuits.
5. **Answer**: the spanning tree has the edges a-b, b-f, c-d, c-f, f-g, e-g. That is 6 edges, it has every vertex and no circuit, so it is a spanning tree.

Other choices of removed edges give other correct spanning trees. Always end with $n-1$ edges and no cycle.
:::

## Minimum spanning trees
A **minimum spanning tree (MST)** of a weighted graph is the spanning tree with the **smallest possible total edge weight**. The output is **one connected tree with no cycles** that spans all vertices.

**Applications** (slide 6): network design, approximation algorithms, cluster analysis.

!graph w | A 2 0; B 1.4 1.2; C 2.2 2; D 3.6 2.2; E 1.8 3.4 | A-B 4; A-D 3; A-E 6 l; B-C 5; B-D 2; B-E 4; C-D 1; C-E 8; D-E 7 | The lecture's example.

## Kruskal: cheapest edge anywhere
::: rule Kruskal (slide 7)
A **greedy** algorithm. It builds the MST by adding the next lowest-weight edge that does not create a cycle.
1. **Sort** all edges in non-decreasing order of weight (smallest first).
2. **Pick** the smallest edge that does **not form a cycle**. Skip it if it does.
3. **Repeat** until **$n-1$ edges** are selected ($n$ = number of vertices).
:::
::: watch Slide 8 forgets one edge
The edge list printed on slide 8 leaves out **(B, E, 4)**, but the figure on the same slide draws it, and slides 9 and 10 use it. The full graph has **9 edges**: (A,B,4), (A,D,3), (A,E,6), (B,C,5), (B,D,2), (B,E,4), (C,D,1), (C,E,8), (D,E,7). Without B-E the MST would need A-E 6 and weigh 12, so always use the figure.
:::
::: ex Kruskal on the lecture graph {Lecture 6, slides 8 to 10}
Edges: AB 4, AD 3, AE 6, BC 5, BD 2, BE 4, CD 1, CE 8, DE 7. Find the MST using Kruskal's algorithm.
---
1. **Sort** the edges: (C,D,1), (B,D,2), (A,D,3), (A,B,4), (B,E,4), (B,C,5), (A,E,6), (D,E,7), (C,E,8).
2. **Go down the list**. Take an edge if its two ends are not already connected. Otherwise skip it (cycle).
3. **Stop** after $5-1=4$ edges.

| Sorting | Selected edge | Reason | Weight |
|---|---|---|---|
| (C,D,1) | YES | no cycle | 1 |
| (B,D,2) | YES | no cycle | 2 |
| (A,D,3) | YES | no cycle | 3 |
| (A,B,4) | NO | skipped, cycle (A-D-B already connected) | - |
| (B,E,4) | YES | no cycle | 4 |
| (B,C,5) | NO | skipped, cycle | - |
| (A,E,6) | NO | skipped, cycle | - |
| (D,E,7) | NO | skipped, cycle | - |
| (C,E,8) | NO | skipped, cycle | tree completed: 4 edges |

MST = {CD, BD, AD, BE}, total $1+2+3+4=\mathbf{10}$
:::
::: watch Ties in Kruskal
(A,B,4) and (B,E,4) have the same weight. You may test them in either order. Here A-B is skipped either way, because A and B are already joined through D. Write the reason "cycle" for every skipped edge, as the slide does.
:::

## Prim: grow one tree
::: rule Prim (slide 11)
Builds the MST by growing **a single tree** from a starting vertex.
1. Start with any vertex (the exam names it).
2. List all edges from the **tree** to a vertex **outside**. Add the **minimum-weight** one.
3. Repeat until all vertices are included.
:::
::: ex Prim from A on the same graph {Lecture 6, slides 12 to 14}
Same graph as Kruskal. Start from vertex A and fill the table.
---
1. **Visited {A}**. Candidates from A: (A,B,4), (A,D,3), (A,E,6). The smallest is **(A,D,3)**. Add it.
2. **Visited {A, D}**. Candidates: (A,B,4), (A,E,6), (B,D,2) to unvisited B, (C,D,1) to unvisited C, (D,E,7). The smallest is **(C,D,1)**. Add it.
3. **Visited {A, D, C}**. Candidates: (A,B,4), (A,E,6), (B,D,2), (B,C,5), (C,E,8), (D,E,7). The smallest is **(B,D,2)**, it reaches unvisited B. Add it.
4. **Visited {A, D, C, B}**. Candidates: (A,E,6), (B,E,4), (C,E,8), (D,E,7). The smallest is **(B,E,4)**, it reaches unvisited E. Add it.
5. All 5 vertices are in, 4 edges added. Stop.

| Iteration | Tree vertices | Candidate edges | Picked |
|---|---|---|---|
| 0 | {A} | AD 3, AB 4, AE 6 | **AD 3** |
| 1 | {A, D} | AB 4, AE 6, DE 7, **DC 1**, BD 2 | **DC 1** |
| 2 | {A, D, C} | AB 4, AE 6, BD 2, BC 5, CE 8, DE 7 | **BD 2** |
| 3 | {A, D, C, B} | AE 6, BE 4, CE 8, DE 7 | **BE 4** |
| 4 | {A, D, C, B, E} | done, 4 edges | total **10** |

MST edges: A-D 3, D-C 1, B-D 2, B-E 4. Total weight **10**, the same as Kruskal.
:::
| | Kruskal | Prim |
|---|---|---|
| Thinks about | edges: "cheapest edge anywhere without a cycle" | vertices: "cheapest way to grow my tree" |
| Better for | **sparse** graphs | **dense** graphs |
| In between steps | may be several pieces | always one tree |

Both are **greedy** and both reach the same minimum weight.

::: rule Kruskal or Prim? (slide 15)
- **Kruskal** is better for **sparse** graphs (few edges compared to the number of vertices). It focuses on **edges**: "Give me the cheapest edge anywhere that doesn't form a cycle!"
- **Prim** is better for **dense** graphs (almost every vertex connects to every other). It focuses on **vertices**: "From what I already know, what's the cheapest way to expand the tree?" Finding the next edge to add is easier: $O(\log V)$.
:::

## Shortest paths
Find the path with the smallest **sum of weights**. Types: single-source (from A to everyone), single-destination, all-pairs.

::: rule The shortest path problem (slide 16)
- **Definition**: find the path between two vertices whose **sum of edge weights is minimum**.
- **Goal**: the shortest path from a source vertex to a target vertex (or to all others), by distance or cost.
- **Output**: a path (or several paths) with minimum cost from the source to each destination.
- **Types**:
  1. **Single-source shortest path (SSSP)**: "If I start at node A, what's the cheapest path to every other node?"
  2. **Single-destination shortest path**: "What's the shortest route from A to E?"
  3. **All-pairs shortest path (APSP)**: "What is the cheapest way to get from any node to any other node?"
:::

::: watch MST is not shortest paths
An MST minimises the **total** of the tree. Dijkstra minimises each path **from the source**. The two trees can be different.
:::

## Dijkstra
**Purpose** (slide 17): the shortest path from a source vertex to **all** other vertices.
- **Limitations**: works only with **non-negative** edge weights. It is not suitable for graphs with **negative cycles** (a loop whose total weight is less than zero).
- **Time**: $O(V^2)$ without a priority queue, $O(E\log V)$ with a binary heap (a complete binary tree).

::: rule Dijkstra
1. Distance 0 for the source, ∞ for the rest. All unvisited.
2. From the current vertex, for each **unvisited** neighbour: new = current + edge. Keep it **if smaller**.
3. Mark the current vertex **visited** (final).
4. Go to the unvisited vertex with the **smallest** distance. Repeat.

Works only with **non-negative** weights. Cost $O(V^2)$, or $O(E\log V)$ with a heap.
:::
::: rule Dijkstra, the lecturer's 8 steps (slide 18)
1. Initialize distances: **0 for the source**, **infinity** for the others.
2. Mark all vertices as **unvisited**.
3. For the current vertex, consider all its **unvisited neighbours**.
4. Calculate the distance through the current vertex: $d(\text{current})+w$.
5. **Update** the neighbour's distance if this is **smaller**.
6. Mark the current vertex as **visited**.
7. Select the unvisited vertex with the **minimum distance** as the new current vertex.
8. Repeat steps 3 to 7 until all vertices are visited.
:::
!graph w | A 2 0; B 1 1.1; C 3 1.6; D 1 2.7; E 2.4 3.6 | A-B 4; A-C 2; B-C 1; B-D 5; C-D 3; C-E 2; D-E 2 | Dijkstra's example from the lecture.
::: ex Dijkstra from A {Lecture 6, slides 19 to 21}
Edges: AB 4, AC 2, BC 1, BD 5, CD 3, CE 2, DE 2. Find the shortest path from A to all other vertices. Show all steps.
---
1. **Start**: A = 0, B = C = D = E = ∞. Current vertex A.
2. **Visit A (0)**: B = 0 + 4 = 4, C = 0 + 2 = 2. Mark A visited. Smallest unvisited: **C = 2**.
3. **Visit C (2)**: B = min(4, 2 + 1) = **3**, D = 2 + 3 = 5, E = 2 + 2 = 4. Mark C visited. Smallest unvisited: **B = 3**.
4. **Visit B (3)**: D = min(5, 3 + 5) = 5, no change. Mark B visited. Smallest unvisited: **E = 4**.
5. **Visit E (4)**: D = min(5, 4 + 2) = 5, no change. Mark E visited. Next: **D = 5**.
6. **Visit D (5)**: no unvisited neighbours. All visited, stop.

| Vertex | Start | after A | after C | after B | after E |
|---|---|---|---|---|---|
| A | **0 ✓** | 0 | 0 | 0 | 0 |
| B | ∞ | 4 | **3 ✓** | 3 | 3 |
| C | ∞ | **2 ✓** | 2 | 2 | 2 |
| D | ∞ | ∞ | 5 | 5 | **5 ✓** |
| E | ∞ | ∞ | 4 | **4 ✓** | 4 |

The ✓ in a column marks the vertex chosen next, as on slide 21.

Paths: B: A→C→B = 3. C: A→C = 2. D: A→C→D = 5. E: A→C→E = 4. Visiting order: A, C, B, E, D.

The shortest-path tree uses the edges A-C 2, C-B 1, C-D 3, C-E 2.
:::
::: tip Get the paths, not only the numbers
Each time a distance improves, write next to it **where it came from** (B came from C, D came from C). At the end, walk these back to A to write the path.
:::

## Bellman-Ford
Handles **negative** weights and **detects negative cycles**. Cost $O(VE)$.

::: rule Bellman-Ford (slides 22 and 23)
1. Initialize distances: **0 for the source**, **infinity** for the others.
2. **Relax all edges $V-1$ times**: for each edge $(u,v)$ with weight $w$, if $d[u]+w<d[v]$ then update $d[v]=d[u]+w$.
3. **Check for negative cycles**: go over the edges once more. If any distance can still be reduced, a **negative cycle** exists.

**Advantage over Dijkstra**: it works with negative edge weights and can detect negative cycles. **Time**: $O(VE)$.
:::
::: ex Bellman-Ford on Dijkstra's graph {Lecture 6, slide 24}
Same graph: AB 4, AC 2, BC 1, BD 5, CD 3, CE 2, DE 2, source A. The slide gives only the results. Here is the full trace. The graph is undirected, so each edge is relaxed in **both** directions. Order used: AB, AC, BC, BD, CD, CE, DE.
---
1. **Start**: A = 0, the rest ∞. $V=5$, so at most $V-1=4$ passes.
2. **Pass 1**, edge by edge:
   - A→B: 0 + 4 = 4 < ∞, so B = 4.
   - A→C: 0 + 2 = 2 < ∞, so C = 2.
   - B→C: 4 + 1 = 5, not < 2. C→B: 2 + 1 = 3 < 4, so B = 3.
   - B→D: 3 + 5 = 8 < ∞, so D = 8.
   - C→D: 2 + 3 = 5 < 8, so D = 5.
   - C→E: 2 + 2 = 4 < ∞, so E = 4.
   - D→E: 5 + 2 = 7, not < 4. E→D: 4 + 2 = 6, not < 5.
3. **Pass 2**: no distance changes. Passes 3 and 4 also change nothing, so you may stop early.
4. **Negative-cycle check**: one more pass changes nothing, so there is **no negative cycle**.

| Vertex | Start | Pass 1 | Pass 2 | Pass 3 | Pass 4 |
|---|---|---|---|---|---|
| A | 0 | 0 | 0 | 0 | 0 |
| B | ∞ | 3 | 3 | 3 | 3 |
| C | ∞ | 2 | 2 | 2 | 2 |
| D | ∞ | 5 | 5 | 5 | 5 |
| E | ∞ | 4 | 4 | 4 | 4 |

Results (same as Dijkstra): A→B = 3 (A→C→B), A→C = 2 (A→C), A→D = 5 (A→C→D), A→E = 4 (A→C→E).
:::
::: watch Edge order
With another edge order, Bellman-Ford may need more passes to settle, but the **final distances are always the same**. Do all $V-1$ passes unless a whole pass changes nothing.
:::

## Uses and the challenge
**Uses**: GPS (Dijkstra, and A* which adds a heuristic), routers (OSPF uses Dijkstra).

- **GPS navigation** (slide 25): Dijkstra finds the fastest route without traffic. **A*** is an extension of Dijkstra that uses **heuristics** to be faster. **Time-dependent** algorithms account for traffic patterns and real-time data.
- **Network routing** (slide 26): routers use shortest path algorithms to choose the best way to forward packets. **OSPF** (Open Shortest Path First) uses Dijkstra's algorithm.

**Greedy against learning** (the lecture's challenge topic, slide 27: Greedy, RL, Q-learning, Deep Q-learning, done as group research and presentations): a greedy algorithm takes the best step **now** and never looks back. Reinforcement learning learns from rewards which step is best **in the long run** (Q-learning keeps a table of values, deep Q-learning uses a neural network for it).

## End-of-lecture practice
::: ex Practice graph 1 {Lecture 6, slide 29}
Graph 1: AB 4, AC 2, BC 1, CD 5, CE 3, DE 2. Find the MST with Kruskal and with Prim, and the shortest distances from A with Dijkstra.
---
1. **Kruskal**. Sorted: BC 1, AC 2, DE 2, CE 3, AB 4, CD 5. Need $5-1=4$ edges.

| Sorting | Selected | Reason | Weight |
|---|---|---|---|
| (B,C,1) | YES | no cycle | 1 |
| (A,C,2) | YES | no cycle | 2 |
| (D,E,2) | YES | no cycle | 2 |
| (C,E,3) | YES | no cycle | 3 |
| (A,B,4) | NO | cycle (tree complete) | - |
| (C,D,5) | NO | cycle (tree complete) | - |

MST = {BC, AC, DE, CE}, weight **8**.

2. **Prim from A**.

| Iteration | Tree vertices | Candidate edges | Picked |
|---|---|---|---|
| 0 | {A} | AB 4, AC 2 | **AC 2** |
| 1 | {A, C} | AB 4, CB 1, CD 5, CE 3 | **CB 1** |
| 2 | {A, C, B} | CD 5, CE 3 | **CE 3** |
| 3 | {A, C, B, E} | CD 5, ED 2 | **ED 2** |
| 4 | {A, C, B, E, D} | done | total **8** |

3. **Dijkstra from A**.

| Vertex | Start | after A | after C | after B | after E |
|---|---|---|---|---|---|
| A | **0 ✓** | 0 | 0 | 0 | 0 |
| B | ∞ | 4 | **3 ✓** | 3 | 3 |
| C | ∞ | **2 ✓** | 2 | 2 | 2 |
| D | ∞ | ∞ | 7 | 7 | **7 ✓** |
| E | ∞ | ∞ | 5 | **5 ✓** | 5 |

Distances: C 2, B 3 (via C), E 5 (via C), D 7 (A→C→D or A→C→E→D, both 7).
:::
!graph w | A 1 0; B 0 1; C 1 1; D 1 2 | A-B 3; A-C 6; A-D 2 r; B-D 7; C-D 5 | Slides 30 and 31: practice graph 2.
::: ex Practice graph 2 {Lecture 6, slides 30 and 31}
Graph 2: AB 3, AC 6, AD 2, BD 7, CD 5. Find the MST with Kruskal and with Prim, and the shortest paths from A with Dijkstra. Show all steps.
---
1. **Kruskal**. Sorted: AD 2, AB 3, CD 5, AC 6, BD 7. Need $4-1=3$ edges.

| Sorting | Selected | Reason | Weight |
|---|---|---|---|
| (A,D,2) | YES | no cycle | 2 |
| (A,B,3) | YES | no cycle | 3 |
| (C,D,5) | YES | no cycle | 5 |
| (A,C,6) | NO | cycle | - |
| (B,D,7) | NO | cycle | - |

MST = {AD, AB, CD}, weight **10**.

2. **Prim from A**.

| Iteration | Tree vertices | Candidate edges | Picked |
|---|---|---|---|
| 0 | {A} | AB 3, AC 6, AD 2 | **AD 2** |
| 1 | {A, D} | AB 3, AC 6, DB 7, DC 5 | **AB 3** |
| 2 | {A, D, B} | AC 6, DC 5 | **DC 5** |
| 3 | {A, D, B, C} | done | total **10** |

3. **Dijkstra from A**. Visit A: B 3, C 6, D 2. Visit D (2): B = min(3, 9) = 3, C = min(6, 2 + 5) = 6. Visit B (3): nothing new. Visit C (6). Order: A, D, B, C.

| Vertex | Start | after A | after D | after B |
|---|---|---|---|---|
| A | **0 ✓** | 0 | 0 | 0 |
| B | ∞ | 3 | **3 ✓** | 3 |
| C | ∞ | 6 | 6 | **6 ✓** |
| D | ∞ | **2 ✓** | 2 | 2 |

Distances: D 2, B 3, C **6** (direct, because via D it is 7).

4. Look: C joins the MST through D, but its shortest path is the direct edge.
:::

::: mcq
Q: Kruskal stops when...
- all edges are used
* $n-1$ edges are chosen
- a cycle appears
- it returns to the start
> A tree on $n$ vertices has $n-1$ edges.
Q: Dijkstra can fail when the graph has...
- cycles
* negative edge weights
- more than 10 vertices
- undirected edges
> Use Bellman-Ford then.
Q: Which algorithm always keeps **one connected** tree while it runs?
- Kruskal
* Prim
- both
- neither
> Kruskal may hold several separate pieces.
Q: You add one edge to a spanning tree. What appears?
- two cycles
* exactly one cycle
- a new vertex
- nothing
> And removing any edge disconnects it.
Q: Bellman-Ford repeats its relaxation...
- $E$ times
* $V-1$ times
- $V^2$ times
- once
> A shortest path has at most $V-1$ edges.
:::

=== lec7 | lectures | Lecture 7 | Finite-state machines and Turing machines | Lecture 7, 40 slides. Rosen 13.2 and 13.5
Slide 2 repeats the last practice of [Lecture 6](#lec6) (graph AB 3, AC 6, AD 2, BD 7, CD 5). Its full solution is there.

## Formal languages
A **formal language** is a set of strings over an alphabet: all valid C++ programs, all valid e-mail addresses, all strings with equal numbers of a's and b's. Used in compilers, input validation, search and spell checking.
- **Syntax**: the rules of structure. `if x > 5) return` breaks syntax.
- **Semantics**: the meaning. $x=4\div0$ has good syntax and no meaning.

::: rule Formal language (slides 4 and 5)
A **formal language** is simply a **set of strings** made from the symbols of an **alphabet**.
- Examples: the set of all valid C++ programs, the set of all valid email addresses, the set of all strings with equal numbers of a's and b's.
- Real-world applications: compiler design, input validation, search algorithms, spell checkers.
:::

**Syntax** (slide 6) is the set of rules for the **structure** of a sentence: how words and phrases are arranged into well-formed sentences. **Semantics** (slide 7) is the **meaning** a sentence carries: what it actually communicates.

| | Correct syntax | Invalid syntax | Correct syntax, bad semantics |
|---|---|---|---|
| Natural language | "The cat sits on the mat" | "Cat the mat on sits the" (wrong word order) | "The unicorn danced on the ceiling" |
| Programming | `if (x > 5) { return true; }` | `if x > 5) return true;` (missing parenthesis and braces) | `let totalPrice = price - discount;` when you meant to add |
| Mathematics | $3x+4=10$ | $3x+{}=10$ (missing operand) | $x=4\div 0$ (division by zero) |

::: idea Computational models (slide 8)
The two models of this lecture are **finite-state machines (FSMs)** and **Turing machines** (more powerful computation). Most models in formal language theory (FSMs, Turing machines, context-free grammars) deal with **syntax recognition**. Understanding **semantics** usually needs more complex systems, like NLP.
:::

## Finite-state machine with output
It has a finite set of **states**, a **start state**, inputs, a **transition function** $f$ (next state) and an **output function** $g$.

::: rule Finite-state automaton (slides 9 and 10)
A **finite-state automaton (FSA)** is like a flowchart that processes the input **one symbol at a time** and moves between states based on what it reads. It has:
1. a **finite set of states**,
2. **transitions** between states based on the inputs,
3. a **starting state**,
4. (sometimes) **accepting states**.

- **State diagram**: the picture. States are **circles**, transitions are **arrows** labelled with the input symbol (and, for a machine with output, input/output).
- **State table**: the same information as a table. It lists the current states, the input symbols and the next states (and the outputs).
:::

!graph state | s0 0 0; s1 2 0; s2 4 0 | s0-s1 0/0; s1-s0 0/0; s0-s0 1/1; s1-s2 1/1; s2-s1 0/0; s2-s1 1/0; >s0 | Label = input / output.
| State | $f$: 0 | $f$: 1 | $g$: 0 | $g$: 1 |
|---|---|---|---|---|
| $s_0$ | $s_1$ | $s_0$ | 0 | 1 |
| $s_1$ | $s_0$ | $s_2$ | 0 | 1 |
| $s_2$ | $s_1$ | $s_1$ | 0 | 0 |

::: rule Table to diagram and back
Each **row and input** is **one arrow**: from the row's state to $f$, labelled input/output. So a machine with $n$ states and 2 inputs has $2n$ arrows. Count them.
:::
::: rule Run a machine
Make a table: step, current state, input, next state, output. The next state becomes the current state of the next row. Read the output column from top to bottom.
:::
::: ex Run 01110 {Lecture 7, slides 11 and 12, Rosen ex. 1(a) and 3(a)}
Use the machine above. (a) Draw the state diagram from the table. (b) Find the output for the input 01110.
---
1. **Diagram**: one arrow per row and input. Start arrow into $s_0$. $s_0$: on 0 go to $s_1$ with output 0 (label 0/0), on 1 stay in $s_0$ with output 1 (loop 1/1). $s_1$: 0/0 to $s_0$, 1/1 to $s_2$. $s_2$: 0/0 to $s_1$ and 1/0 to $s_1$. That is $3\times2=6$ arrows, as drawn above.
2. **Run** the input from $s_0$, one symbol per row:

| Step | State | Input | Next | Output |
|---|---|---|---|---|
| 1 | $s_0$ | 0 | $s_1$ | 0 |
| 2 | $s_1$ | 1 | $s_2$ | 1 |
| 3 | $s_2$ | 1 | $s_1$ | 0 |
| 4 | $s_1$ | 1 | $s_2$ | 1 |
| 5 | $s_2$ | 0 | $s_1$ | 0 |

Output: **01010**
:::
::: ex Practice: Rosen ex. 1(b) and 3(b) {Lecture 7, slide 13}
| State | $f$: 0 | $f$: 1 | $g$: 0 | $g$: 1 |
|---|---|---|---|---|
| $s_0$ | $s_1$ | $s_0$ | 0 | 0 |
| $s_1$ | $s_2$ | $s_0$ | 1 | 1 |
| $s_2$ | $s_0$ | $s_3$ | 0 | 1 |
| $s_3$ | $s_1$ | $s_2$ | 1 | 0 |

Draw the state diagram and find the output for the input 01110. (No solution on the slide.)
---
1. **Diagram**: $4\times2=8$ arrows, start arrow into $s_0$. $s_0\xrightarrow{0/0}s_1$, $s_0\xrightarrow{1/0}s_0$ (loop), $s_1\xrightarrow{0/1}s_2$, $s_1\xrightarrow{1/1}s_0$, $s_2\xrightarrow{0/0}s_0$, $s_2\xrightarrow{1/1}s_3$, $s_3\xrightarrow{0/1}s_1$, $s_3\xrightarrow{1/0}s_2$.
2. **Run 01110**:

| Step | State | Input | Next | Output |
|---|---|---|---|---|
| 1 | $s_0$ | 0 | $s_1$ | 0 |
| 2 | $s_1$ | 1 | $s_0$ | 1 |
| 3 | $s_0$ | 1 | $s_0$ | 0 |
| 4 | $s_0$ | 1 | $s_0$ | 0 |
| 5 | $s_0$ | 0 | $s_1$ | 0 |

Output: **01000**
:::
::: ex Diagram to table {Lecture 7, slides 14 and 15, Rosen ex. 2(a) and 4(a)}
Arrows (label = input, output): $s_0\xrightarrow{0,1}s_1$, $s_0\xrightarrow{1,0}s_2$, $s_1\xrightarrow{0,1}s_0$, $s_1\xrightarrow{1,0}s_3$, $s_2\xrightarrow{0,0}s_3$, $s_2\xrightarrow{1,0}s_0$, $s_3\xrightarrow{0,1}s_1$, $s_3\xrightarrow{1,1}s_2$. Write the state table and find the output for 10001.
---
1. **Table**: for each state, read its arrow on 0 and its arrow on 1. The head of the arrow goes in $f$, the second label goes in $g$.

| State | $f$: 0 | $f$: 1 | $g$: 0 | $g$: 1 |
|---|---|---|---|---|
| $s_0$ | $s_1$ | $s_2$ | 1 | 0 |
| $s_1$ | $s_0$ | $s_3$ | 1 | 0 |
| $s_2$ | $s_3$ | $s_0$ | 0 | 0 |
| $s_3$ | $s_1$ | $s_2$ | 1 | 1 |

2. **Run 10001** (the slide shows only the table; this run was checked by hand and by program):

| Step | State | Input | Next | Output |
|---|---|---|---|---|
| 1 | $s_0$ | 1 | $s_2$ | 0 |
| 2 | $s_2$ | 0 | $s_3$ | 0 |
| 3 | $s_3$ | 0 | $s_1$ | 1 |
| 4 | $s_1$ | 0 | $s_0$ | 1 |
| 5 | $s_0$ | 1 | $s_2$ | 0 |

Run: $s_0\to s_2\to s_3\to s_1\to s_0\to s_2$. Output: **00110**
:::
::: ex Practice: exercise 2(b) {Lecture 7, slide 16, Rosen ex. 2(b) and 4(b)}
Arrows: $s_0\xrightarrow{0,0}s_1$, $s_0\xrightarrow{1,1}s_2$, $s_1\xrightarrow{0,0}s_2$, $s_1\xrightarrow{1,0}s_1$, $s_2\xrightarrow{0,1}s_2$, $s_2\xrightarrow{1,0}s_0$. Table, and output for 10001?
---
1. **Table**:

| State | $f$: 0 | $f$: 1 | $g$: 0 | $g$: 1 |
|---|---|---|---|---|
| $s_0$ | $s_1$ | $s_2$ | 0 | 1 |
| $s_1$ | $s_2$ | $s_1$ | 0 | 0 |
| $s_2$ | $s_2$ | $s_0$ | 1 | 0 |

2. **Run 10001**:

| Step | State | Input | Next | Output |
|---|---|---|---|---|
| 1 | $s_0$ | 1 | $s_2$ | 1 |
| 2 | $s_2$ | 0 | $s_2$ | 1 |
| 3 | $s_2$ | 0 | $s_2$ | 1 |
| 4 | $s_2$ | 0 | $s_2$ | 1 |
| 5 | $s_2$ | 1 | $s_0$ | 0 |

Run: $s_0\to s_2\to s_2\to s_2\to s_2\to s_0$. Output: **11110**
:::
::: watch Two label styles
Slide 12 writes labels as **input/output** (0/1). Slides 14 and 16 write **input,output** (0,1). Both mean the same: the **first** symbol is what is read, the **second** is what is printed. Never swap them.
:::
**Where they are used**: network protocols (waiting, connected, transfer, closing), signal decoders, compilers splitting code into tokens, mobile **handover** between towers.

## FSM applications
A machine like the one in ex. 1(a) can be used for (slide 17): **pattern detection** in binary sequences, simple **encoding/decoding**, **state-based control** systems, and **protocol implementation** in digital communications. Its structure suggests it detects patterns in binary input or does a simple transformation of binary data.

**1. Network protocol** (slides 18 and 19). Models a simple TCP-like connection. Start state: Waiting for Connection.

| From | Input | To |
|---|---|---|
| Waiting for Connection | Connection Request | Connected |
| Connected | Timeout | Waiting for Connection |
| Connected | ACK | Data Transfer |
| Data Transfer | Data Packet | Data Transfer (loop) |
| Data Transfer | Disconnect Request | Connection Closing |
| Connection Closing | ACK | Waiting for Connection |

**2. Digital signal decoder** (slides 18 and 19). Shows how a receiver detects and processes signals. Frame Complete is the accepting state (double circle).

| From | Input | To |
|---|---|---|
| Waiting for Signal | 01010101 | Preamble Detected |
| Preamble Detected | Timeout | Waiting for Signal |
| Preamble Detected | 10101011 | Receiving Data |
| Receiving Data | Data bits | Receiving Data (loop) |
| Receiving Data | Invalid pattern | Error State |
| Error State | Reset | Waiting for Signal |
| Receiving Data | End pattern | Frame Complete |
| Frame Complete | Next frame | Waiting for Signal |

**3. Compiler lexical analyser** (slides 20 and 21). Shows how a compiler breaks code into **tokens**. Inputs: letters, digits, quotes, spaces. Start is the accepting state.

| From | Input | To |
|---|---|---|
| Start | whitespace | Start (loop) |
| Start | letter | Reading Identifier |
| Reading Identifier | letter/digit | Reading Identifier (loop) |
| Reading Identifier | whitespace/operator | Start |
| Start | digit | Reading Number |
| Reading Number | digit, decimal point | Reading Number (loops) |
| Reading Number | whitespace/operator | Start |
| Start | quote | Reading String |
| Reading String | any char except quote | Reading String (loop) |
| Reading String | quote | Start |

**4. Mobile network handover** (slides 20 and 22). Shows how a phone moves between cell towers. Inputs: signal strength measurements.

| From | Input | To |
|---|---|---|
| Connected to Tower A | Signal < Threshold A | Signal Weakening |
| Signal Weakening | Signal > Threshold A | Connected to Tower A |
| Signal Weakening | Tower B detected, Signal > Threshold B | Handover in Progress |
| Handover in Progress | Handover failed | Connected to Tower A |
| Handover in Progress | Handover complete | Connected to Tower B |
| Connected to Tower B | Signal < Threshold B | Signal Weakening |

## Finite automaton without output: a recogniser
It has **accepting states** (double circle). A string is **accepted** if the machine ends in one.

::: rule Password validation rules (slide 23)
A password is valid if it **starts with a letter**, **contains at least one digit**, and is **at least 3 characters** long.
- **S1**: starting state.
- **S2**: we have seen a letter as the first character.
- **S3**: we have seen a digit somewhere in the password.
- **S4**: the password is at least 3 characters long **and** meets all the rules (accepting state).
:::

!graph state acc=4 | 1 0 0.8; 2 1.9 0.8; 3 3.8 0; 4 5.7 0.8 | 1-1 digit; 1-2 letter; 2-2 letter; 2-3 digit; 3-3 a/1; 3-4 3rd+; 2-4 digit, 3rd+; 4-4 any; >1 | Password checker: starts with a letter, has a digit, at least 3 characters. (State 3: "seen a digit".)

The transitions of slide 24:

| From | Input | To |
|---|---|---|
| S1 Start | digit/symbol | S1 (red dashed loop: rejected) |
| S1 Start | letter | S2 First char is letter |
| S2 | letter | S2 (loop) |
| S2 | digit | S3 Seen digit |
| S2 | digit (3rd or later char) | S4 Valid password |
| S3 | letter/digit | S3 (loop) |
| S3 | letter/digit (3rd or later char) | S4 Valid password |
| S4 | any char | S4 (loop) |

| Input | Path | Result |
|---|---|---|
| a1b | 1 → 2 → 3 → 4 | valid |
| ab | 1 → 2 → 2 | invalid: no digit, too short |
| 1ab | stays in 1 at the first character | invalid: does not start with a letter |

::: ex Testing the password FSA {Lecture 7, slides 25 and 26}
Trace "a1b", "ab" and "1ab".
---
1. **"a1b"**: start at S1. Read 'a' (letter): go to S2. Read '1' (digit): go to S3. Read 'b' (letter), the 3rd character: go to S4. **Valid**, it ends in the accepting state S4.
2. **"ab"**: start at S1. Read 'a' (letter): go to S2. Read 'b' (letter): stay in S2. End of input in S2, which is not accepting. **Invalid** (no digit and too short).
3. **"1ab"**: start at S1. Read '1' (digit): stay in S1, the first character is invalid. **Invalid** (does not start with a letter).
:::
::: watch Accept only at the end
Decide **after the last symbol**: accepted only if the machine is then in a double-circle state. The red dashed loop on Start means the string is **rejected**: once the first character is not a letter, the answer is invalid whatever follows, as slide 26 says for "1ab".
:::
::: ex Modified password FSA {Lecture 7, slide 27}
Change the FSA so the password must also contain a **special character**.
---
Add states for "seen a special character" and "seen a digit and a special character":

| From | Input | To |
|---|---|---|
| Start | digit/symbol | Start (red dashed: reject) |
| Start | letter | First char is letter |
| First char is letter | letter | First char is letter (loop) |
| First char is letter | digit | Seen digit |
| First char is letter | special char | Seen special char |
| Seen digit | digit/letter | Seen digit (loop) |
| Seen digit | special char | Seen digit and special |
| Seen special char | special char/letter | Seen special char (loop) |
| Seen special char | digit | Seen digit and special |
| Seen digit and special | any char | Seen digit and special (loop) |
| Seen digit and special | any char (3rd or later) | Valid password |
| Valid password (accepting) | any char | Valid password (loop) |

Idea: each new rule needs a state that **remembers** it was met. Both orders (digit first or special first) must lead to "Seen digit and special".
:::

## Turing machines
**Parts**: a control unit with states, an **infinite tape** of cells, and a **read/write head** that moves left or right.
::: rule The five-tuple
$$(\text{state},\ \text{symbol read},\ \text{next state},\ \text{symbol written},\ \text{direction})$$
$(s_0,1,s_1,0,R)$: in $s_0$ reading 1, go to $s_1$, write 0, move right. **The machine halts when no rule fits** the current state and symbol. It starts in $s_0$ on the leftmost non-blank cell.
:::
!fig tape | One step: read, write, change state, move.
::: rule Trace a Turing machine
1. Write the tape with the head marked: in this page **[x]** is the cell under the head. B is a blank.
2. Find the rule whose first two entries are (current state, symbol under the head).
3. **Write** the new symbol in that cell, **change** the state, **move** the head one cell L or R.
4. Repeat. When no rule starts with (state, symbol), the machine **halts**. Copy the final tape.
:::
::: ex Run a Turing machine {Lecture 7, slides 29 to 32}
Rules: $(s_0,0,s_0,0,R)$, $(s_0,1,s_1,1,R)$, $(s_0,B,s_3,B,R)$, $(s_1,0,s_0,0,R)$, $(s_1,1,s_2,0,L)$, $(s_1,B,s_3,B,R)$, $(s_2,1,s_3,0,R)$. Tape: 0 1 0 1 1 0. What is the final tape?
---
Number the rules 1 to 7 in the order given (slide 30):
1. $(s_0,0,s_0,0,R)$: read 0 in $s_0$, write 0, move right, stay in $s_0$.
2. $(s_0,1,s_1,1,R)$: read 1 in $s_0$, write 1, move right, go to $s_1$.
3. $(s_0,B,s_3,B,R)$: read blank in $s_0$, write blank, move right, halt in $s_3$.
4. $(s_1,0,s_0,0,R)$: read 0 in $s_1$, write 0, move right, back to $s_0$.
5. $(s_1,1,s_2,0,L)$: read 1 in $s_1$, write 0, move left, go to $s_2$.
6. $(s_1,B,s_3,B,R)$: read blank in $s_1$, write blank, move right, halt.
7. $(s_2,1,s_3,0,R)$: read 1 in $s_2$, write 0, move right, halt.

Trace (slides 29, 31, 32):

| Position | State | Tape (head in [ ]) | Rule used |
|---|---|---|---|
| (a) | $s_0$ | B B [0] 1 0 1 1 0 B B | 1: write 0, R |
| (b) | $s_0$ | B B 0 [1] 0 1 1 0 B B | 2: write 1, go to $s_1$, R |
| (c) | $s_1$ | B B 0 1 [0] 1 1 0 B B | 4: write 0, back to $s_0$, R |
| (d) | $s_0$ | B B 0 1 0 [1] 1 0 B B | 2: write 1, go to $s_1$, R |
| (e) | $s_1$ | B B 0 1 0 1 [1] 0 B B | 5: write **0**, go to $s_2$, L |
| (f) | $s_2$ | B B 0 1 0 [1] 0 0 B B | 7: write **0**, go to $s_3$, R |
| (g) | $s_3$ | B B 0 1 0 0 [0] 0 B B | no rule for $(s_3,0)$: **halt** |

| Step | State | Reads | Writes | Next | Move | Tape after |
|---|---|---|---|---|---|---|
| 1 | $s_0$ | 0 | 0 | $s_0$ | R | 0 1 0 1 1 0 |
| 2 | $s_0$ | 1 | 1 | $s_1$ | R | 0 1 0 1 1 0 |
| 3 | $s_1$ | 0 | 0 | $s_0$ | R | 0 1 0 1 1 0 |
| 4 | $s_0$ | 1 | 1 | $s_1$ | R | 0 1 0 1 1 0 |
| 5 | $s_1$ | 1 | 0 | $s_2$ | L | 0 1 0 1 **0** 0 |
| 6 | $s_2$ | 1 | 0 | $s_3$ | R | 0 1 0 **0** 0 0 |

No rule for $s_3$: halt. Final tape: **…B B 0 1 0 0 0 0 B B…**. It finds the first pair 11 and changes it to 00.

What it does (slide 30): it scans the tape looking for 1s. After a 1, if the **next** symbol is also 1, it changes both to 0 and halts. So it looks for two consecutive 1s and changes both to 0.
:::
::: ex Four tapes {Lecture 7, slides 33 to 35, Rosen p. 936 ex. 1}
Rules: $(s_0,0,s_1,1,R)$, $(s_0,1,s_1,0,R)$, $(s_0,B,s_1,0,R)$, $(s_1,0,s_2,1,L)$, $(s_1,1,s_1,0,R)$, $(s_1,B,s_2,0,L)$. Tapes: (a) 0011, (b) 101, (c) 11B01, (d) all blank. The machine starts in $s_0$ on the first non-blank cell. (Slide 34 solves (a). Slide 35 leaves (b), (c), (d) as practice.)
---
1. (a) $s_0$ reads 0: writes 1, R. $s_1$ reads 0: writes 1, L. $s_2$ halts. Tape **1111**
2. (b) $s_0$ reads 1: writes 0, R. $s_1$ reads 0: writes 1, L. Halt. Tape **011**
3. (c) $s_0$ reads 1: 0, R. $s_1$ reads 1: 0, R. $s_1$ reads B: 0, L. Halt. Tape **00001**
4. (d) $s_0$ reads B: 0, R. $s_1$ reads B: 0, L. Halt. Tape **00**

The full traces, in the slide 34 format:

**(a)** (slide 34)

| Step | State | Tape | Rule |
|---|---|---|---|
| Initial | $s_0$ | B B [0] 0 1 1 B B | $(s_0,0,s_1,1,R)$ |
| 1 | $s_1$ | B B 1 [0] 1 1 B B | $(s_1,0,s_2,1,L)$ |
| 2 | $s_2$ | B B [1] 1 1 1 B B | no rule for $(s_2,1)$: halt |

Final tape: **…B B 1 1 1 1 B B…**

**(b)**

| Step | State | Tape | Rule |
|---|---|---|---|
| Initial | $s_0$ | B B [1] 0 1 B B | $(s_0,1,s_1,0,R)$ |
| 1 | $s_1$ | B B 0 [0] 1 B B | $(s_1,0,s_2,1,L)$ |
| 2 | $s_2$ | B B [0] 1 1 B B | no rule for $(s_2,0)$: halt |

Final tape: **…B B 0 1 1 B B…**

**(c)**

| Step | State | Tape | Rule |
|---|---|---|---|
| Initial | $s_0$ | B B [1] 1 B 0 1 B | $(s_0,1,s_1,0,R)$ |
| 1 | $s_1$ | B B 0 [1] B 0 1 B | $(s_1,1,s_1,0,R)$ |
| 2 | $s_1$ | B B 0 0 [B] 0 1 B | $(s_1,B,s_2,0,L)$ |
| 3 | $s_2$ | B B 0 [0] 0 0 1 B | no rule for $(s_2,0)$: halt |

Final tape: **…B B 0 0 0 0 1 B…**

**(d)** All cells are blank, so the head starts on any blank cell.

| Step | State | Tape | Rule |
|---|---|---|---|
| Initial | $s_0$ | B B [B] B B B | $(s_0,B,s_1,0,R)$ |
| 1 | $s_1$ | B B 0 [B] B B | $(s_1,B,s_2,0,L)$ |
| 2 | $s_2$ | B B [0] 0 B B | no rule for $(s_2,0)$: halt |

Final tape: **…B B 0 0 B B…**
:::
::: watch No rule means halt
In this machine $s_2$ has **no rules at all**, so it halts as soon as it enters $s_2$. In (c) the blank in the middle of the tape is read like any other symbol: the rule $(s_1,B,s_2,0,L)$ fires there.
:::

## Adding two numbers with a Turing machine
**Unary** ($2=11$, $1=1$, separator 0): input 1101. $s_0$ walks right over 1s, changes the 0 into a 1, then $s_1$ walks to the blank and accepts. The tape 1111 needs one 1 removed to mean 3, which is the limitation the lecture asks about.
**Binary**: the carry is remembered in the **state**, not on the tape.

::: ex Unary addition 2 + 1 {Lecture 7, slide 36}
Input tape 1101 means 11 (two), separator 0, 1 (one). Trace the machine. Head in [ ], □ = blank.
---
The machine has three states: $s_0$ is the initial state (it processes the first number), $s_1$ is the intermediate state (after the separator is found), $s_2$ is the final accepting state.

| Step | Tape | State |
|---|---|---|
| Initial | [1] 1 0 1 □ | $s_0$ |
| Step 1 | 1 [1] 0 1 □ | $s_0$ |
| Step 2 | 1 1 [0] 1 □ | $s_0$ |
| Step 3 | 1 1 1 [1] □ | $s_1$ (the separator 0 was overwritten with 1) |
| Final | 1 1 1 1 [□] | $s_2$ (accept) |

1. In $s_0$ the head moves right over the 1s of the first number.
2. At the separator 0 it writes 1 and goes to $s_1$.
3. In $s_1$ it moves right over the 1s of the second number.
4. At the blank it goes to $s_2$ and accepts.

**Limitation?** (the slide's question): the final tape is 1111, which is **4** in unary, not 3. The machine joins the two numbers but never erases one 1. A correct adder must also go back and erase one 1 (for example, at the blank move left and write a blank over the last 1).
:::
::: ex Binary addition 10 + 01 (for reading only) {Lecture 7, slide 37}
Five-tuples (□ = blank): $(s_0,1,s_0,1,R)$, $(s_0,0,s_0,0,R)$, $(s_0,+,s_1,□,R)$, $(s_1,0,s_1,0,R)$, $(s_1,1,s_1,1,R)$, $(s_1,□,s_2,□,L)$, $(s_2,1,s_3,□,L)$, $(s_3,0,s_4,□,L)$, $(s_4,□,s_5,1,R)$.
---
**Carry handling**: in a Turing machine the **carry is encoded in the states**, not written on the tape. The state you are in "remembers" whether there is a carry.

The slide marks this example "for reading only" and gives no trace.
:::
::: watch Do not copy the binary machine as a model answer
If you trace the nine tuples on 1 0 + 0 1 yourself, the tape ends as **1 0 1** (the + cell gets the 1), which is not 11 (three). So the slide's binary machine is only a sketch of the idea. The exam point is the sentence: **carry is kept in the states**.
:::
::: rule Can an FSA add two numbers? (slides 38 and 39)
**No**, for two reasons:
1. **Limited memory**: an FSM has no memory beyond its current state. It cannot remember how many symbols it has seen or keep a running calculation. It can say whether a string belongs to a language, but it cannot **transform** one string into another. To add "11+1" it would need to remember both numbers and produce "111".
2. **Read-only**: an FSM can only **read** its input, not change it. A Turing machine can **read and write** its tape. The unary adder must replace the separator 0 with a 1, which an FSM cannot do.
:::

## FSM against Turing machine
| | FSM | Turing machine |
|---|---|---|
| Memory | only the current state | unlimited tape |
| Input | read once, left to right | read **and write**, both directions |
| Can add two numbers of any length? | no | yes |
| Can recognise $a^nb^n$? | no | yes |

::: tip Practice from the last slide (slide 40)
- FSM (Rosen Sec. 13.2, page 903): exercises 2(c) and 4(c).
- TM (Rosen Sec. 13.5, page 936): exercise 1(c) and 1(d). Their full traces are in the "Four tapes" example above.
:::

::: mcq
Q: What does $(s_0,1,s_1,0,R)$ tell the machine?
- in $s_0$ reading 1: go to $s_1$, write 0, move left
* in $s_0$ reading 1: go to $s_1$, write 0, move right
- in $s_1$ reading 0: go to $s_0$, write 1, move right
- in $s_1$ reading 0: go to $s_0$, write 1, move left
> State, read, next, write, move. This was a question in the Fall 2025 final.
Q: A Turing machine halts when...
- it reaches the end of the tape
- it writes a blank
* no rule matches the current state and symbol
- it returns to $s_0$
> The tape is infinite, so there is no end.
Q: A machine with 5 states and inputs {0, 1} has how many arrows?
- 5
- 7
* 10
- 25
> One per state and input.
Q: Why can a finite automaton not add two unary numbers of any size?
- it is too slow
* it has no memory beyond its state and cannot write
- it cannot read 1s
- it has no start state
> It would need to count without limit.
:::

=== sheet1 | sheets | Sheet 1 | Propositional logic, solved | Sheet 1 (Fall 2026), 1.1 and 1.2
## 1.1 Propositional logic
::: q 1. Propositions or not?
(a) Boston is the capital of Massachusetts. (b) Miami is the capital of Florida. (c) $2+3=5$. (d) $5+7=10$. (e) $x+2=11$. (f) Answer this question.
---
**Keywords:** "proposition", "true or false". Look for a statement, a command, a question, or a variable.

**How to solve:**

1. Ask: is it a **declarative sentence** (a statement, not a command or a question)?
2. Ask: is it **either true or false** right now, with no unknown variable like $x$?
3. If both answers are yes, it is a proposition. Then give its truth value, T or F.
4. If it is a command, a question, or depends on a variable, write "not a proposition" and give the reason.

**Solution:**

1. (a) A statement about a fact. It is true. **Proposition, T.**
2. (b) A statement about a fact. The capital of Florida is Tallahassee, so it is false. **Proposition, F.**
3. (c) A closed statement with numbers only. $2+3=5$ is true. **Proposition, T.**
4. (d) A closed statement. $5+7=12\ne10$, so it is false. **Proposition, F.**
5. (e) The truth depends on $x$ (true only when $x=9$). **Not a proposition.**
6. (f) It is a command, not a statement. **Not a proposition.**
:::
::: q 2. Negate each sentence
(a) Linda is younger than Sanjay. (b) Mei makes more money than Isabella. (c) Moshe is taller than Monica. (d) Abby is richer than Ricardo.
---
**Keywords:** "negation", $\neg p$, "it is not the case that".

**How to solve:**

1. Call the sentence $p$.
2. $\neg p$ is true exactly when $p$ is false. So write "It is not the case that $p$", or put **not** in front of the verb.
3. Do **not** jump to the opposite word ("older", "poorer"). The opposite misses the "equal" case.

**Solution:**

1. (a) **Linda is not younger than Sanjay.** (Same as: it is not the case that Linda is younger than Sanjay.)
2. (b) **Mei does not make more money than Isabella.**
3. (c) **Moshe is not taller than Monica.**
4. (d) **Abby is not richer than Ricardo.**

Careful: "Linda is older than Sanjay" is wrong. They could be the same age, and then both "younger" and "older" are false.
:::
::: q 3. Three smartphones
A: 256 MB RAM, 32 GB ROM, 8 MP. B: 288, 64, 4. C: 128, 32, 5. True or false? (a) B has the most RAM. (b) C has more ROM or a higher resolution camera than B. (c) B has more RAM, more ROM and a higher resolution camera than A. (d) If B has more RAM and more ROM than C, then it also has a higher resolution camera. (e) A has more RAM than B if and only if B has more RAM than A.
---
**Keywords:** "or", "and", "if, then", "if and only if": each sentence is a compound proposition.

**How to solve:**

1. Split the sentence into its simple parts (atomic propositions).
2. Give each part T or F from the data table.
3. Find the connective: or $\lor$, and $\land$, if-then $\to$, iff $\leftrightarrow$.
4. Use that connective's truth table to get the final value.

**Solution:**

1. (a) B has 288, A has 256, C has 128. 288 is the largest. **T**
2. (b) "C more ROM than B": $32>64$ is F. "C higher camera than B": $5>4$ is T. So $F\lor T=$ **T**
3. (c) "B more RAM than A": $288>256$ T. "More ROM": $64>32$ T. "Higher camera": $4>8$ F. So $T\land T\land F=$ **F**
4. (d) Hypothesis: B more RAM than C ($288>128$ T) and more ROM ($64>32$ T), so $T\land T=T$. Conclusion: B higher camera than C, $4>5$ F. So $T\to F=$ **F**
5. (e) "A more RAM than B": $256>288$ F. "B more RAM than A": T. So $F\leftrightarrow T=$ **F**
:::
::: q 4 and 5. From symbols to English
$p$: I bought a ticket this week, $q$: I won the jackpot. Say $\neg p$, $p\lor q$, $p\to q$, $p\land q$, $p\leftrightarrow q$, $\neg p\to\neg q$, $\neg p\land\neg q$, $\neg p\lor(p\land q)$.
---
**Keywords:** "express in English", the symbols $\neg,\land,\lor,\to,\leftrightarrow$.

**How to solve:**

1. Replace each letter by its sentence. Replace $\neg p$ by the sentence with "not".
2. Read each connective: $\land$ = "and", $\lor$ = "or", $p\to q$ = "if $p$, then $q$", $p\leftrightarrow q$ = "$p$ if and only if $q$".
3. Brackets first. Keep the grouping in the English with commas or "or ... and ...".

**Solution:**

1. $\neg p$: **I did not buy a ticket this week.**
2. $p\lor q$: **I bought a ticket this week, or I won the jackpot.**
3. $p\to q$: **If I bought a ticket this week, then I won the jackpot.**
4. $p\land q$: **I bought a ticket this week, and I won the jackpot.**
5. $p\leftrightarrow q$: **I bought a ticket this week if and only if I won the jackpot.**
6. $\neg p\to\neg q$: **If I did not buy a ticket this week, then I did not win the jackpot.**
7. $\neg p\land\neg q$: **I did not buy a ticket this week, and I did not win the jackpot.**
8. $\neg p\lor(p\land q)$: **Either I did not buy a ticket this week, or I bought a ticket this week and I won the jackpot.**

Question 5 is the same drill with $p$: "the election is decided" and $q$: "the votes have been counted". Example: $\neg q\lor(\neg p\land q)$ reads **"The votes have not been counted, or the election is not decided and the votes have been counted."**
:::
::: q 6. From English to symbols
$p$: it is below freezing, $q$: it is snowing. (a) below freezing and snowing (b) below freezing but not snowing (c) not below freezing and not snowing (d) snowing or below freezing or both (e) if below freezing then also snowing (f) either below freezing or snowing, but not snowing if below freezing (g) below freezing is necessary and sufficient for snow
---
**Keywords:** "and", "but", "not", "or both", "if ... then", "necessary and sufficient".

**How to solve:**

1. Find each atomic part and replace it by $p$ or $q$. A "not" gives $\neg$.
2. Translate the joining words: "and" / **"but"** = $\land$. "or" / "or both" = $\lor$ (inclusive). "if $a$ then $b$" and "$b$ if $a$" = $a\to b$. "necessary and sufficient" = $\leftrightarrow$.
3. Add brackets so each connective joins the right pieces.

**Solution:**

1. (a) **$p\land q$**
2. (b) "but" means "and": **$p\land\neg q$**
3. (c) **$\neg p\land\neg q$**
4. (d) "or both" is the inclusive or: **$p\lor q$**
5. (e) **$p\to q$**
6. (f) Two pieces joined by "but" (= and). Piece 1: "below freezing or snowing" $=p\lor q$. Piece 2: "not snowing if below freezing" = "if below freezing then not snowing" $=p\to\neg q$. Answer: **$(p\lor q)\land(p\to\neg q)$**
7. (g) **$p\leftrightarrow q$**
:::
::: q 7 and 8. True or false arrows
7: (a) $2+2=4\leftrightarrow1+1=2$ (b) $1+1=2\leftrightarrow2+3=4$ (c) $1+1=3\leftrightarrow$ monkeys fly (d) $0>1\leftrightarrow2>1$. 8: (a) $1+1=2\to2+2=5$ (b) $1+1=3\to2+2=4$ (c) $1+1=3\to2+2=5$ (d) monkeys fly $\to1+1=3$
---
**Keywords:** "if and only if" ($\leftrightarrow$), "if, then" ($\to$), "true or false".

**How to solve:**

1. Find the truth value of the left side and of the right side alone.
2. For $\leftrightarrow$: true when **both sides are the same** (T,T or F,F), false when they differ.
3. For $\to$: false **only** when the left is T and the right is F (T→F). Any false left side gives T (vacuous truth).

**Solution:**

1. 7(a) $2+2=4$ T, $1+1=2$ T. $T\leftrightarrow T=$ **T**
2. 7(b) $1+1=2$ T, $2+3=4$ F. $T\leftrightarrow F=$ **F**
3. 7(c) $1+1=3$ F, monkeys fly F. $F\leftrightarrow F=$ **T**
4. 7(d) $0>1$ F, $2>1$ T. $F\leftrightarrow T=$ **F**
5. 8(a) $1+1=2$ T, $2+2=5$ F. $T\to F=$ **F**
6. 8(b) $1+1=3$ F, $2+2=4$ T. $F\to T=$ **T**
7. 8(c) $1+1=3$ F, $2+2=5$ F. $F\to F=$ **T**
8. 8(d) monkeys fly F, $1+1=3$ F. $F\to F=$ **T**
:::
::: q 9. Converse, contrapositive, inverse
(a) If it snows today, I will ski tomorrow. (b) I come to class whenever there is going to be a quiz. (c) A positive integer is a prime only if it has no divisors other than 1 and itself.
---
**Keywords:** "converse", "contrapositive", "inverse", and the hidden-arrow words "whenever", "only if".

**How to solve:**

1. Rewrite the sentence as "if $p$, then $q$". "$q$ **whenever** $p$" is $p\to q$. "$p$ **only if** $q$" is $p\to q$.
2. Converse: swap the two sides, $q\to p$.
3. Contrapositive: swap and negate both, $\neg q\to\neg p$ (this one is equivalent to the original).
4. Inverse: negate both, keep the order, $\neg p\to\neg q$.
5. Write each one as an "if, then" English sentence.

**Solution:**

(a) $p$: it snows today. $q$: I will ski tomorrow. Already $p\to q$.

1. Converse ($q\to p$): **If I ski tomorrow, then it snowed today.**
2. Contrapositive ($\neg q\to\neg p$): **If I do not ski tomorrow, then it did not snow today.**
3. Inverse ($\neg p\to\neg q$): **If it does not snow today, then I will not ski tomorrow.**

(b) "I come **whenever** there is a quiz". $p$: there is going to be a quiz. $q$: I come to class. So $p\to q$: if there is going to be a quiz, I come to class.

1. Converse: **If I come to class, then there is going to be a quiz.**
2. Contrapositive: **If I do not come to class, then there is not going to be a quiz.**
3. Inverse: **If there is not going to be a quiz, then I do not come to class.**

(c) "prime **only if** no other divisors". $p$: a positive integer is prime. $q$: it has no divisors other than 1 and itself. So $p\to q$.

1. Converse: **If a positive integer has no divisors other than 1 and itself, then it is prime.**
2. Contrapositive: **If a positive integer has a divisor other than 1 and itself, then it is not prime.**
3. Inverse: **If a positive integer is not prime, then it has a divisor other than 1 and itself.**
:::
::: watch Slip in the model answer
For 9(c) the model answer uses "if and only if". Converse, inverse and contrapositive are plain "if, then" statements.
:::
::: q 10. How many rows?
(a) $p\to\neg p$ (b) $(p\lor\neg r)\land(q\lor\neg s)$ (c) $q\lor p\lor\neg s\lor\neg r\lor\neg t\lor u$ (d) $(p\land r\land t)\leftrightarrow(q\land t)$
---
**Keywords:** "how many rows", "truth table".

**How to solve:**

1. List the **different** variable letters. A letter that appears twice, or with a $\neg$, counts once.
2. If there are $n$ different letters, the table has $2^n$ rows.

**Solution:**

1. (a) Letters: $p$. $n=1$, rows $=2^1=$ **2**
2. (b) Letters: $p,q,r,s$. $n=4$, rows $=2^4=$ **16**
3. (c) Letters: $p,q,r,s,t,u$. $n=6$, rows $=2^6=$ **64**
4. (d) Letters: $p,q,r,t$ ($t$ appears twice, counted once). $n=4$, rows $=2^4=$ **16**
:::
::: q 11. Truth tables
(a) $(p\lor q)\to(p\oplus q)$ (b) $(p\oplus q)\to(p\land q)$ (c) $(p\lor q)\oplus(p\land q)$ (d) $(p\leftrightarrow q)\oplus(\neg p\leftrightarrow q)$ (e) $(p\leftrightarrow q)\oplus(\neg p\leftrightarrow\neg r)$ (f) $(p\oplus q)\to(p\oplus\neg q)$
---
**Keywords:** "construct a truth table", $\oplus$ (XOR), $\to$, $\leftrightarrow$.

**How to solve:**

1. Count the letters, $n$, and write the $2^n$ rows in the lecture order (TT, TF, FT, FF; for three letters TTT down to FFF).
2. Add a column for each negation ($\neg p$, $\neg q$, ...).
3. Add a column for each bracket, inside first.
4. Last column: apply the main connective. $\oplus$ is T when the two sides **differ**. $\to$ is F only for T→F. $\leftrightarrow$ is T when the two sides are **the same**.

**Solution:**

(a), (b), (c) share the columns $p\lor q$, $p\oplus q$, $p\land q$:

| $p$ | $q$ | $p\lor q$ | $p\oplus q$ | $p\land q$ | (a) $(p\lor q)\to(p\oplus q)$ | (b) $(p\oplus q)\to(p\land q)$ | (c) $(p\lor q)\oplus(p\land q)$ |
|---|---|---|---|---|---|---|---|
| T | T | T | F | T | **F** | **T** | **F** |
| T | F | T | T | F | **T** | **F** | **T** |
| F | T | T | T | F | **T** | **F** | **T** |
| F | F | F | F | F | **T** | **T** | **F** |

(d) and (f):

| $p$ | $q$ | $\neg p$ | $\neg q$ | $p\leftrightarrow q$ | $\neg p\leftrightarrow q$ | (d) | $p\oplus q$ | $p\oplus\neg q$ | (f) |
|---|---|---|---|---|---|---|---|---|---|
| T | T | F | F | T | F | **T** | F | T | **T** |
| T | F | F | T | F | T | **T** | T | F | **F** |
| F | T | T | F | F | T | **T** | T | F | **F** |
| F | F | T | T | T | F | **T** | F | T | **T** |

(d) is always T (a tautology), because $\neg p\leftrightarrow q$ is always the opposite of $p\leftrightarrow q$.

(e) has three letters, so $2^3=8$ rows:

| $p$ | $q$ | $r$ | $p\leftrightarrow q$ | $\neg p$ | $\neg r$ | $\neg p\leftrightarrow\neg r$ | (e) $(p\leftrightarrow q)\oplus(\neg p\leftrightarrow\neg r)$ |
|---|---|---|---|---|---|---|---|
| T | T | T | T | F | F | T | **F** |
| T | T | F | T | F | T | F | **T** |
| T | F | T | F | F | F | T | **T** |
| T | F | F | F | F | T | F | **F** |
| F | T | T | F | T | F | F | **F** |
| F | T | F | F | T | T | T | **T** |
| F | F | T | T | T | F | F | **T** |
| F | F | F | T | T | T | T | **F** |

Shortcut to check (e): $\neg p\leftrightarrow\neg r\equiv p\leftrightarrow r$, so (e) is **T exactly when $q$ and $r$ differ**.
(e) and (f) are not solved in the model answer. They are solved here.
:::
## 1.2 Applications
::: q 1. Translate long "only if" sentences
(a) You can graduate ($g$) only if you completed your major requirements ($r$), do not owe money ($m$) and have no overdue book ($b$). (b) You can upgrade ($u$) only if you have a 32-bit processor at 1 GHz with 1 GB RAM and 16 GB disk, or a 64-bit processor at 2 GHz with 2 GB RAM and 32 GB disk.
---
**Keywords:** "only if", "and", "or", "not" ("do not owe", "no overdue book").

**How to solve:**

1. Give a letter to each atomic part. Write negative parts with $\neg$ ("do not owe money" = $\neg m$).
2. "$A$ **only if** $B$" is $A\to B$. The part before "only if" is the hypothesis.
3. Build $B$ with $\land$ and $\lor$. Put each "and" group in brackets before joining groups with "or".

**Solution:**

1. (a) $A=g$. $B$ = "completed requirements and not owe money and not have an overdue book" $=r\land\neg m\land\neg b$. Answer: **$g\to(r\land\neg m\land\neg b)$**
2. (b) Letters: $b_{32}$ 32-bit processor, $g_1$ at least 1 GHz, $r_1$ at least 1 GB RAM, $h_{16}$ at least 16 GB disk, and $b_{64}$, $g_2$, $r_2$, $h_{32}$ for the second option. Group 1: $b_{32}\land g_1\land r_1\land h_{16}$. Group 2: $b_{64}\land g_2\land r_2\land h_{32}$. The groups are joined by "or". Answer: **$u\to\big((b_{32}\land g_1\land r_1\land h_{16})\lor(b_{64}\land g_2\land r_2\land h_{32})\big)$**
:::
::: q 2. System specifications
$p$: valid password, $q$: access granted, $r$: subscription paid. (a) Paid, but no valid password. (b) Access is granted whenever the user has paid and enters a valid password. (c) Access is denied if the user has not paid.
---
**Keywords:** "but", "whenever", "if", "denied" (= not granted).

**How to solve:**

1. Match each phrase to a letter. Negative words ("no valid", "denied", "not paid") give $\neg$.
2. "but" = $\land$. "$B$ whenever $A$" = $A\to B$. "$B$ if $A$" = $A\to B$.
3. Put the condition on the left of the arrow and the result on the right.

**Solution:**

1. (a) "paid" $=r$, "but" $=\land$, "no valid password" $=\neg p$. **$r\land\neg p$**
2. (b) Result: access granted $q$. Condition (after "whenever"): paid and valid password, $r\land p$. **$(r\land p)\to q$**
3. (c) Result: access denied $\neg q$. Condition (after "if"): not paid, $\neg r$. **$\neg r\to\neg q$**
:::
::: q 3. Are the router specifications consistent?
The router sends packets to the edge only if it supports the new address space. For that support, the latest software must be installed. The router can send packets if the latest software is installed. The router does not support the new address space.
---
**Keywords:** "consistent", "specifications", "only if", "must", "if".

**How to solve:**

1. Give a letter to each atomic statement.
2. Translate every specification into logic.
3. Start from the facts that are single letters (like $\neg n$). They fix a value.
4. Push these values through the arrows. If $a\to b$ must be true and $b$ is F, then $a$ must be F.
5. Check every specification with the values found. If all are T at the same time, the list is **consistent**. If some specification must be F whatever you choose, it is **not consistent**.

**Solution:**

1. Letters: $s$ the router sends packets to the edge, $n$ it supports the new address space, $l$ the latest software is installed.
2. "sends only if supports": $s\to n$. "for support, latest software must be installed": $n\to l$. "can send if latest software installed": $l\to s$. Last one: $\neg n$.
3. $\neg n$ must be T, so $n=F$.
4. $s\to n$ with $n=F$: to keep it true, $s=F$. Then $l\to s$ with $s=F$: to keep it true, $l=F$.
5. Check with $s=n=l=F$: $s\to n$ is $F\to F=T$. $n\to l$ is $F\to F=T$. $l\to s$ is $F\to F=T$. $\neg n=T$. All four are true, so the specifications are **consistent** (with $s=n=l=$ F).
:::
::: q 4 and 5. Logic circuits
4: Find the output of (a) $p$ AND ($q$ OR NOT $r$), then NOT. (b) (NOT $p$ AND NOT $q$) OR ($p$ AND $r$). 5: Build a circuit for $(p\land\neg r)\lor(\neg q\land r)$.
---
**Keywords:** "output of the circuit", "build a circuit", gates: inverter (NOT), AND, OR.

**How to solve:**

1. Reading a circuit: follow the wires from the inputs to the output. Write what each gate produces (inverter gives $\neg$, AND gives $\land$, OR gives $\lor$). The last gate gives the output expression.
2. To find output values, make a truth table with one column per gate.
3. Building a circuit: split the expression at its main connective. Build a small circuit for each piece (inverters first, then AND gates), then join the pieces with the last gate.

**Solution:**

4. Output expressions: (a) **$\neg\big(p\land(q\lor\neg r)\big)$**. (b) **$(\neg p\land\neg q)\lor(p\land r)$**. Truth table, one column per gate:

| $p$ | $q$ | $r$ | $\neg r$ | $q\lor\neg r$ | $p\land(q\lor\neg r)$ | (a) | $\neg p$ | $\neg q$ | $\neg p\land\neg q$ | $p\land r$ | (b) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T | T | T | F | T | T | **F** | F | F | F | T | **T** |
| T | T | F | T | T | T | **F** | F | F | F | F | **F** |
| T | F | T | F | F | F | **T** | F | T | F | T | **T** |
| T | F | F | T | T | T | **F** | F | T | F | F | **F** |
| F | T | T | F | T | F | **T** | T | F | F | F | **F** |
| F | T | F | T | T | F | **T** | T | F | F | F | **F** |
| F | F | T | F | F | F | **T** | T | T | T | F | **T** |
| F | F | F | T | T | F | **T** | T | T | T | F | **T** |

5. Main connective of $(p\land\neg r)\lor(\neg q\land r)$ is $\lor$.
   - Piece 1, $p\land\neg r$: an inverter on $r$, then an AND gate with inputs $p$ and $\neg r$.
   - Piece 2, $\neg q\land r$: an inverter on $q$, then an AND gate with inputs $\neg q$ and $r$.
   - Join: one OR gate with the two AND outputs. **Total: 2 inverters, 2 AND gates, 1 OR gate.**

!fig circuit5 | Question 5.
:::

=== prac2 | sheets | Practice sheet: fault diagnosis | Eight systems, one method | Practice Sheet 2, Lecture 1
::: rule The method, every time
**1.** Name variables. **2.** Rules → implications. **3.** Observations → T or F. **4.** Fire each rule: true left side forces a true right side. **5.** Find the rule that is **broken** by the observations. **6.** The suspect is the assumption inside that rule (a component that "is ok"), or the part the rule describes.
:::
| # | System | Broken rule | Diagnosis | Check first |
|---|---|---|---|---|
| 1 | breaker, 3 switches, 2 bulbs | power reaches both bulbs, both dark | **both bulbs faulty** | the two bulbs (then confirm W3 and W1 have power) |
| 2 | temperature, humidity, pressure sensors with alarm | all normal → alarm off, but it is on | CPU logic or the alarm circuit | reset the alarm, then test the CPU logic |
| 3 | home security: motion, doors, alarm, camera | no motion, but alarm is on | alarm control logic, or a door sensor that triggers it | alarm logic |
| 4 | router, 3 switches, 4 computers | S2 connected → C3 online, but C3 is offline | **switch S2** (or the cable to C3) | S2 status |
| 5 | irrigation: 3 moisture sensors, 3 valves, controller | M1 dry and allowed hours → V1 open, but it is closed | **controller** (then the wire to V1, then V1) | controller |
| 6 | traffic lights | cars at VS1, no pedestrians → TL1 green, but both are red | **controller** (it failed safe) | controller |
| 7 | water tank and pump | pump on → level rises, but it does not | **pump** or the water supply (leak, blockage) | water source, then pump |
| 8 | heating and cooling | heater on → temperature rises, but it does not | **heating unit** or heat loss | heating unit |

Every row is solved step by step in the boxes below. Problems 1, 3 and 5 are written out in full on the sheet. For the other rows only the rule and the observation from the table are used.

::: q Problem 1 in full: the model for the exam
Rules: breaker on → wire W3 has power. S1 up and S2 up → W1 has power. W1 power and S3 up → bulb B1 has power. B1 power and B1 ok → B1 lit. W3 power and B2 ok → B2 lit. Observed: breaker on, all switches up, both bulbs dark.
---
**Keywords:** "diagnose", "fault", "rules", "observed", "lit / dark", "ok". This is consistency-based diagnosis (Lecture 1, knowledge base + observations).

**How to solve:**

1. Name a variable for every switch position, every wire's power, every light, and every "ok" assumption (the assumables).
2. Write each rule as an implication: (conditions $\land$ ok) $\to$ result. This is the knowledge base (KB).
3. Write the observations as T or F.
4. Fire the rules forward: when every condition on the left is T, the right side must be T.
5. Find the rules whose result is observed F. Their left side must be F. The only parts that can be F are the "ok" assumptions. Set them to F.
6. The diagnosis is the **smallest set of "ok" assumptions that must be false**. Say which component to check first.

**Solution:**

1. Variables: $CB$ breaker on. $S1,S2,S3$ switch up. $W1,W3$ wire has power. $P1$ bulb B1 has power. $L1,L2$ bulb lit. $O1,O2$ bulb ok (the assumables).
2. KB: $CB\to W3$. $(S1\land S2)\to W1$. $(W1\land S3)\to P1$. $(P1\land O1)\to L1$. $(W3\land O2)\to L2$.
3. Observations: $CB=T$, $S1=S2=S3=T$, $L1=F$, $L2=F$.
4. Fire: $CB=T$ gives $W3=T$. $S1\land S2=T$ gives $W1=T$. $W1\land S3=T$ gives $P1=T$.
5. Rule 4: $(P1\land O1)\to L1$ with $L1=F$. The left side must be F. $P1=T$, so $O1=F$.
6. Rule 5: $(W3\land O2)\to L2$ with $L2=F$. The left side must be F. $W3=T$, so $O2=F$.
7. Both $O1$ and $O2$ are forced to F. No smaller set works. **Diagnosis: both bulbs are faulty.** Check the two bulbs first, then confirm that W3 and W1 really have power.
:::
::: q Problem 2: sensors with an alarm
System: temperature, humidity and pressure sensors feed an alarm. Rule: all readings normal → alarm off. Observed: all readings normal, alarm on.
---
**Keywords:** "all normal → alarm off", "observed ... on": a rule whose result is contradicted.

**How to solve:**

1. Name variables for the readings, the alarm and the assumed-ok parts.
2. Write the rule as (conditions $\land$ ok) $\to$ result.
3. Put in the observations.
4. Find the rule with a T left side and an F result. It is broken.
5. The suspect is the "ok" part inside that rule.

**Solution:**

1. Variables: $T_n,H_n,P_n$ temperature, humidity, pressure normal. $A$ alarm on. $ok_L$ the CPU logic and alarm circuit work.
2. Rule: $(T_n\land H_n\land P_n\land ok_L)\to\neg A$.
3. Observed: $T_n=H_n=P_n=T$, $A=T$, so $\neg A=F$.
4. The result $\neg A$ is F, so the left side must be F. The three readings are T, so $ok_L=F$.
5. **Diagnosis: the CPU logic or the alarm circuit is faulty.** Check first: reset the alarm, then test the CPU logic.
:::
::: q Problem 3 in full: home security (also the Fall 2025 midterm)
(1) Any motion → alarm on. (2) Both doors closed → alarm off. (3) Door 1 open and any motion → camera on. (4) Alarm off → camera off. Observed: no motion, D1 open, D2 closed, alarm on, camera off. Represent, analyse, and say if several failures are possible.
---
**Keywords:** "represent" (write the rules in logic), "analyse" (test each rule), "several failures possible".

**How to solve:**

1. Name variables and write each rule as an implication.
2. Put in the observed values.
3. Evaluate every rule with those values ($F\to$ anything is T).
4. If a rule is false, it is broken. If none is false, ask whether any rule **explains** each observation.
5. List every component or assumption whose failure would explain what is unexplained. More than one item means several failures are possible.

**Solution:**

1. Variables: $M_1,M_2$ motion detected. $D_1,D_2$ door open. $A$ alarm on. $C$ camera on. Rules: (1) $(M_1\lor M_2)\to A$. (2) $(\neg D_1\land\neg D_2)\to\neg A$. (3) $(D_1\land(M_1\lor M_2))\to C$. (4) $\neg A\to\neg C$ (contrapositive: $C\to A$).
2. Observed: $M_1=M_2=F$, $D_1=T$, $D_2=F$, $A=T$, $C=F$.
3. Rule 1: $M_1\lor M_2=F$, so $F\to T=T$. Nothing forces the alarm on.
4. Rule 2: $\neg D_1\land\neg D_2=F\land T=F$, so $F\to F=T$. Door 1 is open, so the alarm is not forced off.
5. Rule 3: $D_1\land(M_1\lor M_2)=T\land F=F$, so $F\to F=T$. Camera off is correct.
6. Rule 4: $\neg A=F$, so $F\to T=T$.
7. All four rules are true: **no rule is strictly violated (the KB is consistent), but nothing explains why the alarm is on.** The only rule that turns the alarm on needs motion, and there is none.
8. **Yes, several failures fit:** a motion detector missed a movement, the alarm control logic is faulty, the door sensor is wired to trigger the alarm, or an earlier event was not reset. Check the alarm logic first.
:::
::: q Problem 4: router network
System: a router, 3 switches and 4 computers. Rule: switch S2 connected → computer C3 online. Observed: S2 connected, C3 offline.
---
**Keywords:** "connected → online", "observed offline": a broken implication.

**How to solve:**

1. Name variables for the connection, the computer state and the assumed-ok parts on the path.
2. Write the rule as (conditions $\land$ ok) $\to$ result.
3. Put in the observations and find the broken rule.
4. The "ok" parts in that rule are the suspects. Each one alone is a minimal diagnosis.

**Solution:**

1. Variables: $S_2$ switch S2 connected. $C_3$ computer C3 online. $ok_{S2}$ switch S2 works. $ok_{c}$ the cable from S2 to C3 works.
2. Rule: $(S_2\land ok_{S2}\land ok_c)\to C_3$.
3. Observed: $S_2=T$, $C_3=F$. The result is F, so the left side must be F. $S_2=T$, so $ok_{S2}\land ok_c=F$: at least one of them is F.
4. Minimal diagnoses: $\{ok_{S2}=F\}$ or $\{ok_c=F\}$. **Diagnosis: switch S2 is faulty (or the cable to C3).** Check the S2 status first.
:::
::: q Problem 5 in full: irrigation
Dry soil at sensor $i$, permitted hours and a working controller → valve $i$ opens. Observed: M1 dry, M2 and M3 not dry, permitted hours, all valves closed.
---
**Keywords:** "dry soil", "permitted hours", "working controller", "valve opens", "observed closed".

**How to solve:**

1. Name variables, one per sensor, valve, the time window and the controller.
2. Write the rule for each valve $i$.
3. Put in the observations.
4. For each valve, check whether its rule is broken.
5. In a broken rule, the condition that is not observed (the "working" part) must be F.

**Solution:**

1. Variables: $M_i$ soil dry at sensor $i$. $T$ permitted hours. $C$ controller working. $V_i$ valve $i$ open.
2. Rules: $(M_i\land T\land C)\to V_i$ for $i=1,2,3$. Also, for a dry-only system, $(\neg M_i\land C)\to\neg V_i$.
3. Observed: $M_1=T$, $M_2=M_3=F$, $T=T$, $V_1=V_2=V_3=F$.
4. Valve 1: $V_1=F$, so $M_1\land T\land C$ must be F. $M_1=T$ and $T=T$, so **$C=F$: the controller is not working.**
5. Valves 2 and 3: $M_2=M_3=F$, so their open rule has an F left side. Closed is correct.
6. Check order: controller, then the connection to V1, then valve V1, then sensor M1.
:::
::: q Problem 6: traffic lights
System: traffic lights with a vehicle sensor VS1, run by a controller. Rule: cars at VS1 and no pedestrians → TL1 green. Observed: cars at VS1, no pedestrians, both lights red.
---
**Keywords:** "cars at VS1, no pedestrians → green", "observed red".

**How to solve:**

1. Name variables for the inputs, the light and the controller.
2. Write the rule as (conditions $\land$ ok) $\to$ result.
3. Put in the observations and find the broken rule.
4. The "ok" part inside it is the suspect.

**Solution:**

1. Variables: $V_1$ cars at VS1. $P$ pedestrian request. $G_1$ TL1 green. $ok_C$ controller works.
2. Rule: $(V_1\land\neg P\land ok_C)\to G_1$.
3. Observed: $V_1=T$, $P=F$ (so $\neg P=T$), $G_1=F$ (TL1 is red).
4. The result is F, so the left side is F. $V_1\land\neg P=T$, so $ok_C=F$.
5. **Diagnosis: the controller.** Both lights red is the safe state, so the controller failed safe. Check the controller first.
:::
::: q Problem 7: water tank and pump
System: a water tank filled by a pump. Rule: pump on → water level rises. Observed: pump on, level does not rise.
---
**Keywords:** "pump on → level rises", "observed does not rise".

**How to solve:**

1. Name variables for the pump state, the level and the assumed-ok parts (pump, water supply).
2. Write the rule as (conditions $\land$ ok) $\to$ result.
3. Put in the observations and find the broken rule.
4. Each "ok" part in it is a possible fault. Check the easiest first.

**Solution:**

1. Variables: $P$ pump on. $R$ level rises. $ok_P$ pump works. $ok_W$ water supply fine (no leak, no blockage).
2. Rule: $(P\land ok_P\land ok_W)\to R$.
3. Observed: $P=T$, $R=F$. So $P\land ok_P\land ok_W=F$, and with $P=T$, $ok_P\land ok_W=F$.
4. **Diagnosis: the pump, or the water supply (leak or blockage).** Check the water source first, then the pump.
:::
::: q Problem 8: heating and cooling
System: a heating and cooling system. Rule: heater on → temperature rises. Observed: heater on, temperature does not rise.
---
**Keywords:** "heater on → temperature rises", "observed does not rise".

**How to solve:**

1. Name variables for the heater state, the temperature and the assumed-ok parts.
2. Write the rule as (conditions $\land$ ok) $\to$ result.
3. Put in the observations and find the broken rule.
4. Each "ok" part in it is a possible fault.

**Solution:**

1. Variables: $H$ heater on. $R$ temperature rises. $ok_H$ heating unit works. $ok_I$ no heat loss.
2. Rule: $(H\land ok_H\land ok_I)\to R$.
3. Observed: $H=T$, $R=F$. So $ok_H\land ok_I=F$.
4. **Diagnosis: the heating unit is faulty, or heat is being lost.** Check the heating unit first.
:::

=== sheet2 | sheets | Sheet 2 | Equivalences, proofs and induction, solved | Sheet 2 (Fall 2026)
## 1.3 Equivalences
::: q 1. Negate with De Morgan
(a) Jan is rich and happy. (b) Carlos will bicycle or run tomorrow. (c) Mei walks or takes the bus. (d) Ibrahim is smart and hard working.
---
**Keywords:** "De Morgan", "negation", a sentence joined by **and** or **or**.

**How to solve:**

1. Split the sentence into $p$ and $q$ and find the connective ($\land$ or $\lor$).
2. Use De Morgan: $\neg(p\land q)\equiv\neg p\lor\neg q$ and $\neg(p\lor q)\equiv\neg p\land\neg q$.
3. Negate each part, and **flip** "and" to "or" (or "or" to "and").
4. Write the result back in English.

**Solution:**

1. (a) $p$: Jan is rich, $q$: Jan is happy. $\neg(p\land q)\equiv\neg p\lor\neg q$: **Jan is not rich, or Jan is not happy.**
2. (b) $p$: Carlos will bicycle tomorrow, $q$: Carlos will run tomorrow. $\neg(p\lor q)\equiv\neg p\land\neg q$: **Carlos will not bicycle tomorrow, and Carlos will not run tomorrow.**
3. (c) $p$: Mei walks, $q$: Mei takes the bus. $\neg(p\lor q)\equiv\neg p\land\neg q$: **Mei does not walk, and Mei does not take the bus.**
4. (d) $p$: Ibrahim is smart, $q$: Ibrahim is hard working. $\neg(p\land q)\equiv\neg p\lor\neg q$: **Ibrahim is not smart, or Ibrahim is not hard working.**
:::
::: q 2. Remove the arrows
(a) $p\to\neg q$ (b) $(p\to q)\to r$ (c) $(\neg q\to p)\to(p\to\neg q)$
---
**Keywords:** "remove the arrows" / "write without $\to$": use only $\neg,\land,\lor$.

**How to solve:**

1. Replace every arrow with $a\to b\equiv\neg a\lor b$. Start from the inner arrows.
2. Push each $\neg$ inside a bracket with De Morgan.
3. Remove $\neg\neg$ with the double negation law.
4. Simplify with commutative, associative and absorption laws. Name the law on every line.

**Solution:**

(a)

1. $p\to\neg q\equiv\neg p\lor\neg q$ (conditional law $a\to b\equiv\neg a\lor b$). **Answer: $\neg p\lor\neg q$**

(b)

1. $(p\to q)\to r\equiv\neg(p\to q)\lor r$ (conditional law on the outer arrow)
2. $\equiv\neg(\neg p\lor q)\lor r$ (conditional law on the inner arrow)
3. $\equiv(\neg\neg p\land\neg q)\lor r$ (second De Morgan law)
4. $\equiv(p\land\neg q)\lor r$ (double negation). **Answer: $(p\land\neg q)\lor r$**

(c)

1. $(\neg q\to p)\to(p\to\neg q)\equiv(\neg\neg q\lor p)\to(\neg p\lor\neg q)$ (conditional law on both inner arrows)
2. $\equiv(q\lor p)\to(\neg p\lor\neg q)$ (double negation)
3. $\equiv\neg(q\lor p)\lor(\neg p\lor\neg q)$ (conditional law on the main arrow)
4. $\equiv(\neg q\land\neg p)\lor\neg p\lor\neg q$ (second De Morgan law, associative law)
5. $\equiv\big[\neg p\lor(\neg p\land\neg q)\big]\lor\neg q$ (commutative and associative laws)
6. $\equiv\neg p\lor\neg q$ (absorption law $a\lor(a\land b)\equiv a$). **Answer: $\neg p\lor\neg q$**
:::
::: q 3. Show each is a tautology
(a) $[\neg p\land(p\lor q)]\to q$ (b) $p\to(p\lor q)$ (c) $\neg p\to(p\to q)$ (d) $(p\land q)\to(p\to q)$ (e) $\neg(p\to q)\to p$ (f) $\neg(p\to q)\to\neg q$
---
**Keywords:** "show it is a tautology" (always true). Two allowed ways: a truth table, or a chain of laws ending in **T**.

**How to solve:**

1. Truth table way: write all rows, add one column per sub-expression, and show the last column is **all T**.
2. Laws way: remove the main arrow with $a\to b\equiv\neg a\lor b$.
3. Push negations in (De Morgan, double negation).
4. Use commutative and associative laws to bring a letter next to its negation, $x\lor\neg x\equiv T$ (negation law).
5. Finish with the domination law $x\lor T\equiv T$.

**Solution:**

Truth tables for (a), (b), (c):

| $p$ | $q$ | $\neg p$ | $p\lor q$ | $\neg p\land(p\lor q)$ | (a) | (b) $p\to(p\lor q)$ | $p\to q$ | (c) $\neg p\to(p\to q)$ |
|---|---|---|---|---|---|---|---|---|
| T | T | F | T | F | **T** | **T** | T | **T** |
| T | F | F | T | F | **T** | **T** | F | **T** |
| F | T | T | T | T | **T** | **T** | T | **T** |
| F | F | T | F | F | **T** | **T** | T | **T** |

Truth tables for (d), (e), (f):

| $p$ | $q$ | $\neg q$ | $p\land q$ | $p\to q$ | $\neg(p\to q)$ | (d) $(p\land q)\to(p\to q)$ | (e) $\neg(p\to q)\to p$ | (f) $\neg(p\to q)\to\neg q$ |
|---|---|---|---|---|---|---|---|---|
| T | T | F | T | T | F | **T** | **T** | **T** |
| T | F | T | F | F | T | **T** | **T** | **T** |
| F | T | F | F | T | F | **T** | **T** | **T** |
| F | F | T | F | T | F | **T** | **T** | **T** |

Every final column is all T, so **all six are tautologies**. The same results by laws:

(a)

1. $[\neg p\land(p\lor q)]\to q\equiv\neg[\neg p\land(p\lor q)]\lor q$ (conditional law)
2. $\equiv[\neg\neg p\lor\neg(p\lor q)]\lor q$ (first De Morgan law)
3. $\equiv[p\lor(\neg p\land\neg q)]\lor q$ (double negation, second De Morgan law)
4. $\equiv[(p\lor\neg p)\land(p\lor\neg q)]\lor q$ (distributive law)
5. $\equiv[T\land(p\lor\neg q)]\lor q$ (negation law)
6. $\equiv(p\lor\neg q)\lor q$ (identity law)
7. $\equiv p\lor(\neg q\lor q)$ (associative law)
8. $\equiv p\lor T\equiv$ **T** (negation law, domination law)

(b)

1. $p\to(p\lor q)\equiv\neg p\lor(p\lor q)$ (conditional law)
2. $\equiv(\neg p\lor p)\lor q$ (associative law)
3. $\equiv T\lor q\equiv$ **T** (negation law, domination law)

(c)

1. $\neg p\to(p\to q)\equiv\neg\neg p\lor(\neg p\lor q)$ (conditional law, twice)
2. $\equiv p\lor(\neg p\lor q)$ (double negation)
3. $\equiv(p\lor\neg p)\lor q$ (associative law)
4. $\equiv T\lor q\equiv$ **T** (negation law, domination law)

(d)

1. $(p\land q)\to(p\to q)\equiv\neg(p\land q)\lor(\neg p\lor q)$ (conditional law, twice)
2. $\equiv(\neg p\lor\neg q)\lor(\neg p\lor q)$ (first De Morgan law)
3. $\equiv(\neg p\lor\neg p)\lor(\neg q\lor q)$ (associative and commutative laws)
4. $\equiv\neg p\lor T\equiv$ **T** (idempotent and negation laws, domination law)

(e)

1. $\neg(p\to q)\to p\equiv\neg\neg(p\to q)\lor p$ (conditional law)
2. $\equiv(\neg p\lor q)\lor p$ (double negation, conditional law)
3. $\equiv(\neg p\lor p)\lor q$ (commutative and associative laws)
4. $\equiv T\lor q\equiv$ **T** (negation law, domination law)

(f)

1. $\neg(p\to q)\to\neg q\equiv\neg\neg(p\to q)\lor\neg q$ (conditional law)
2. $\equiv(\neg p\lor q)\lor\neg q$ (double negation, conditional law)
3. $\equiv\neg p\lor(q\lor\neg q)$ (associative law)
4. $\equiv\neg p\lor T\equiv$ **T** (negation law, domination law)
:::
::: q 4 and 5. Equivalent or not
4: Show $\neg(p\leftrightarrow q)\equiv p\leftrightarrow\neg q$. 5: Show $(p\to q)\to r$ and $p\to(q\to r)$ are **not** equivalent.
---
**Keywords:** "show $\equiv$" (prove equivalent), "show **not** equivalent".

**How to solve:**

1. To prove $A\equiv B$: either a truth table where the two columns agree in **every** row, or a chain of laws that turns both sides into the same formula.
2. For $\leftrightarrow$ use Table 8: $a\leftrightarrow b\equiv(a\land b)\lor(\neg a\land\neg b)$.
3. To prove $A\not\equiv B$: **one row** where the two values differ is enough (a counterexample). Look for a row where one side is $T\to F$.
4. State the conclusion in words.

**Solution:**

**Question 4, by laws.** Left side:

1. $\neg(p\leftrightarrow q)\equiv\neg[(p\land q)\lor(\neg p\land\neg q)]$ (Table 8)
2. $\equiv\neg(p\land q)\land\neg(\neg p\land\neg q)$ (second De Morgan law)
3. $\equiv(\neg p\lor\neg q)\land(\neg\neg p\lor\neg\neg q)$ (first De Morgan law, twice)
4. $\equiv(\neg p\lor\neg q)\land(p\lor q)$ (double negation)

Right side:

1. $p\leftrightarrow\neg q\equiv(p\land\neg q)\lor(\neg p\land\neg\neg q)$ (Table 8 with $\neg q$ in place of $q$)
2. $\equiv(p\land\neg q)\lor(\neg p\land q)$ (double negation)
3. $\equiv[(p\land\neg q)\lor\neg p]\land[(p\land\neg q)\lor q]$ (distributive law)
4. $\equiv[(p\lor\neg p)\land(\neg q\lor\neg p)]\land[(p\lor q)\land(\neg q\lor q)]$ (distributive and commutative laws)
5. $\equiv[T\land(\neg q\lor\neg p)]\land[(p\lor q)\land T]$ (negation law)
6. $\equiv(\neg p\lor\neg q)\land(p\lor q)$ (identity and commutative laws)

Both sides give $(\neg p\lor\neg q)\land(p\lor q)$, so **$\neg(p\leftrightarrow q)\equiv p\leftrightarrow\neg q$**. Truth table check:

| $p$ | $q$ | $p\leftrightarrow q$ | $\neg(p\leftrightarrow q)$ | $\neg q$ | $p\leftrightarrow\neg q$ |
|---|---|---|---|---|---|
| T | T | T | **F** | F | **F** |
| T | F | F | **T** | T | **T** |
| F | T | F | **T** | F | **T** |
| F | F | T | **F** | T | **F** |

The two bold columns are the same in every row.

**Question 5.** One row is enough. Take $p=F,\ q=F,\ r=F$:

1. $(p\to q)\to r=(F\to F)\to F=T\to F=$ **F**
2. $p\to(q\to r)=F\to(F\to F)=F\to T=$ **T**
3. The values differ, so the two are **not equivalent**.

Full table (the rows marked ✗ differ):

| $p$ | $q$ | $r$ | $p\to q$ | $(p\to q)\to r$ | $q\to r$ | $p\to(q\to r)$ | |
|---|---|---|---|---|---|---|---|
| T | T | T | T | T | T | T | |
| T | T | F | T | F | F | F | |
| T | F | T | F | T | T | T | |
| T | F | F | F | T | T | T | |
| F | T | T | T | T | T | T | |
| F | T | F | T | F | F | T | ✗ |
| F | F | T | T | T | T | T | |
| F | F | F | T | F | T | T | ✗ |
:::
## 1.4 Proofs
::: q 1. Contraposition with "or"
If $x+y\ge2$ then $x\ge1$ or $y\ge1$.
---
**Keywords:** "if ... then ... **or** ...". A conclusion with "or" is hard to prove directly, so use **contraposition**.

**How to solve:**

1. Write the statement as $p\to q$.
2. Form the contrapositive $\neg q\to\neg p$. Negate "or" with De Morgan: it becomes "and".
3. Assume $\neg q$ and prove $\neg p$ directly with algebra.
4. Conclude: the contrapositive is true, so the original statement is true.

**Solution:**

1. $p$: $x+y\ge2$. $q$: $x\ge1$ or $y\ge1$.
2. $\neg q=\neg(x\ge1\lor y\ge1)\equiv x<1\land y<1$ (De Morgan). $\neg p$: $x+y<2$.
3. Contrapositive: **if $x<1$ and $y<1$, then $x+y<2$.**
4. Assume $x<1$ and $y<1$. Add the two inequalities: $x+y<1+1=2$. So $x+y<2$.
5. The contrapositive is proved, so **if $x+y\ge2$ then $x\ge1$ or $y\ge1$**. ∎
:::
::: q 2. If $n^3+5$ is odd then $n$ is even
(a) contraposition (b) contradiction
---
**Keywords:** "contraposition", "contradiction", "odd", "even".

**How to solve:**

1. Use the definitions: even means $n=2k$, odd means $n=2k+1$ for an integer $k$.
2. Contraposition: assume **not conclusion** ($n$ odd), prove **not hypothesis** ($n^3+5$ even).
3. Contradiction: assume the **hypothesis and not the conclusion** together ($n^3+5$ odd and $n$ odd). Show this gives a statement and its negation.
4. Expand, then factor out 2 to show "even", or write $2(\dots)+1$ to show "odd".

**Solution:**

(a) Contraposition. Prove: if $n$ is odd, then $n^3+5$ is even.

1. Assume $n$ is odd: $n=2k+1$.
2. $n^3=(2k+1)^3=8k^3+12k^2+6k+1$.
3. $n^3+5=8k^3+12k^2+6k+6=2(4k^3+6k^2+3k+3)$.
4. This is $2\times$ an integer, so $n^3+5$ is **even**. The contrapositive holds, so **if $n^3+5$ is odd then $n$ is even**. ∎

(b) Contradiction.

1. Suppose $n^3+5$ is odd **and** $n$ is odd ($n=2k+1$).
2. As in (a), $n^3+5=2(4k^3+6k^2+3k+3)$, so $n^3+5$ is even.
3. $n^3+5$ is both odd and even: a **contradiction**. So the assumption is false, and $n$ must be even. ∎
:::
::: q 3. If $3n+2$ is even then $n$ is even
(a) contraposition (b) contradiction
---
**Keywords:** "contraposition", "contradiction", "even".

**How to solve:**

1. Even: $n=2k$. Odd: $n=2k+1$.
2. Contraposition: assume $n$ odd, show $3n+2$ odd.
3. Contradiction: assume $3n+2$ even **and** $n$ odd, and reach "odd and even" at once.
4. Write the result as $2(\dots)+1$ (odd) or $2(\dots)$ (even).

**Solution:**

(a) Contraposition. Prove: if $n$ is odd, then $3n+2$ is odd.

1. Assume $n=2k+1$.
2. $3n+2=3(2k+1)+2=6k+5=2(3k+2)+1$.
3. This is $2\times$ an integer $+1$, so $3n+2$ is **odd**. So **if $3n+2$ is even then $n$ is even**. ∎

(b) Contradiction.

1. Suppose $3n+2$ is even **and** $n$ is odd, $n=2k+1$.
2. Then $3n+2=2(3k+2)+1$, which is odd.
3. $3n+2$ is both even and odd: a **contradiction**. So $n$ is even. ∎
:::
::: q 4. $n$ is odd if and only if $5n+6$ is odd
Prove **both** directions.
---
**Keywords:** "if and only if": two proofs, $p\to q$ **and** $q\to p$.

**How to solve:**

1. Split $p\leftrightarrow q$ into $p\to q$ and $q\to p$.
2. Prove $p\to q$ directly: assume $n$ odd, compute $5n+6$.
3. Prove $q\to p$ by contraposition: assume $n$ is **not** odd (even), show $5n+6$ is not odd (even).
4. Say that both directions hold, so the biconditional holds.

**Solution:**

1. (→) Direct. Assume $n$ odd, $n=2k+1$. Then $5n+6=10k+5+6=10k+11=2(5k+5)+1$: **odd** ✓
2. (←) Contraposition: if $n$ is even, then $5n+6$ is even. Assume $n=2k$. Then $5n+6=10k+6=2(5k+3)$: **even** ✓
3. Both directions are proved, so **$n$ is odd if and only if $5n+6$ is odd**. ∎
:::
::: watch Only one direction in the model answer
The model answer shows only the first direction. "If and only if" needs two.
:::
::: q 5. Is this solution right?
$\sqrt{x+3}=3-x$ → square: $x+3=x^2-6x+9$ → $0=x^2-7x+6=(x-1)(x-6)$ → $x=1$ or $x=6$.
---
**Keywords:** "is this solution right", "find the mistake". This is the "Mistakes in proofs" idea from Lecture 2.

**How to solve:**

1. Check every step. Ask: is it a two-way step ($\leftrightarrow$) or only a one-way step ($\to$)?
2. Squaring both sides is one-way: $a=b\to a^2=b^2$, but not back. It can add false roots.
3. Substitute every answer into the **original** equation.
4. Keep only the answers that work, and say which step caused the error.

**Solution:**

1. The algebra is right: $x+3=x^2-6x+9$ gives $x^2-7x+6=0=(x-1)(x-6)$.
2. The squaring step is only one-way, so test both roots.
3. $x=1$: $\sqrt{1+3}=\sqrt4=2$ and $3-1=2$. ✓
4. $x=6$: $\sqrt{6+3}=\sqrt9=3$ but $3-6=-3$. $3\ne-3$ ✗
5. **The solution is not correct: only $x=1$ is a solution.** $x=6$ is a false root added by squaring.
:::
## 5.1 Induction
::: q 1. $1^2+2^2+\dots+n^2=\dfrac{n(n+1)(2n+1)}6$
For $n\ge1$.
---
**Keywords:** "for all $n\ge b$", a sum formula: **mathematical induction**.

**How to solve:**

1. **Basis step:** put $n=b$ (the first value) in both sides and show they are equal.
2. **Inductive hypothesis:** assume $P(k)$ is true for an arbitrary $k\ge b$. Write it out.
3. **What to prove:** write out $P(k+1)$ (replace $n$ by $k+1$ everywhere).
4. **Inductive step:** start from the left side of $P(k+1)$. It is the sum up to $k$ plus the next term. Replace the sum up to $k$ with the hypothesis. Take out the common factor and simplify until you reach the right side of $P(k+1)$.
5. **Conclusion:** by mathematical induction, $P(n)$ is true for all $n\ge b$.

**Solution:**

1. **Basis step** $P(1)$: left side $1^2=1$. Right side $\frac{1\cdot2\cdot3}6=\frac66=1$. Equal ✓
2. **Inductive hypothesis:** assume $1^2+2^2+\dots+k^2=\frac{k(k+1)(2k+1)}6$ for an arbitrary $k\ge1$.
3. **To prove** $P(k+1)$: $1^2+\dots+k^2+(k+1)^2=\frac{(k+1)(k+2)(2k+3)}6$.
4. Left side $=\frac{k(k+1)(2k+1)}6+(k+1)^2$ (inductive hypothesis)
5. $=\frac{(k+1)\big[k(2k+1)+6(k+1)\big]}6$ (common factor $k+1$, common denominator 6)
6. $=\frac{(k+1)(2k^2+k+6k+6)}6=\frac{(k+1)(2k^2+7k+6)}6$
7. $=\frac{(k+1)(k+2)(2k+3)}6$ (factor: $2k^2+7k+6=(k+2)(2k+3)$) ✓ This is the right side of $P(k+1)$. This completes the inductive step.
8. **By mathematical induction, $1^2+2^2+\dots+n^2=\frac{n(n+1)(2n+1)}6$ for all $n\ge1$.** ∎
:::
::: q 2. $1^2+3^2+\dots+(2n+1)^2=\dfrac{(n+1)(2n+1)(2n+3)}3$
For $n\ge0$. **It came in the Fall 2025 final and the Fall 2026 midterm.**
---
**Keywords:** "for $n\ge0$", a sum formula: **mathematical induction** with basis $n=0$.

**How to solve:**

1. **Basis step:** the start is $n=0$, so check $P(0)$. With $n=0$ the sum has one term, $(2\cdot0+1)^2=1$.
2. **Inductive hypothesis:** assume $P(k)$ for an arbitrary $k\ge0$.
3. **Next term:** replace $n$ by $k+1$ in the general term: $(2(k+1)+1)^2=(2k+3)^2$.
4. **Inductive step:** left side of $P(k+1)$ = hypothesis + next term. Take out the common factor $(2k+3)$, expand the bracket, factor it, and reach the right side of $P(k+1)$.
5. **Conclusion** by mathematical induction for all $n\ge0$.

**Solution:**

1. **Basis step** $P(0)$: left side $1^2=1$. Right side $\frac{(0+1)(0+1)(0+3)}3=\frac{1\cdot1\cdot3}3=1$. Equal ✓
2. **Inductive hypothesis:** assume $1^2+3^2+\dots+(2k+1)^2=\frac{(k+1)(2k+1)(2k+3)}3$ for an arbitrary $k\ge0$.
3. **To prove** $P(k+1)$: $1^2+3^2+\dots+(2k+1)^2+(2k+3)^2=\frac{(k+2)(2k+3)(2k+5)}3$. (Right side: $n+1=k+2$, $2n+1=2k+3$, $2n+3=2k+5$.)
4. Left side $=\frac{(k+1)(2k+1)(2k+3)}3+(2k+3)^2$ (inductive hypothesis)
5. $=\frac{(2k+3)\big[(k+1)(2k+1)+3(2k+3)\big]}3$ (common factor $2k+3$, common denominator 3)
6. $=\frac{(2k+3)\big[2k^2+3k+1+6k+9\big]}3=\frac{(2k+3)(2k^2+9k+10)}3$
7. $=\frac{(2k+3)(k+2)(2k+5)}3$ (factor: $2k^2+9k+10=(k+2)(2k+5)$) ✓ This is the right side of $P(k+1)$. This completes the inductive step.
8. **By mathematical induction, the formula holds for all $n\ge0$.** ∎
:::
::: q 3. $5$ divides $n^5-n$
For $n\ge0$.
---
**Keywords:** "divides", "divisible by", "for $n\ge0$": induction for a divisibility result (like the $n^3-n$ example on the slides).

**How to solve:**

1. **Basis step:** check the first value is a multiple of 5.
2. **Inductive hypothesis:** assume $5\mid k^5-k$ for an arbitrary $k\ge0$.
3. **Inductive step:** expand $(k+1)^5-(k+1)$ with the binomial expansion.
4. Regroup it as $(k^5-k)$ + (a multiple of 5). The first part is divisible by 5 by the hypothesis, the second because it is $5\times$ an integer. A sum of two multiples of 5 is a multiple of 5.
5. **Conclusion** by mathematical induction.

**Solution:**

1. **Basis step** $P(0)$: $0^5-0=0=5\cdot0$, divisible by 5 ✓
2. **Inductive hypothesis:** assume $5$ divides $k^5-k$ for an arbitrary $k\ge0$.
3. **To prove** $P(k+1)$: $5$ divides $(k+1)^5-(k+1)$.
4. $(k+1)^5=k^5+5k^4+10k^3+10k^2+5k+1$ (binomial expansion, coefficients 1, 5, 10, 10, 5, 1)
5. $(k+1)^5-(k+1)=k^5+5k^4+10k^3+10k^2+5k+1-k-1=k^5+5k^4+10k^3+10k^2+4k$
6. $=(k^5-k)+(5k^4+10k^3+10k^2+5k)=(k^5-k)+5(k^4+2k^3+2k^2+k)$ (regroup)
7. $k^5-k$ is divisible by 5 (inductive hypothesis), and $5(k^4+2k^3+2k^2+k)$ is divisible by 5. Their sum is divisible by 5 ✓ This completes the inductive step.
8. **By mathematical induction, 5 divides $n^5-n$ for all $n\ge0$.** ∎
:::

=== sheet3 | sheets | Sheet 3 and its practice sheet | Sets and relations, solved | Sheet 3, Practice Sheet 1 (Lecture 3)
::: q 1. List the members
(a) $\{x\in\mathbb R\mid x^2=1\}$ (b) positive integers less than 12 (c) squares of an integer, below 100 (d) $\{x\in\mathbb Z\mid x^2=2\}$
---
**Keywords:** "list the members", set-builder notation $\{x\in\dots\mid\dots\}$. This means: turn the rule into the roster method.

**How to solve:**
1. Read the part before the bar: where does $x$ come from ($\mathbb R$, $\mathbb Z$, $\mathbb Z^+$)?
2. Read the part after the bar: the condition $x$ must satisfy.
3. Solve the condition and get every candidate.
4. Keep only the candidates that are inside the set from step 1.
5. Write each one once, inside braces. If nothing is left, the answer is $\varnothing$.

**Solution:**

(a) $x^2=1$ gives $x=1$ or $x=-1$. Both are real numbers, so both stay. **$\{-1,1\}$**

(b) Positive integers start at 1. "Less than 12" stops at 11. **$\{1,2,3,4,5,6,7,8,9,10,11\}$**

(c) Square the integers $0,\pm1,\pm2,\dots$: $0^2=0,\ 1^2=1,\ 2^2=4,\ 3^2=9,\ 4^2=16,\ 5^2=25,\ 6^2=36,\ 7^2=49,\ 8^2=64,\ 9^2=81$. Next is $10^2=100$, which is not below 100, so stop. A negative integer gives the same square, and a set lists each element once. **$\{0,1,4,9,16,25,36,49,64,81\}$**

(d) $x^2=2$ gives $x=\sqrt2$ or $x=-\sqrt2$. Neither is an integer, so nothing stays. **$\varnothing$**

(The model answer for (c) also lists 56. That is a typo: 56 is not a square.)
:::
::: q 2. Which intervals contain the number?
Intervals: $(0,5),(0,5],[0,5),[0,5],(1,4],[2,3],(2,3)$.
---
**Keywords:** "interval", round and square brackets.

**How to solve:**
1. Write each interval as an inequality. A square bracket means $\le$ (the end is in). A round bracket means $<$ (the end is out). For example $(1,4]$ is $1<x\le4$.
2. For each number, test it against every interval.
3. Only the end points need care. A number strictly between the ends is always in.
4. Collect the intervals that passed.

**Solution:**

The inequalities are $(0,5): 0<x<5$, $(0,5]: 0<x\le5$, $[0,5): 0\le x<5$, $[0,5]: 0\le x\le5$, $(1,4]: 1<x\le4$, $[2,3]: 2\le x\le3$, $(2,3): 2<x<3$.

| Number | $(0,5)$ | $(0,5]$ | $[0,5)$ | $[0,5]$ | $(1,4]$ | $[2,3]$ | $(2,3)$ |
|---|---|---|---|---|---|---|---|
| 0 | no, $0<0$ false | no | yes | yes | no | no | no |
| 1 | yes | yes | yes | yes | no, $1<1$ false | no | no |
| 2 | yes | yes | yes | yes | yes | yes, $2\le2$ | no, $2<2$ false |
| 3 | yes | yes | yes | yes | yes | yes, $3\le3$ | no, $3<3$ false |
| 4 | yes | yes | yes | yes | yes, $4\le4$ | no | no |
| 5 | no, $5<5$ false | yes | no | yes | no | no | no |

Answers:
- **0** is in $[0,5),[0,5]$
- **1** is in $(0,5),(0,5],[0,5),[0,5]$
- **2** is in $(0,5),(0,5],[0,5),[0,5],(1,4],[2,3]$
- **3** is in $(0,5),(0,5],[0,5),[0,5],(1,4],[2,3]$
- **4** is in $(0,5),(0,5],[0,5),[0,5],(1,4]$
- **5** is in $(0,5],[0,5]$

$(2,3)$ contains none of the numbers: no integer lies strictly between 2 and 3.
:::
::: q 3 and 4. Cardinality and power sets
3: size of $\{a\},\ \{\{a\}\},\ \{a,\{a\}\},\ \{a,\{a\},\{a,\{a\}\}\}$. 4: power set of $\{a\},\ \{a,b\},\ \{\varnothing,\{\varnothing\}\}$.
---
**Keywords:** "size" or $|A|$ means cardinality. "Power set" or $\mathcal P(A)$ means the set of all subsets.

**How to solve (cardinality):**
1. Remove only the outer braces.
2. Split at the commas that are not inside inner braces. Each piece is one element, even if it is itself a set.
3. Drop repeated elements, then count.

**How to solve (power set):**
1. Count the elements: $n$. The answer must have $2^n$ subsets.
2. Write the subsets by size: size 0 ($\varnothing$), size 1, size 2, up to the whole set.
3. Count your list and check it equals $2^n$.

**Solution, question 3:**
- $\{a\}$: one element, $a$. **1**
- $\{\{a\}\}$: one element, the set $\{a\}$. **1**
- $\{a,\{a\}\}$: elements $a$ and $\{a\}$. They are different objects. **2**
- $\{a,\{a\},\{a,\{a\}\}\}$: elements $a$, $\{a\}$ and $\{a,\{a\}\}$. **3**

**Solution, question 4:**

(a) $\{a\}$ has $n=1$, so $2^1=2$ subsets. Size 0: $\varnothing$. Size 1: $\{a\}$. **$\mathcal P=\{\varnothing,\{a\}\}$**

(b) $\{a,b\}$ has $n=2$, so $2^2=4$ subsets. Size 0: $\varnothing$. Size 1: $\{a\},\{b\}$. Size 2: $\{a,b\}$. **$\mathcal P=\{\varnothing,\{a\},\{b\},\{a,b\}\}$**

(c) $\{\varnothing,\{\varnothing\}\}$ has two elements: $x=\varnothing$ and $y=\{\varnothing\}$. So $2^2=4$ subsets. Size 0: $\varnothing$. Size 1: $\{x\}=\{\varnothing\}$ and $\{y\}=\{\{\varnothing\}\}$. Size 2: $\{x,y\}=\{\varnothing,\{\varnothing\}\}$. **$\mathcal P=\{\varnothing,\{\varnothing\},\{\{\varnothing\}\},\{\varnothing,\{\varnothing\}\}\}$**
:::
::: q 5. $A=\{1,2,3,4,5\}$, $B=\{0,3,6\}$
Find $A\cup B,\ A\cap B,\ A-B,\ B-A$.
---
**Keywords:** $\cup$ (in A or B), $\cap$ (in A and B), $-$ (in the first, not in the second).

**How to solve:**
1. $A\cup B$: write all of $A$, then add each element of $B$ that is not there yet.
2. $A\cap B$: go through $A$ one element at a time and keep it only if it is also in $B$.
3. $A-B$: go through $A$ and keep an element only if it is **not** in $B$.
4. $B-A$: same, starting from $B$. It is usually different from $A-B$.
5. Check with $|A\cup B|=|A|+|B|-|A\cap B|$.

**Solution:**

$A\cup B$: start with $1,2,3,4,5$. From $B$: 0 is new, add it. 3 is already there. 6 is new, add it. **$A\cup B=\{0,1,2,3,4,5,6\}$**

$A\cap B$: $1\notin B$, $2\notin B$, $3\in B$ keep, $4\notin B$, $5\notin B$. **$A\cap B=\{3\}$**

$A-B$: $1\notin B$ keep, $2\notin B$ keep, $3\in B$ drop, $4\notin B$ keep, $5\notin B$ keep. **$A-B=\{1,2,4,5\}$**

$B-A$: $0\notin A$ keep, $3\in A$ drop, $6\notin A$ keep. **$B-A=\{0,6\}$**

Check: $|A\cup B|=5+3-1=7$, and $\{0,1,2,3,4,5,6\}$ has 7 elements ✓
:::
::: q 6 and 7. Reflexive? Symmetric?
6, on $\{1,2,3,4\}$: (a) $\{(1,1),(1,2),(2,1),(2,2),(3,3),(4,4)\}$ (b) $\{(2,4),(4,2)\}$ (c) $\{(1,1),(2,2),(3,3),(4,4)\}$ (d) $\{(1,3),(1,4),(2,3),(2,4),(3,1),(3,4)\}$. 7, on the integers: (a) $x\ne y$ (b) $xy\ge1$ (c) $x=y+1$ or $x=y-1$ (d) $x\equiv y\pmod7$ (e) $x$ is a multiple of $y$ (f) both negative or both nonnegative
---
**Keywords:** "reflexive" means every $(a,a)$ is in $R$. "Symmetric" means $(a,b)\in R$ forces $(b,a)\in R$.

**How to solve (a relation given as a list of pairs):**
1. Reflexive: write every element $a$ of the set and look for $(a,a)$. One missing pair is enough to say **not reflexive**.
2. Symmetric: go through the pairs one by one. For each $(a,b)$ look for $(b,a)$. A pair $(a,a)$ is its own reverse. One reverse missing is enough to say **not symmetric**.

**How to solve (a relation given by a rule on the integers):**
1. Reflexive: put $y=x$ in the rule. If it is true for every $x$, say why. If it fails for one $x$, give that $x$.
2. Symmetric: swap $x$ and $y$ in the rule. If the new rule says the same thing, it is symmetric. If not, give two numbers $(x,y)$ that are in $R$ while $(y,x)$ is not.

**Solution, question 6** (the set is $\{1,2,3,4\}$):

(a) Reflexive: $(1,1)$ ✓, $(2,2)$ ✓, $(3,3)$ ✓, $(4,4)$ ✓. Symmetric: $(1,2)\to(2,1)$ ✓, $(2,1)\to(1,2)$ ✓, the four loops are their own reverse. **Reflexive and symmetric.**

(b) Reflexive: $(1,1)$ is missing. Symmetric: $(2,4)\to(4,2)$ ✓, $(4,2)\to(2,4)$ ✓. **Not reflexive, symmetric.**

(c) Reflexive: $(1,1),(2,2),(3,3),(4,4)$ all there ✓. Symmetric: every pair is a loop, its own reverse ✓. **Reflexive and symmetric.**

(d) Reflexive: $(1,1)$ is missing. Symmetric: $(1,3)\to(3,1)$ ✓, $(1,4)\to(4,1)$ ✗, $(2,3)\to(3,2)$ ✗, $(2,4)\to(4,2)$ ✗, $(3,1)\to(1,3)$ ✓, $(3,4)\to(4,3)$ ✗. **Not reflexive, not symmetric.**

**Solution, question 7** (on $\mathbb Z$):

(a) $x\ne y$. Put $y=x$: $x\ne x$ is false, for example $(1,1)\notin R$. Swap: $y\ne x$ says the same as $x\ne y$. **Not reflexive, symmetric.**

(b) $xy\ge1$. Put $y=x$: $x^2\ge1$ fails for $x=0$, since $0\cdot0=0$. Swap: $yx=xy$, so $yx\ge1$ is the same rule. **Not reflexive, symmetric.**

(c) $x=y+1$ or $x=y-1$. Put $y=x$: $x=x+1$ and $x=x-1$ are both false, for example $(1,1)\notin R$. Swap: $y=x+1$ is the same as $x=y-1$, and $y=x-1$ is the same as $x=y+1$, so the rule does not change. Example: $(2,1)$ and $(1,2)$ are both in. **Not reflexive, symmetric.**

(d) $x\equiv y\pmod 7$, which means 7 divides $x-y$. Put $y=x$: $x-x=0=7\cdot0$ ✓ for every $x$. Swap: if $x-y=7k$ then $y-x=7(-k)$ ✓. **Reflexive and symmetric.**

(e) $x$ is a multiple of $y$. Put $y=x$: $x=1\cdot x$ ✓ for every $x$ (also $0=1\cdot0$). Swap: $(6,3)\in R$ because $6=2\cdot3$, but $(3,6)\notin R$ because 3 is not a multiple of 6. **Reflexive, not symmetric.**

(f) Both negative or both nonnegative. Put $y=x$: $x$ is always on the same side of 0 as itself ✓. Swap: "$y$ and $x$ are both negative or both nonnegative" is the same sentence ✓. **Reflexive and symmetric.**

Summary:

| | Reflexive | Symmetric | Counterexample |
|---|---|---|---|
| 6a | **yes** | **yes** | |
| 6b | **no** | **yes** | $(1,1)$ missing |
| 6c | **yes** | **yes** | |
| 6d | **no** | **no** | $(1,1)$ missing; $(1,4)$ in, $(4,1)$ not |
| 7a | **no** | **yes** | $(1,1)$ |
| 7b | **no** | **yes** | $(0,0)$ |
| 7c | **no** | **yes** | $(1,1)$ |
| 7d | **yes** | **yes** | |
| 7e | **yes** | **no** | $(6,3)$ in, $(3,6)$ not |
| 7f | **yes** | **yes** | |
:::
## Practice sheet: true or false
::: qa
Q: A set is an ordered collection of objects.
A: **False.** Unordered.
Q: The empty set is a subset of every set.
A: **True.**
Q: $\{1,3,5\}=\{3,5,1,5,1\}$
A: **True.** Order and repetition do not matter.
Q: $\{\varnothing\}$ is the same as $\varnothing$.
A: **False.** It has one element.
Q: A set with $n$ elements has $2^n$ subsets.
A: **True.**
Q: "$>$" on the integers is reflexive.
A: **False.** $x>x$ is never true.
Q: $A\oplus B=(A\cup B)-(A\cap B)$
A: **True.**
Q: "$=$" is reflexive and symmetric.
A: **True.**
Q: If $A-B=\varnothing$ then $A\subseteq B$.
A: **True.** Nothing of $A$ is outside $B$.
Q: $R=\{(a,b)\mid a^2=b^2\}$ is reflexive and symmetric but not transitive.
A: **False.** It is transitive too: $a^2=b^2$ and $b^2=c^2$ give $a^2=c^2$.
Q: If $|A|=m$ and $|B|=n$, there are exactly $2^{mn}$ relations from $A$ to $B$.
A: **True.**
Q: If $|A\times B|=|B\times A|$ then $|A|=|B|$.
A: **False.** The two products always have the same size.
Q: $a_n=2a_{n-1}-a_{n-2}$ with $a_0=1,a_1=3$ gives $a_2=5$.
A: **True.** $2(3)-1$.
Q: The empty relation on a non-empty set is symmetric and transitive.
A: **True**, vacuously. (But it is not reflexive.)
Q: If $R_1$ and $R_2$ are reflexive, so is $R_1\cap R_2$.
A: **True.** Every $(a,a)$ is in both.
Q: If $A\subset B$ and $B\subset C$, then $A\subset C$ and $A\ne C$ must both be true.
A: The model answer says **False** ("$A=B=C$ is possible"), which reads $\subset$ as "subset or equal". With the strict meaning of $\subset$ (proper subset) the statement is true. In the exam, write which meaning you use.
:::
## Practice sheet: choose
::: mcq
Q: $A=\{1,2\},B=\{3,4\}$. $|A\times B|=$
- 2
* 4
- 6
- 8
> $2\cdot2$.
Q: $U=\{1,2,3,4,5\},A=\{1,2,3\},B=\{2,3,4\}$. $(A\oplus B)\cap\overline A=$
- $\{1,4\}$
* $\{4\}$
- $\{1\}$
- $\{4,5\}$
> $A\oplus B=\{1,4\}$ and $\overline A=\{4,5\}$.
Q: $a_n=3a_{n-1}-2a_{n-2},a_0=1,a_1=2$. $a_3=$
- 4
- 6
* 8
- 10
> $a_2=6-2=4$, $a_3=12-4=8$.
Q: $A\subseteq B\subseteq C$. Which is always false for a non-empty $A$?
- $A\cap C=A$
- $B\cup C=C$
* $A-C=A$
- $C-A=C-B$ when $A=B$
> $A-C=\varnothing$. It came again in Quiz 1 (Fall 2026).
Q: $R=\{(a,b)\mid a\le b^2\}$. Which pair is not in $R$?
- $(1,1)$
* $(2,1)$
- $(3,2)$
- $(0,0)$
> $2\le1$ is false.
Q: $R=\{(a,b)\mid a\text{ divides }b\}$. Which pair is in $R$?
- $(4,10)$
- $(3,8)$
* $(5,20)$
- $(7,13)$
> $20=5\cdot4$.
:::

=== sheet4 | sheets | Sheet 4 | Graphs, solved | Sheet 4 (Fall 2026)
::: q 1. Name the type
For each graph answer: directed? multiple edges? loops? type?
---
**Keywords:** "type of graph", "directed", "multiple edges", "loops". This is the lecture's Table 1.

**How to solve:**
1. Are the edges arrows (directed) or plain lines (undirected)?
2. Do two edges join the same pair of vertices (same direction, if directed)? That is a multiple edge.
3. Does an edge start and end at the same vertex? That is a loop.
4. Read the type from Table 1. Undirected: none of them is a **simple graph**, multiple edges only is a **multigraph**, any loop is a **pseudograph**. Directed: none of them is a **simple directed graph**, otherwise a **directed multigraph**.

**Solution:**

| Graph | Directed | Multiple edges | Loops | Type |
|---|---|---|---|---|
| (a) | no | no | no | **simple graph** |
| (b) and (d) | no | yes | no | **multigraph** |
| (c) | no | yes | yes | **pseudograph** |
| (e), (f), (g) | yes | yes | yes | **directed multigraph** |

(a) lines only, each pair joined at most once, no loop, so simple. (b) and (d) have a doubled edge but no loop, so multigraph. (c) has a loop, so pseudograph. (e), (f), (g) have arrows and are not simple, so directed multigraph.
:::
::: q 2. Vertices, edges, degrees
!graph | a 0 0; b 1.6 0; c 3 0; f 0 1.3; e 1.6 1.3; d 3 1.3 | a-b; b-c; a-f; b-f; b-e; e-f | Part (a).
Find the number of vertices, the number of edges and every degree. (Parts (b) and (c) are a pseudograph with 5 vertices and a graph with 9.)
---
**Keywords:** "number of vertices", "number of edges", "degree".

**How to solve:**
1. Count the vertices, including any isolated one.
2. Count the edges. A loop is one edge. Each parallel edge counts separately.
3. For each vertex count the edge ends touching it. A loop adds **2**.
4. Check the handshake theorem: the sum of the degrees must equal $2|E|$.
5. Name special vertices: degree 0 is **isolated**, degree 1 is **pendant**.

**Solution:**

(a) Vertices: $a,b,c,d,e,f$, so **6**. Edges: $ab,\ bc,\ af,\ bf,\ be,\ ef$, so **6**.
- $\deg(a)$: $ab, af$ → **2**
- $\deg(b)$: $ab, bc, bf, be$ → **4**
- $\deg(c)$: $bc$ → **1** (pendant)
- $\deg(d)$: no edge → **0** (isolated)
- $\deg(e)$: $be, ef$ → **2**
- $\deg(f)$: $af, bf, ef$ → **3**

Check: $2+4+1+0+2+3=12=2\cdot6$ ✓

(b) **5 vertices, 13 edges.** $\deg(a)=6,\ \deg(b)=6,\ \deg(c)=6,\ \deg(d)=5,\ \deg(e)=3$. Check: $6+6+6+5+3=26=2\cdot13$ ✓

(c) **9 vertices, 12 edges.** $\deg(a)=3,\ \deg(b)=2,\ \deg(c)=4,\ \deg(d)=0,\ \deg(e)=6,\ \deg(f)=0,\ \deg(g)=4,\ \deg(h)=2,\ \deg(i)=3$. Check: $3+2+4+0+6+0+4+2+3=24=2\cdot12$ ✓. $d$ and $f$ are isolated.
:::
::: watch The handshake check finds two slips in the model answer
In (b) it writes $\deg(e)=4$, which makes the sum 27: impossible. In (c) it writes $\deg(c)=14$ and forgets $i$. Always check that the sum is $2|E|$.
:::
::: q 3. Can a simple graph have 15 vertices, each of degree 5?
Explain.
---
**Keywords:** "can a graph have ... each of degree ...". This is the handshake theorem.

**How to solve:**
1. Add all the degrees.
2. The handshake theorem says this sum equals $2|E|$, so it must be even.
3. Odd sum: impossible. Even sum: $|E|$ is half the sum (and then check a simple graph has room: each degree at most $n-1$).

**Solution:**

Sum of degrees $=15\cdot5=75$. This is odd, but $2|E|$ is always even. **No, such a graph cannot exist.**
:::
::: q 4. In-degree and out-degree
!graph dir | a 0 0; b 2 0; d 0 1.6; c 2 1.6 | a-a; b-a; b-c; c-d; d-c; d-a; d-b | Part (a).
Count vertices, edges, in-degree and out-degree.
---
**Keywords:** "in-degree" $\deg^-(v)$ (arrows coming in), "out-degree" $\deg^+(v)$ (arrows going out).

**How to solve:**
1. Write every arrow as an ordered pair (start, end).
2. Out-degree of $v$: count the pairs that start at $v$.
3. In-degree of $v$: count the pairs that end at $v$.
4. A loop adds 1 to the in-degree and 1 to the out-degree.
5. Check (Theorem 3): sum of in-degrees = sum of out-degrees = $|E|$.

**Solution:**

(a) Vertices $a,b,c,d$: **4**. Edges $(a,a),(b,a),(b,c),(c,d),(d,c),(d,a),(d,b)$: **7**.

| Vertex | Out (starts here) | $\deg^+$ | In (ends here) | $\deg^-$ |
|---|---|---|---|---|
| $a$ | $(a,a)$ | **1** | $(a,a),(b,a),(d,a)$ | **3** |
| $b$ | $(b,a),(b,c)$ | **2** | $(d,b)$ | **1** |
| $c$ | $(c,d)$ | **1** | $(b,c),(d,c)$ | **2** |
| $d$ | $(d,c),(d,a),(d,b)$ | **3** | $(c,d)$ | **1** |

Check: out $1+2+1+3=7$ ✓, in $3+1+2+1=7$ ✓

(b) **4 vertices, 8 edges.** Out-degrees $a,b,c,d$: **2, 4, 1, 1** (sum 8 ✓). In-degrees: **2, 3, 2, 1** (sum 8 ✓).

(c) **5 vertices, 13 edges.** Out-degrees $a,b,c,d,e$: **1, 5, 5, 2, 0** (sum 13 ✓). In-degrees: **6, 1, 2, 4, 0** (sum 13 ✓).
:::
::: q 5. Bipartite or not (show how)
(a) star with centre $e$ (b) edges ab, bc, cd, da, ae, ec (c) edges ab, bc, ad, ae, bf, cf, cd, ce (d) $f$ and $c$ each joined to $a,b,d,e$ (e) edges ab, af, fe, eb, ed, bd, dc, cf
---
**Keywords:** "bipartite", "show how", "justify".

**How to solve (two colours, as in the lecture):**
1. Colour any vertex red.
2. Colour all its neighbours blue.
3. Colour the neighbours of each blue vertex red, and keep going until every vertex has a colour.
4. If an edge ever joins two vertices of the same colour, the graph is **not bipartite**. Name the odd cycle you found (a triangle is enough).
5. If not, it **is bipartite**: $V_1$ = red, $V_2$ = blue. Check every edge goes from $V_1$ to $V_2$.

**Solution:**

(a) Colour $e$ red. Its neighbours $a,b,c,d$ are blue. No edge joins two of $a,b,c,d$. **Bipartite**: $V_1=\{e\}$, $V_2=\{a,b,c,d\}$.

(b) Colour $a$ red. Neighbours of $a$: $b,d,e$ → blue. Neighbours of $b$: $a,c$ → $c$ red. Neighbours of $c$: $b,d,e$ are blue ✓. Check each edge: $ab$ red-blue, $bc$ blue-red, $cd$ red-blue, $da$ blue-red, $ae$ red-blue, $ec$ blue-red ✓. **Bipartite**: $V_1=\{a,c\}$, $V_2=\{b,d,e\}$.

(c) Colour $a$ red. Neighbours $b,d,e$ → blue. Neighbours of $b$: $c,f$ → red. But $cf$ is an edge with both ends red. Triangle $b,c,f$ (edges $bc,bf,cf$). **Not bipartite.**

(d) Colour $c$ and $f$ red. Their neighbours $a,b,d,e$ are blue. Every edge is $c$ or $f$ to one of $a,b,d,e$: 8 edges, all red-blue ✓. **Bipartite**: $V_1=\{c,f\}$, $V_2=\{a,b,d,e\}$ (this is $K_{2,4}$).

(e) Colour $a$ red. Neighbours $b,f$ → blue. Neighbours of $b$: $e,d$ → red. But $ed$ is an edge with both ends red. Triangle $b,d,e$ (edges $eb,ed,bd$). **Not bipartite.**
:::
::: q 6. Union of two graphs
(a) the 6-cycle a b c d e f with the triangle b d f (b) the star e–a, e–b, e–c, e–d with edges af, fb, fe, eg, cg, gd
---
**Keywords:** "union", $G_1\cup G_2$.

**How to solve:**
1. Vertex set: $V_1\cup V_2$ (every vertex of either graph, once).
2. Edge set: $E_1\cup E_2$. List the edges of $G_1$, then add each edge of $G_2$ that is not already there.
3. Count: $|E|=|E_1|+|E_2|-$(shared edges). Then draw.

**Solution:**

(a) $E_1=\{ab,bc,cd,de,ef,fa\}$, $E_2=\{bd,df,fb\}$. Shared edges: none. Vertices $\{a,b,c,d,e,f\}$. **$E=\{ab,bc,cd,de,ef,fa,bd,df,fb\}$, 6 vertices and $6+3=9$ edges**: the hexagon with the triangle $b,d,f$ inside.

(b) $E_1=\{ea,eb,ec,ed\}$ on $\{a,b,c,d,e\}$. $E_2=\{af,fb,fe,eg,cg,gd\}$ on $\{a,b,c,d,e,f,g\}$. Shared edges: none. **$V=\{a,b,c,d,e,f,g\}$, 7 vertices and $4+6=10$ edges.**
:::
::: q 7. Adjacency list and matrix
!graph | a 0 0; b 2 0; c 0 1.4; d 2 1.4 | a-b; a-c; a-d; b-d; c-d | Part (a).
!graph dir | a 0 0; b 2.2 0; c 0 1.7; d 2.2 1.7 | a-a; a-b; a-c; a-d; b-d; c-a; c-b; d-b; d-c; d-d | Part (c), directed.
---
**Keywords:** "adjacency list", "adjacency matrix".

**How to solve:**
1. Order the vertices alphabetically. Use the same order for rows and columns.
2. List: for each vertex, write the vertices it is joined to. Directed: write only the ends of the arrows that **start** at it.
3. Matrix: entry $(i,j)$ is the number of edges from $v_i$ to $v_j$. No edge gives 0.
4. Undirected: the matrix is symmetric. A loop puts 1 on the diagonal.
5. Directed: row = start, column = end, so the matrix need not be symmetric.
6. Check: undirected, each row sum is the degree. Directed, the matrix total is the number of arrows.

**Solution:**

(a) Edges $ab,ac,ad,bd,cd$.

| Vertex | Adjacent vertices |
|---|---|
| a | b, c, d |
| b | a, d |
| c | a, d |
| d | a, b, c |

**Matrix** (order a, b, c, d): $\begin{bmatrix}0&1&1&1\\1&0&0&1\\1&0&0&1\\1&1&1&0\end{bmatrix}$. Row sums $3,2,2,3$, total $10=2\cdot5$ ✓

(b) Edges $ab,ad,bd,be,cd,ce$. List: **a: b, d · b: a, d, e · c: d, e · d: a, b, c · e: b, c**.
Matrix (order a to e): $\begin{bmatrix}0&1&0&1&0\\1&0&0&1&1\\0&0&0&1&1\\1&1&1&0&0\\0&1&1&0&0\end{bmatrix}$. Total $12=2\cdot6$ ✓

(c) Arrows $(a,a),(a,b),(a,c),(a,d),(b,d),(c,a),(c,b),(d,b),(d,c),(d,d)$.

| Initial vertex | Terminal vertices |
|---|---|
| a | a, b, c, d |
| b | d |
| c | a, b |
| d | b, c, d |

**Matrix** (order a, b, c, d): $\begin{bmatrix}1&1&1&1\\0&0&0&1\\1&1&0&0\\0&1&1&1\end{bmatrix}$. Total $10$ = number of arrows ✓

(d) Directed (the lists are not symmetric: $e$ lists $c$ but $c$ does not list $e$). List: **a: b, d · b: a, c, d, e · c: b, c · d: a, e · e: c, e**.
Matrix (order a to e): $\begin{bmatrix}0&1&0&1&0\\1&0&1&1&1\\0&1&1&0&0\\1&0&0&0&1\\0&0&1&0&1\end{bmatrix}$. Total 12 arrows ✓
:::
::: q 8 and 9. From matrix to drawing
8a: $\begin{bmatrix}0&1&0\\1&0&1\\0&1&0\end{bmatrix}$ 8b: $\begin{bmatrix}0&0&1&1\\0&0&1&0\\1&1&0&1\\1&1&1&0\end{bmatrix}$ (directed). 9: undirected $\begin{bmatrix}1&2&0&1\\2&0&3&0\\0&3&1&1\\1&0&1&0\end{bmatrix}$
---
**Keywords:** "draw the graph with this adjacency matrix".

**How to solve:**
1. Name the vertices $a,b,c,\dots$ in row order.
2. Directed: read every entry, "from row, to column". The entry is the number of arrows.
3. Undirected: the matrix is symmetric, so read only the diagonal and the part above it. Entry $(i,j)$ = number of edges between $v_i$ and $v_j$.
4. A diagonal entry is a loop at that vertex.
5. Check the number of edges, then draw.

**Solution:**

8a: Row $a$: column $b$ is 1 → $a\to b$. Row $b$: columns $a$ and $c$ → $b\to a$, $b\to c$. Row $c$: column $b$ → $c\to b$. **$a\to b,\ b\to a,\ b\to c,\ c\to b$**. The matrix is symmetric, so read as an undirected graph it is the path $a-b-c$.

8b: Row $a$ $(0,0,1,1)$: $a\to c$, $a\to d$. Row $b$ $(0,0,1,0)$: $b\to c$. Row $c$ $(1,1,0,1)$: $c\to a$, $c\to b$, $c\to d$. Row $d$ $(1,1,1,0)$: $d\to a$, $d\to b$, $d\to c$. **9 arrows: $a\to c,\ a\to d,\ b\to c,\ c\to a,\ c\to b,\ c\to d,\ d\to a,\ d\to b,\ d\to c$**. The matrix has nine 1s ✓
!graph dir | d 0 0; b 2.2 0; a 0 1.7; c 2.2 1.7 | a-c; a-d; b-c; c-a; c-b; c-d; d-a; d-b; d-c | 8b.

9: Diagonal: $(a,a)=1$ → **loop at $a$**, $(c,c)=1$ → **loop at $c$**. Above the diagonal: $(a,b)=2$ → **two edges $ab$**, $(a,c)=0$, $(a,d)=1$ → **one edge $ad$**, $(b,c)=3$ → **three edges $bc$**, $(b,d)=0$, $(c,d)=1$ → **one edge $cd$**. Total $1+1+2+1+3+1=9$ edges. Degrees (a loop counts 2): $a=2+2+1=5$, $b=2+3=5$, $c=3+2+1=6$, $d=1+1=2$. Sum $18=2\cdot9$ ✓. It is a pseudograph.
!graph | a 0 0; b 2.2 0; d 0 1.6; c 2.2 1.6 | a-a; a-b; a-b; a-d; b-c; b-c; b-c; c-c; c-d | 9.
:::
::: q 10. Isomorphic?
(a) a pentagon $u_1\dots u_5$ and a five-pointed star $v_1\dots v_5$ (b) a heptagon and a seven-pointed star
---
**Keywords:** "isomorphic", "justify".

**How to solve (lecture slide 38):**
1. Count vertices in both graphs. Different → not isomorphic.
2. Count edges in both. Different → not isomorphic.
3. Compare the degree lists. Different → not isomorphic.
4. If all match, build $f$: walk around $G_1$ and send each vertex to a vertex of $G_2$ with the same degree, keeping neighbours as neighbours.
5. Check every edge of $G_1$: its image must be an edge of $G_2$. All pass → **isomorphic**.

**Solution:**

(a) Both have 5 vertices and 5 edges, and every degree is 2. Pentagon edges: $u_1u_2,u_2u_3,u_3u_4,u_4u_5,u_5u_1$. Star edges join every second point: $v_1v_3,v_3v_5,v_5v_2,v_2v_4,v_4v_1$. Follow the star without lifting the pen: $v_1,v_3,v_5,v_2,v_4,v_1$. It is one 5-cycle.
Mapping: $f(u_1)=v_1,\ f(u_2)=v_3,\ f(u_3)=v_5,\ f(u_4)=v_2,\ f(u_5)=v_4$. Check each edge:
- $u_1u_2\to v_1v_3$ ✓
- $u_2u_3\to v_3v_5$ ✓
- $u_3u_4\to v_5v_2$ ✓
- $u_4u_5\to v_2v_4$ ✓
- $u_5u_1\to v_4v_1$ ✓

**Isomorphic.**

(b) Both have 7 vertices and 7 edges, every degree is 2. Follow the star: $v_1,v_3,v_5,v_7,v_2,v_4,v_6,v_1$. It is one 7-cycle. Mapping $u_1\to v_1,\ u_2\to v_3,\ u_3\to v_5,\ u_4\to v_7,\ u_5\to v_2,\ u_6\to v_4,\ u_7\to v_6$. Each heptagon edge $u_iu_{i+1}$ goes to two consecutive vertices of the star walk, which is a star edge ✓. **Isomorphic.**
:::

=== sheet5 | sheets | Sheet 5 | Paths, connectivity and trees, solved | Sheet 5 (Fall 2026)
::: q 1. Path, simple, circuit, length?
!graph | a 0 0; b 1.6 0; c 3.2 0; d 0 1.4; e 1.6 1.4 | a-d; a-e; b-d; b-e; b-c; c-e |
(a) a, e, b, c, b (b) a, e, a, d, b, c, a (c) e, b, a, d, b, e (d) c, b, d, a, e, c
---
**Keywords:** "path", "simple", "circuit", "length".

**How to solve:**
1. Write the list of edges of the graph.
2. Take each pair of neighbours in the sequence and check it is an edge. One missing edge → **not a path** (stop there).
3. Length = number of edges used = number of vertices in the list minus 1.
4. Simple = no edge is used twice.
5. Circuit = it starts and ends at the same vertex.

**Solution:** the edges are $ad,\ ae,\ bd,\ be,\ bc,\ ce$.

(a) $a,e,b,c,b$: $ae$ ✓, $eb$ ✓, $bc$ ✓, $cb$ ✓. All edges exist, so it is a path of length **4**. It ends at $b$, not $a$, so **not a circuit**. The edge $bc$ is used twice ($bc$ then $cb$), so **not simple**.

(b) $a,e,a,d,b,c,a$: $ae$ ✓, $ea$ ✓, $ad$ ✓, $db$ ✓, $bc$ ✓, $ca$ ✗. There is no edge $ca$. **Not a path.**

(c) $e,b,a,d,b,e$: $eb$ ✓, $ba$ ✗. There is no edge $ba$. **Not a path.**

(d) $c,b,d,a,e,c$: $cb$ ✓, $bd$ ✓, $da$ ✓, $ae$ ✓, $ec$ ✓. Five different edges, starts and ends at $c$. **Simple circuit of length 5.**
:::
::: q 2 and 3. Connected?
2: (a) three separate pieces (b) one zigzag. 3 (directed): (a) b→a, b→e, e→a, b→c, c→d, d→b (b) b→a, a→e, a→d, e→b, e→d, d→b, b→c, d→c (c) a→c, a→g, g→d, d→c and b→f, f→e, e→b
---
**Keywords:** "connected" (undirected), "strongly connected", "weakly connected" (directed).

**How to solve:**
1. Undirected: try to reach every vertex from one vertex. If some vertex cannot be reached, the graph is **not connected**. Name the separate pieces.
2. Directed, strongly connected: every vertex must reach every other vertex **following the arrows**. Quick test: a vertex with no arrow going out (or none coming in) cannot reach (or be reached), so the graph is not strongly connected.
3. Directed, weakly connected: ignore the arrows and check the undirected graph is connected.
4. Strongly connected always implies weakly connected. If not even weakly, the answer is **neither**.

**Solution:**

2(a): three separate pieces, so there is no path from one piece to another. **Not connected.**
2(b): one zigzag, every vertex reachable. **Connected.**

3(a): Arrows out of $a$: none. So no path starts at $a$, and the graph is **not strongly connected**. Ignore the arrows: edges $ab,be,ea,bc,cd,db$. From $b$ we reach $a,e,c,d$, so all 5 vertices are in one piece. **Weakly connected.**

3(b): Arrows out of $c$: none. So **not strongly connected**. Ignore the arrows: edges $ba,ae,ad,eb,ed,db,bc,dc$. From $b$ we reach $a,c,d,e$, one piece. **Weakly connected.**

3(c): Ignore the arrows: the edges $ac,ag,gd,dc$ only touch $\{a,c,d,g\}$, and $bf,fe,eb$ only touch $\{b,e,f\}$. No edge joins the two pieces, so it is not even weakly connected. **Neither.**
:::
::: q Trees 1. Which graphs are trees?
A tree must be connected **and** have no circuit.
---
**Keywords:** "which are trees".

**How to solve:**
1. Count vertices $n$ and edges. A tree on $n$ vertices has exactly $n-1$ edges (Theorem 2).
2. Check it is connected (one piece).
3. Check it has no simple circuit.
4. Tree = connected **and** no circuit. If it fails, say which rule fails: "not connected" or "contains the circuit ...".

**Solution:**

Trees: **(a), (c), (e)**. Each is one piece and has no circuit.
(b) is **not connected**, so not a tree.
(d) and (f) **contain a circuit**, so not trees.
:::
::: q Trees 2 to 5. Read a rooted tree
!graph tree | a 4 0; b 1.6 1; c 4 1; d 6.4 1; e 0.8 2; f 2.2 2; g 3.3 2; h 4.6 2; i 5.7 2; j 6.5 2; k 7.3 2; l 1.4 3; m 2.2 3; n 3 3; o 4.1 3; p 5 3; q 6 3; r 7 3; s 5.5 4; t 6.5 4; u 6.5 5 | a-b; a-c; a-d; b-e; b-f; c-g; c-h; d-i; d-j; d-k; f-l; f-m; f-n; h-o; h-p; j-q; j-r; q-s; q-t; t-u |
Root? Internal vertices? Leaves? Children of $j$? Parent of $h$? Siblings of $o$? Ancestors of $m$? Descendants of $b$? Is it a full $m$-ary tree? Levels? Subtree at $c$?
---
**Keywords:** "root, internal, leaves, parent, children, siblings, ancestors, descendants, full $m$-ary, level, height, subtree".

**How to solve:**
1. Root: the top vertex. Children of $v$: the vertices one step below $v$. Parent: the one vertex just above.
2. Internal vertex: has at least one child. Leaf: has no child. Check: internal + leaves = all vertices.
3. Siblings of $v$: the other children of $v$'s parent. Ancestors: go up from $v$ to the root. Descendants: everything below $v$.
4. Full $m$-ary: every internal vertex has **exactly** $m$ children. One different count → not full.
5. Level of $v$: number of edges from the root to $v$. Height: the largest level.
6. Subtree at $v$: $v$ and all its descendants, with the edges between them.

**Solution:**

Children of each internal vertex: $a$: b, c, d · $b$: e, f · $c$: g, h · $d$: i, j, k · $f$: l, m, n · $h$: o, p · $j$: q, r · $q$: s, t · $t$: u.

- Root: **$a$**
- Internal vertices: **a, b, c, d, f, h, j, q, t** (9)
- Leaves: **e, g, i, k, l, m, n, o, p, r, s, u** (12). Check $9+12=21$ vertices ✓
- Children of $j$: **q, r**
- Parent of $h$: **c**
- Siblings of $o$: the parent of $o$ is $h$, whose children are $o,p$. **p**
- Ancestors of $m$: $m\to f\to b\to a$. **f, b, a**
- Descendants of $b$: children $e,f$, then the children of $f$: $l,m,n$. **e, f, l, m, n**
- Full $m$-ary? Children counts: $a$ 3, $b$ 2, $c$ 2, $d$ 3, $f$ 3, $h$ 2, $j$ 2, $q$ 2, $t$ 1. They are not all equal. **No.** (It is a 3-ary tree, since no vertex has more than 3 children, but not a full one.)
- Levels: 0: **a** · 1: **b, c, d** · 2: **e, f, g, h, i, j, k** · 3: **l, m, n, o, p, q, r** · 4: **s, t** · 5: **u**. Height **5**.
- Subtree at $c$: **c, g, h, o, p** with edges $cg, ch, ho, hp$. Subtree at $e$: only **$e$** (a leaf).

Check: 21 vertices and 20 edges, $20=21-1$ ✓
:::

=== sheet6 | sheets | Sheet 6 | Spanning trees and shortest paths, solved | Sheet 6 (Fall 2026)
::: q 1. All spanning trees
!graph | a 0 0; b 2 0; d 1 1.5; c 3 1.5 | a-b; a-d; b-d; b-c |
---
**Keywords:** "spanning tree", "all". A spanning tree keeps every vertex, has no cycle and has exactly $n-1$ edges.

**How to solve:**

1. Count the vertices $n$. Every spanning tree has exactly $n-1$ edges, so you must remove (edges $-$ $(n-1)$) edges.
2. Find the edges that are the only edge to some vertex. They must be in every spanning tree.
3. Find every cycle (simple circuit). From each cycle you must remove at least one edge (the slide method: remove an edge from a circuit until no circuit is left).
4. List every way of removing edges. Keep a choice only if what is left has $n-1$ edges, no cycle, and still touches every vertex.
5. Count the choices you kept.

**Solution:**

1. $n=4$, so a spanning tree has $4-1=3$ edges. The graph has 4 edges, so we remove exactly **1** edge.
2. $bc$ is the only edge to $c$, so $bc$ is in every spanning tree.
3. The only cycle is the triangle $a-b-d-a$ (edges $ab$, $ad$, $bd$). We must remove one of these three.
4. Try every single edge:

| Remove | Edges left | Cycle? | Every vertex? | Spanning tree? |
|---|---|---|---|---|
| $ab$ | $ad, bd, bc$ | no | yes | yes |
| $ad$ | $ab, bd, bc$ | no | yes | yes |
| $bd$ | $ab, ad, bc$ | no | yes | yes |
| $bc$ | $ab, ad, bd$ | yes, $a-b-d$ | no, $c$ is cut off | no |

5. **3 spanning trees**: $\{ab,ad,bc\}$, $\{ab,bd,bc\}$, $\{ad,bd,bc\}$.
:::
::: q 2. MST with Kruskal and Prim
!graph w | a 0 1; b 1.4 0; c 4 0; d 5 1.4; e 3 1.1; f 2.6 2.4; g 0.8 2.2 | a-b 1; a-e 9; b-c 7; b-g 8; c-d 4; c-g 10 l; d-e 3; d-f 5; e-f 2; f-g 6 |
---
**Keywords:** "minimum spanning tree", "Kruskal", "Prim". Kruskal picks the cheapest edge anywhere. Prim grows one tree from a start vertex.

**How to solve:**

Kruskal (lecture 6, slide 7):

1. Count the vertices $n$. You will stop after $n-1$ edges.
2. Sort all edges from smallest to largest weight. Write them as $(u,v,w)$.
3. Go down the list. Take an edge if it does not make a cycle with the edges already taken. If both ends are already connected, write "NO, cycle".
4. Stop when you have $n-1$ edges. Every later edge would make a cycle, so the slide writes "NO, cycle" for the rest. Add the weights of the taken edges.

Prim (lecture 6, slide 11):

1. Start the tree with one vertex (the one the question gives, or the first one).
2. List the candidate edges: every edge with one end in the tree and the other end outside.
3. Pick the smallest candidate. Add that edge and its new vertex to the tree.
4. Repeat until every vertex is in the tree. Add the weights. The total must equal Kruskal's total.

**Solution:**

$n=7$, so the MST has 6 edges.

**Kruskal**

| Sorted edge | Selected? | Reason | Weight |
|---|---|---|---|
| (a,b,1) | YES | No cycle (1 of 6) | 1 |
| (e,f,2) | YES | No cycle (2 of 6) | 2 |
| (d,e,3) | YES | No cycle (3 of 6) | 3 |
| (c,d,4) | YES | No cycle (4 of 6) | 4 |
| (d,f,5) | NO | Cycle d–e–f: d and f are already connected | - |
| (f,g,6) | YES | No cycle (5 of 6) | 6 |
| (b,c,7) | YES | No cycle (6 of 6) | 7 |
| (b,g,8) | NO | Cycle (the tree already has 6 edges) | - |
| (a,e,9) | NO | Cycle | - |
| (c,g,10) | NO | Cycle | - |

MST = {ab, ef, de, cd, fg, bc}. Weight $1+2+3+4+6+7=\mathbf{23}$.

**Prim from a**

| Step | Tree vertices | Candidate edges (tree to outside) | Edge picked |
|---|---|---|---|
| 0 | {a} | (a,b,1) (a,e,9) | **(a,b,1)** |
| 1 | {a, b} | (b,c,7) (b,g,8) (a,e,9) | **(b,c,7)** |
| 2 | {a, b, c} | (c,d,4) (b,g,8) (a,e,9) (c,g,10) | **(c,d,4)** |
| 3 | {a, b, c, d} | (d,e,3) (d,f,5) (b,g,8) (a,e,9) (c,g,10) | **(d,e,3)** |
| 4 | {a, b, c, d, e} | (e,f,2) (d,f,5) (b,g,8) (c,g,10) | **(e,f,2)** |
| 5 | {a, b, c, d, e, f} | (f,g,6) (b,g,8) (c,g,10) | **(f,g,6)** |
| 6 | {a, b, c, d, e, f, g} | - | Done, 6 edges |

Same 6 edges. Total $1+7+4+3+2+6=\mathbf{23}$.
:::
::: watch Slip in the model answer
The model answer's "Final MST" line forgets bc 7, but its total 23 includes it. The MST has 6 edges, and bc 7 is one of them.
:::
::: q 3. MST and Dijkstra on one graph
Edges: AB 3, AC 6, AD 2, BD 7, CD 5. (a) Kruskal (b) Prim (c) shortest paths from A. Not solved in the model answer.
!graph w | A 1.6 0; B 0 1.3; C 1.6 1.4; D 1.6 2.8 | A-B 3; A-C 6; A-D 2 r; B-D 7; C-D 5 |
---
**Keywords:** "Kruskal", "Prim" (minimum spanning tree), "shortest paths from A" (Dijkstra, single source). This is the lecture 6 practice graph (slide 30).

**How to solve:**

Kruskal and Prim: the same steps as question 2 (sort and skip cycles; grow from A with the cheapest candidate).

Dijkstra (lecture 6, slide 18):

1. Make a table, one row per vertex. Start column: 0 for the source, ∞ for the others.
2. From the current vertex, for every unvisited neighbour compute (current distance + edge weight). If it is smaller than the value in the table, replace it and remember where it came from.
3. Mark the current vertex visited. The smallest unvisited distance (✓) is the next current vertex. A ✓ value never changes again.
4. Repeat until every vertex is visited.
5. Read each path backwards: from the target go to the vertex that last lowered its distance, until you reach the source.

**Solution:**

(a) **Kruskal.** $n=4$, so 3 edges.

| Sorted edge | Selected? | Reason | Weight |
|---|---|---|---|
| (A,D,2) | YES | No cycle (1 of 3) | 2 |
| (A,B,3) | YES | No cycle (2 of 3) | 3 |
| (C,D,5) | YES | No cycle (3 of 3) | 5 |
| (A,C,6) | NO | Cycle (the tree already has 3 edges) | - |
| (B,D,7) | NO | Cycle | - |

MST = {AD, AB, CD}. Weight $2+3+5=\mathbf{10}$.

(b) **Prim from A.**

| Step | Tree vertices | Candidate edges | Edge picked |
|---|---|---|---|
| 0 | {A} | (A,D,2) (A,B,3) (A,C,6) | **(A,D,2)** |
| 1 | {A, D} | (A,B,3) (D,C,5) (A,C,6) (D,B,7) | **(A,B,3)** |
| 2 | {A, D, B} | (D,C,5) (A,C,6) | **(D,C,5)** |
| 3 | {A, D, B, C} | - | Done |

Weight $2+3+5=\mathbf{10}$, same as Kruskal.

(c) **Dijkstra from A.** In each column the bold ✓ is the smallest unvisited distance. That vertex is visited next.

| Vertex | Start | From A | From D | From B |
|---|---|---|---|---|
| A | **0 ✓** | 0 | 0 | 0 |
| B | ∞ | 3 | **3 ✓** | 3 |
| C | ∞ | 6 | 6 | **6 ✓** |
| D | ∞ | **2 ✓** | 2 | 2 |

1. From A (0): B: 0+3=3 < ∞, update; C: 0+6=6 < ∞, update; D: 0+2=2 < ∞, update. Smallest unvisited: **D = 2** ✓.
2. From D (2): B: 2+7=9, not less than 3, keep; C: 2+5=7, not less than 6, keep. Smallest unvisited: **B = 3** ✓.
3. From B (3): no unvisited neighbours. Smallest unvisited: **C = 6** ✓.
4. From C (6): all vertices visited.

Paths: **A→D = 2**, **A→B = 3**, **A→C = 6** (direct; going through D costs 7).
:::
::: q 4 and 5. Shortest paths
!graph w | a 0 1; b 1.4 0; c 1.4 2; d 3.2 0; e 3.2 2; z 4.6 1 | a-b 2; a-c 3; b-d 5; b-e 2; c-e 5; d-e 1; d-z 2; e-z 4 | Graph 4(a).
!graph w | a 0 1; b 1.4 0; c 1.4 2; d 2.8 0; e 2.8 2; f 4.2 0; g 4.2 2; z 5.6 1 | a-b 4; a-c 3; b-c 2; b-d 5; c-d 3; c-e 6; d-e 1; d-f 5; e-g 5; f-g 2; f-z 7; g-z 4 | Graph 4(b) and 5.
4: from $a$ to $z$ in both graphs. 5: in the second graph, $a$ to $d$, $a$ to $f$, $c$ to $f$, $b$ to $z$.
---
**Keywords:** "shortest path from ... to ..." on a weighted graph with no negative weights: Dijkstra.

**How to solve:**

1. Make a table, one row per vertex. Start column: 0 for the source, ∞ for the others.
2. From the current vertex, for every unvisited neighbour compute (current distance + edge weight). If it is smaller than the value in the table, replace it and remember where it came from.
3. Mark the current vertex visited. The smallest unvisited distance (✓) is the next current vertex. A ✓ value never changes again.
4. Repeat until the target (or every vertex) is visited.
5. Read the path backwards from the target, following the vertex that last lowered each distance.
6. One run from a source gives the answer to every target from that source. A new source needs a new run.

**Solution:**

**4(a): from a.**

| Vertex | Start | From a | From b | From c | From e | From d |
|---|---|---|---|---|---|---|
| a | **0 ✓** | 0 | 0 | 0 | 0 | 0 |
| b | ∞ | **2 ✓** | 2 | 2 | 2 | 2 |
| c | ∞ | 3 | **3 ✓** | 3 | 3 | 3 |
| d | ∞ | ∞ | 7 | 7 | **5 ✓** | 5 |
| e | ∞ | ∞ | 4 | **4 ✓** | 4 | 4 |
| z | ∞ | ∞ | ∞ | ∞ | 8 | **7 ✓** |

1. From a (0): b: 0+2=2, update; c: 0+3=3, update. Smallest unvisited: **b = 2** ✓.
2. From b (2): d: 2+5=7, update; e: 2+2=4, update. Smallest unvisited: **c = 3** ✓.
3. From c (3): e: 3+5=8, not less than 4, keep. Smallest unvisited: **e = 4** ✓.
4. From e (4): d: 4+1=5 < 7, update; z: 4+4=8, update. Smallest unvisited: **d = 5** ✓.
5. From d (5): z: 5+2=7 < 8, update. Smallest unvisited: **z = 7** ✓.

Backwards: z came from d, d from e, e from b, b from a. Path **a, b, e, d, z = 2+2+1+2 = 7**.

**4(b): from a.** This one run also answers 5 ($a$ to $d$ and $a$ to $f$).

| Vertex | Start | From a | From c | From b | From d | From e | From f | From g |
|---|---|---|---|---|---|---|---|---|
| a | **0 ✓** | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| b | ∞ | 4 | **4 ✓** | 4 | 4 | 4 | 4 | 4 |
| c | ∞ | **3 ✓** | 3 | 3 | 3 | 3 | 3 | 3 |
| d | ∞ | ∞ | 6 | **6 ✓** | 6 | 6 | 6 | 6 |
| e | ∞ | ∞ | 9 | 9 | **7 ✓** | 7 | 7 | 7 |
| f | ∞ | ∞ | ∞ | ∞ | 11 | **11 ✓** | 11 | 11 |
| g | ∞ | ∞ | ∞ | ∞ | ∞ | 12 | **12 ✓** | 12 |
| z | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ | 18 | **16 ✓** |

1. From a (0): b: 0+4=4, update; c: 0+3=3, update. Smallest unvisited: **c = 3** ✓.
2. From c (3): b: 3+2=5, not less than 4, keep; d: 3+3=6, update; e: 3+6=9, update. Smallest unvisited: **b = 4** ✓.
3. From b (4): d: 4+5=9, not less than 6, keep. Smallest unvisited: **d = 6** ✓.
4. From d (6): e: 6+1=7 < 9, update; f: 6+5=11, update. Smallest unvisited: **e = 7** ✓.
5. From e (7): g: 7+5=12, update. Smallest unvisited: **f = 11** ✓.
6. From f (11): g: 11+2=13, not less than 12, keep; z: 11+7=18, update. Smallest unvisited: **g = 12** ✓.
7. From g (12): z: 12+4=16 < 18, update. Smallest unvisited: **z = 16** ✓.

Path to z: **a, c, d, e, g, z = 3+3+1+5+4 = 16**.

**5: $a$ to $d$ and $a$ to $f$** (read from the table above): **a, c, d = 6** and **a, c, d, f = 11**.

**5: $c$ to $f$: run again from c.**

| Vertex | Start | From c | From b | From a | From d | From e | From f | From g |
|---|---|---|---|---|---|---|---|---|
| c | **0 ✓** | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a | ∞ | 3 | **3 ✓** | 3 | 3 | 3 | 3 | 3 |
| b | ∞ | **2 ✓** | 2 | 2 | 2 | 2 | 2 | 2 |
| d | ∞ | 3 | 3 | **3 ✓** | 3 | 3 | 3 | 3 |
| e | ∞ | 6 | 6 | 6 | **4 ✓** | 4 | 4 | 4 |
| f | ∞ | ∞ | ∞ | ∞ | 8 | **8 ✓** | 8 | 8 |
| g | ∞ | ∞ | ∞ | ∞ | ∞ | 9 | **9 ✓** | 9 |
| z | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ | 15 | **13 ✓** |

1. From c (0): a: 3, b: 2, d: 3, e: 6, all update. Smallest unvisited: **b = 2** ✓.
2. From b (2): a: 2+4=6, keep 3; d: 2+5=7, keep 3. Smallest unvisited: **a = 3** ✓ (tie with d, take either).
3. From a (3): no unvisited neighbours. Smallest unvisited: **d = 3** ✓.
4. From d (3): e: 3+1=4 < 6, update; f: 3+5=8, update. Smallest unvisited: **e = 4** ✓.
5. From e (4): g: 4+5=9, update. Smallest unvisited: **f = 8** ✓. We can stop here for $f$.

Path **c, d, f = 3+5 = 8**.

**5: $b$ to $z$: run again from b.**

| Vertex | Start | From b | From c | From a | From d | From e | From f | From g |
|---|---|---|---|---|---|---|---|---|
| b | **0 ✓** | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a | ∞ | 4 | **4 ✓** | 4 | 4 | 4 | 4 | 4 |
| c | ∞ | **2 ✓** | 2 | 2 | 2 | 2 | 2 | 2 |
| d | ∞ | 5 | 5 | **5 ✓** | 5 | 5 | 5 | 5 |
| e | ∞ | ∞ | 8 | 8 | **6 ✓** | 6 | 6 | 6 |
| f | ∞ | ∞ | ∞ | ∞ | 10 | **10 ✓** | 10 | 10 |
| g | ∞ | ∞ | ∞ | ∞ | ∞ | 11 | **11 ✓** | 11 |
| z | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ | 17 | **15 ✓** |

1. From b (0): a: 4, c: 2, d: 5, all update. Smallest unvisited: **c = 2** ✓.
2. From c (2): a: 2+3=5, keep 4; d: 2+3=5, not less than 5, keep; e: 2+6=8, update. Smallest unvisited: **a = 4** ✓.
3. From a (4): no unvisited neighbours. Smallest unvisited: **d = 5** ✓.
4. From d (5): e: 5+1=6 < 8, update; f: 5+5=10, update. Smallest unvisited: **e = 6** ✓.
5. From e (6): g: 6+5=11, update. Smallest unvisited: **f = 10** ✓.
6. From f (10): g: 10+2=12, keep 11; z: 10+7=17, update. Smallest unvisited: **g = 11** ✓.
7. From g (11): z: 11+4=15 < 17, update. Smallest unvisited: **z = 15** ✓.

Path **b, d, e, g, z = 5+1+5+4 = 15**. The path b, c, d, e, g, z is also 15, because b to d costs 5 both ways.
:::

=== sheet7 | sheets | Sheet 7 | Machines, solved | Sheet 7 (Fall 2026)
::: q 1 and 2. Draw from the table, then run 01110
Three tables ($f$ for 0 and 1, $g$ for 0 and 1). (a) $s_0$: $s_1,s_0$ / 0, 1 · $s_1$: $s_0,s_2$ / 0, 1 · $s_2$: $s_1,s_1$ / 0, 0. (b) $s_0$: $s_1,s_0$ / 0, 0 · $s_1$: $s_2,s_0$ / 1, 1 · $s_2$: $s_0,s_3$ / 0, 1 · $s_3$: $s_1,s_2$ / 1, 0. (c) $s_0$: $s_0,s_4$ / 1, 1 · $s_1$: $s_0,s_3$ / 0, 1 · $s_2$: $s_0,s_2$ / 0, 0 · $s_3$: $s_1,s_1$ / 1, 1 · $s_4$: $s_1,s_0$ / 1, 0
---
**Keywords:** "state table", "draw the state diagram", "output generated from the input string". $f$ is the next-state function, $g$ is the output function. This is a finite-state machine with output (Mealy machine), Rosen 13.2 exercises 1 and 3.

**How to solve:**

Drawing the diagram:

1. Draw one circle per state. Draw a start arrow into $s_0$.
2. For each row (state $s$) and each input $x$ (0 and 1): draw an arrow from $s$ to $f(s,x)$ and label it $x/g(s,x)$ (input/output).
3. If $f(s,x)=s$, the arrow is a loop on $s$. Every state must end up with exactly one arrow for 0 and one arrow for 1.

Running an input string:

1. Start in $s_0$.
2. Read the next input symbol. In the row of the current state, the $f$ column gives the next state and the $g$ column gives the output.
3. Write one table row: step, current state, input, next state, output.
4. Repeat for every symbol. The output string is the output column read top to bottom. It has the same length as the input.

**Solution:**

Diagrams (each arrow is input/output):

!graph state | s0 0 0; s1 2 0; s2 4 0 | s0-s1 0/0; s1-s0 0/0; s0-s0 1/1; s1-s2 1/1; s2-s1 0/0; s2-s1 1/0; >s0 | (a)
!graph state | s0 0 0; s1 2.4 0; s2 2.4 2; s3 4.8 1 | s0-s1 0/0; s0-s0 1/0; s1-s2 0/1; s1-s0 1/1; s2-s0 0/0; s2-s3 1/1; s3-s1 0/1; s3-s2 1/0; >s0 | (b)
!graph state | s0 0 0; s4 2.4 0; s1 2.4 2; s3 4.8 2; s2 0 2 | s0-s0 0/1; s0-s4 1/1; s4-s0 1/0; s4-s1 0/1; s1-s0 0/0; s1-s3 1/1; s3-s1 0/1; s3-s1 1/1; s2-s0 0/0; s2-s2 1/0; >s0 | (c)

**(a)** Input 01110:

| Step | Current state | Input | Next state | Output |
|---|---|---|---|---|
| 1 | $s_0$ | 0 | $s_1$ | 0 |
| 2 | $s_1$ | 1 | $s_2$ | 1 |
| 3 | $s_2$ | 1 | $s_1$ | 0 |
| 4 | $s_1$ | 1 | $s_2$ | 1 |
| 5 | $s_2$ | 0 | $s_1$ | 0 |

States $s_0,s_1,s_2,s_1,s_2,s_1$. Output **01010** (same as lecture 7, slide 12).

**(b)** Input 01110:

| Step | Current state | Input | Next state | Output |
|---|---|---|---|---|
| 1 | $s_0$ | 0 | $s_1$ | 0 |
| 2 | $s_1$ | 1 | $s_0$ | 1 |
| 3 | $s_0$ | 1 | $s_0$ | 0 |
| 4 | $s_0$ | 1 | $s_0$ | 0 |
| 5 | $s_0$ | 0 | $s_1$ | 0 |

States $s_0,s_1,s_0,s_0,s_0,s_1$. Output **01000**.

**(c)** Input 01110 (not solved in the model answer):

| Step | Current state | Input | Next state | Output |
|---|---|---|---|---|
| 1 | $s_0$ | 0 | $s_0$ | 1 |
| 2 | $s_0$ | 1 | $s_4$ | 1 |
| 3 | $s_4$ | 1 | $s_0$ | 0 |
| 4 | $s_0$ | 1 | $s_4$ | 1 |
| 5 | $s_4$ | 0 | $s_1$ | 1 |

States $s_0,s_0,s_4,s_0,s_4,s_1$. Output **11011**.
:::
::: q 3. Table from the diagram
!graph state | s0 0 0; s1 3 0; s2 0 2.2; s3 3 2.2 | s0-s1 1/1; s1-s0 0/0; s1-s1 1/1; s0-s3 0/0; s2-s1 1/1; s2-s3 0/0; s3-s1 0/0; s3-s3 1/0; >s0 |
---
**Keywords:** "state table" from a "state diagram". Each arrow label is input/output.

**How to solve:**

1. Make a table with columns State, $f$: 0, $f$: 1, $g$: 0, $g$: 1 (as on lecture 7, slide 15).
2. For each state, find the arrow leaving it whose label starts with 0. Its end is $f(s,0)$ and the number after the slash is $g(s,0)$.
3. Do the same for the arrow whose label starts with 1. A loop means the next state is the same state.
4. Check: every state has exactly one arrow for 0 and one for 1.

**Solution:**

Arrows leaving each state:

1. $s_0$: $0/0\to s_3$, $1/1\to s_1$.
2. $s_1$: $0/0\to s_0$, $1/1\to s_1$ (loop).
3. $s_2$: $0/0\to s_3$, $1/1\to s_1$.
4. $s_3$: $0/0\to s_1$, $1/0\to s_3$ (loop).

| State | $f$: 0 | $f$: 1 | $g$: 0 | $g$: 1 |
|---|---|---|---|---|
| $s_0$ | $s_3$ | $s_1$ | 0 | 1 |
| $s_1$ | $s_0$ | $s_1$ | 0 | 1 |
| $s_2$ | $s_3$ | $s_1$ | 0 | 1 |
| $s_3$ | $s_1$ | $s_3$ | 0 | 0 |
:::
::: q 4. Turing machine on four tapes
Rules: $(s_0,0,s_1,0,R)$, $(s_0,1,s_1,0,L)$, $(s_0,B,s_1,1,R)$, $(s_1,0,s_2,1,R)$, $(s_1,1,s_1,1,R)$, $(s_1,B,s_2,0,R)$, $(s_2,B,s_3,0,R)$. Tapes: (a) 0101 (b) 111 (c) 00B00 (d) blank. Not solved in the model answer.
---
**Keywords:** "Turing machine", "five-tuples", "final tape when T halts". Each tuple is (current state, symbol read, next state, symbol written, move).

**How to solve:**

1. Start in $s_0$ with the head on the first (leftmost) non-blank cell. On a blank tape, start on any blank.
2. Find the tuple that begins with (current state, symbol under the head).
3. Apply it: write the new symbol in the cell, move one cell L or R, change to the new state.
4. If no tuple begins with (current state, symbol), the machine halts. A state with no tuples at all (here $s_3$) always halts.
5. The final tape is every cell from the leftmost to the rightmost non-blank, left to right.

**Solution:** (the head is shown in brackets)

**(a)** 0101

| Step | State | Tape | Rule used |
|---|---|---|---|
| 0 | $s_0$ | [0] 1 0 1 | $(s_0,0,s_1,0,R)$: write 0, move R |
| 1 | $s_1$ | 0 [1] 0 1 | $(s_1,1,s_1,1,R)$: write 1, move R |
| 2 | $s_1$ | 0 1 [0] 1 | $(s_1,0,s_2,1,R)$: write 1, move R |
| 3 | $s_2$ | 0 1 1 [1] | no rule for $(s_2,1)$: halt |

Final tape **0111**.

**(b)** 111

| Step | State | Tape | Rule used |
|---|---|---|---|
| 0 | $s_0$ | [1] 1 1 | $(s_0,1,s_1,0,L)$: write 0, move **L** |
| 1 | $s_1$ | [B] 0 1 1 | $(s_1,B,s_2,0,R)$: write 0, move R |
| 2 | $s_2$ | 0 [0] 1 1 | no rule for $(s_2,0)$: halt |

Final tape **0011** (one new 0 on the left).

**(c)** 00B00

| Step | State | Tape | Rule used |
|---|---|---|---|
| 0 | $s_0$ | [0] 0 B 0 0 | $(s_0,0,s_1,0,R)$: write 0, move R |
| 1 | $s_1$ | 0 [0] B 0 0 | $(s_1,0,s_2,1,R)$: write 1, move R |
| 2 | $s_2$ | 0 1 [B] 0 0 | $(s_2,B,s_3,0,R)$: write 0, move R |
| 3 | $s_3$ | 0 1 0 [0] 0 | no rule for $s_3$: halt |

Final tape **01000**.

**(d)** blank

| Step | State | Tape | Rule used |
|---|---|---|---|
| 0 | $s_0$ | [B] | $(s_0,B,s_1,1,R)$: write 1, move R |
| 1 | $s_1$ | 1 [B] | $(s_1,B,s_2,0,R)$: write 0, move R |
| 2 | $s_2$ | 1 0 [B] | $(s_2,B,s_3,0,R)$: write 0, move R |
| 3 | $s_3$ | 1 0 0 [B] | no rule for $s_3$: halt |

Final tape **100**.
:::

=== final25 | exam | Final exam, Fall 2025, solved | The only past final on Moodle: 40 marks, 3 hours | Final CSE Fall 2025, model answers checked
::: rule Shape of the final
| Question | Marks | What is inside |
|---|---|---|
| **1** | 10 | 4 choices (4) + one weighted graph: Kruskal, Prim, Dijkstra, drawings (6) |
| **2** | 10 | FSM: write the state table and trace a string (8) + Turing machine: final tape (2) |
| **3** | 10 | Induction proof (6) + true or false with reasons (4) |
| **4** | 10 | Questions on one directed graph (6) + proof by contraposition and contradiction (4) |

Only a scientific calculator is allowed. Answers in English.
:::
## Question 1
::: mcq
Q: Which formula is not satisfiable?
* $(\neg p\lor q)\land p\land\neg q$
- $(p\lor\neg q)\land(q\lor\neg r)\land(r\lor\neg p)$
- $(p\land\neg q)\lor(q\land\neg r)\lor(r\land\neg p)$
- $(p\lor q)\land(\neg p\lor\neg q)$
> $p$ must be T and $q$ must be F, then $\neg p\lor q$ is F.
Q: $A$ and $B$ are subsets of $U$. Then...
- one of them must be non-empty
- $A\notin B$ and $B\notin A$
- $A\cap B=A\cup B$
* both are elements of $\mathcal P(U)$
> The power set holds every subset.
Q: Which is a tautology?
- $p\land\neg p$
- $(p\lor q)\to p$
* $p\lor\neg p$
- $p\lor q\lor r$
> Law of excluded middle.
Q: The 5-tuple $(s_0,1,s_1,0,R)$ means...
- in $s_0$ reading 1: to $s_1$, write 0, move left
* in $s_0$ reading 1: to $s_1$, write 0, move right
- in $s_1$ reading 0: to $s_0$, write 1, move right
- in $s_1$ reading 0: to $s_0$, write 1, move left
> State, read, next, write, move.
:::
::: q 1 (II) Kruskal, Prim, Dijkstra from P (6 marks)
!graph w | P 2 0; Q 0.6 1; R 1.9 1.8; S 3.2 2.6; T 1.6 3.6 | P-Q 4; P-R 2; P-S 8 r; Q-R 3; Q-T 5; R-S 7; R-T 6; S-T 1 |
---
**Keywords:** "weighted graph", "Kruskal" and "Prim" (minimum spanning tree), "Dijkstra from P" (shortest paths from one source), "draw".

**How to solve:**

1. Count the vertices $n$. A spanning tree always has $n-1$ edges. Here $n=5$, so the tree has **4 edges**.
2. **Kruskal**: sort all edges by weight in a table (Sorting, Selected edge, Reason, Weight). Go down the list: take an edge if it makes no cycle, skip it if both ends are already connected. Stop at $n-1$ edges.
3. **Prim**: start at the given vertex. Make a table (Iteration, Tree vertices, Candidate edges, Edge picked). In each row list every edge from a tree vertex to a vertex outside the tree and pick the cheapest. Stop when all vertices are in.
4. Check that Kruskal and Prim give the same total weight.
5. **Dijkstra**: one row per vertex, one column per step. Start with 0 at the source and $\infty$ elsewhere. Each step: take the unvisited vertex with the smallest distance, mark it visited, and update each unvisited neighbour to $\min(\text{old},\ \text{current}+w)$.
6. Read each path backwards from the vertex that gave the last improvement. Draw the tree and the shortest paths.

**Solution:**

**(a) Kruskal.** Edges sorted: 1, 2, 3, 4, 5, 6, 7, 8.

| Sorting | Selected edge | Reason | Weight |
|---|---|---|---|
| (S,T,1) | YES | No cycle | 1 |
| (P,R,2) | YES | No cycle | 2 |
| (Q,R,3) | YES | No cycle | 3 |
| (P,Q,4) | NO | Skipped, cycle (P–R–Q already connected) | - |
| (Q,T,5) | YES | No cycle | 5 |
| (R,T,6) | NO | Skipped, cycle (R–Q–T) | - |
| (R,S,7) | NO | Skipped, cycle (R–Q–T–S) | - |
| (P,S,8) | NO | Skipped, cycle | Tree completed: 4 edges |

MST = {S–T (1), P–R (2), Q–R (3), Q–T (5)}, total $=1+2+3+5=$ **11**.

!graph w | P 2 0; Q 0.6 1; R 1.9 1.8; S 3.2 2.6; T 1.6 3.6 | P-R 2; Q-R 3; Q-T 5; S-T 1 | Minimum spanning tree, weight 11

**(b) Prim from P.**

| Iteration | Tree vertices | Candidate edges | Edge picked |
|---|---|---|---|
| 0 | {P} | (P,R,2) (P,Q,4) (P,S,8) | (P,R,2) |
| 1 | {P,R} | (R,Q,3) (P,Q,4) (R,T,6) (R,S,7) (P,S,8) | (R,Q,3) |
| 2 | {P,R,Q} | (Q,T,5) (R,T,6) (R,S,7) (P,S,8) | (Q,T,5) |
| 3 | {P,R,Q,T} | (T,S,1) (R,S,7) (P,S,8) | (T,S,1) |
| 4 | {P,R,Q,T,S} | – | Done (4 edges added) |

In row 2, (P,Q,4) is no longer a candidate: both ends are already in the tree. MST edges P–R (2), R–Q (3), Q–T (5), T–S (1), total **11**, the same tree as Kruskal. The edge of weight 1 comes last in Prim and first in Kruskal. That is normal.

**(c) Dijkstra from P.** The steps:

1. Initial: P = 0, all others $\infty$. Visit P.
2. From P: Q $=0+4=4$, R $=0+2=2$, S $=0+8=8$. Smallest unvisited: **R = 2**, visit R.
3. Via R: Q $=\min(4,\ 2+3)=4$, S $=\min(8,\ 2+7)=8$, T $=\min(\infty,\ 2+6)=8$. Smallest: **Q = 4**, visit Q.
4. Via Q: T $=\min(8,\ 4+5)=8$. S and T tie at 8. Pick either (here S). Visit S.
5. Via S: T $=\min(8,\ 8+1)=8$. Visit T. All visited, stop.

| Vertex | Initial | From P | Via R | Via Q | Via S |
|---|---|---|---|---|---|
| P | 0 (Visited) | 0 | 0 | 0 | 0 |
| Q | ∞ | 4 | 4 (Visited) | 4 | 4 |
| R | ∞ | 2 (Visited) | 2 | 2 | 2 |
| S | ∞ | 8 | 8 | 8 (Visited) | 8 |
| T | ∞ | ∞ | 8 | 8 | 8 (Visited) |

Results: P→Q = **4** (P→Q), P→R = **2** (P→R), P→S = **8** (P→S), P→T = **8** (P→R→T). Visiting order P, R, Q, S, T. (P, R, Q, T, S is also right, because S and T tie.)

!graph w | P 2 0; Q 0.6 1; R 1.9 1.8; S 3.2 2.6; T 1.6 3.6 | P-Q 4; P-R 2; P-S 8 r; R-T 6 | Shortest paths from P

**Marks**: Kruskal 1.5, Prim 1.5, Dijkstra 2, clear drawings and tables 1. Show the full tables, not only the final tree.
:::
## Question 2
::: q 2 (I) State table and output for 10110010 (8 marks)
!graph state | s0 0 1; s1 1.9 0; s3 3.8 0; s2 5 1; s4 6.6 1.7 | s0-s1 0/0; s1-s0 1/0; s1-s3 0/1; s3-s1 1/1; s3-s2 0/0; s2-s3 1/0; s0-s2 1/1; s2-s4 0/1; s4-s4 1/0; s4-s0 0/1; >s0 |
---
**Keywords:** "state table", "output for" an input string, arrows labelled input/output (a finite-state machine with output).

**How to solve:**

1. Draw the table frame: State, $f$ (next state) for input 0 and 1, $g$ (output) for input 0 and 1. One row per state.
2. For every arrow $s_i\to s_j$ labelled $x/y$: in row $s_i$ write $s_j$ under $f$, input $x$, and $y$ under $g$, input $x$. A loop goes back to the same state.
3. Check: every state has exactly one arrow for input 0 and one for input 1, so no cell is empty or filled twice.
4. Trace in a table (Step, Current state, Input, Next state, Output). Start in $s_0$. For each input symbol read $f$ and $g$ from your table. The next state becomes the current state of the next row.
5. The output string is the output column read from top to bottom. It has the same length as the input.

**Solution:**

Arrows by state: $s_0$: 0/0 to $s_1$, 1/1 to $s_2$. $s_1$: 0/1 to $s_3$, 1/0 to $s_0$. $s_2$: 0/1 to $s_4$, 1/0 to $s_3$. $s_3$: 0/0 to $s_2$, 1/1 to $s_1$. $s_4$: 0/1 to $s_0$, 1/0 loop to $s_4$.

| State | $f$: 0 | $f$: 1 | $g$: 0 | $g$: 1 |
|---|---|---|---|---|
| $s_0$ | $s_1$ | $s_2$ | 0 | 1 |
| $s_1$ | $s_3$ | $s_0$ | 1 | 0 |
| $s_2$ | $s_4$ | $s_3$ | 1 | 0 |
| $s_3$ | $s_2$ | $s_1$ | 0 | 1 |
| $s_4$ | $s_0$ | $s_4$ | 1 | 0 |

Trace of 10110010:

| Step | Current state | Input | Next state | Output |
|---|---|---|---|---|
| 1 | $s_0$ | 1 | $s_2$ | 1 |
| 2 | $s_2$ | 0 | $s_4$ | 1 |
| 3 | $s_4$ | 1 | $s_4$ | 0 |
| 4 | $s_4$ | 1 | $s_4$ | 0 |
| 5 | $s_4$ | 0 | $s_0$ | 1 |
| 6 | $s_0$ | 0 | $s_1$ | 0 |
| 7 | $s_1$ | 1 | $s_0$ | 0 |
| 8 | $s_0$ | 0 | $s_1$ | 0 |

Output string: **11001000**. Marks: table 4, trace 4.
:::
::: q 2 (II) Turing machine (2 marks)
Rules: $(s_0,0,s_1,1,R)$, $(s_0,1,s_2,0,L)$, $(s_0,B,s_3,B,R)$, $(s_1,0,s_0,0,R)$, $(s_1,1,s_1,1,R)$, $(s_1,B,s_3,B,L)$, $(s_2,0,s_2,0,L)$, $(s_2,1,s_0,1,R)$, $(s_2,B,s_3,0,R)$. Tape: … B B 1 0 1 0 1 B …
---
**Keywords:** "five-tuples" $(s,x,s',x',d)$, "tape", "final tape" (a Turing machine trace).

**How to solve:**

1. Read each 5-tuple as (current state, symbol read, next state, symbol written, move L or R).
2. Start in $s_0$ with the head on the first non-blank cell from the left.
3. Each step: find the tuple whose state and symbol match. Write the new symbol, change state, then move one cell.
4. Redraw the tape after every step, with the head marked by [ ] and the state written beside it.
5. When no tuple starts with the current (state, symbol), the machine halts. Write the whole final tape, with the B's around it.

**Solution:**

1. Start, state $s_0$: … B B **[1]** 0 1 0 1 B … The head reads 1.
2. Apply $(s_0,1,s_2,0,L)$: write 0, go to $s_2$, move **left**. State $s_2$: … B **[B]** 0 0 1 0 1 B …
3. The head reads B. Apply $(s_2,B,s_3,0,R)$: write 0, go to $s_3$, move right. State $s_3$: … B 0 **[0]** 0 1 0 1 B …
4. No tuple starts with $s_3$, so the machine **halts**.

Final tape: **… B 0 0 0 1 0 1 B …** Show every step of the trace, not only the final tape.
:::
## Question 3
::: q 3 (I) Induction (6 marks)
Prove $\displaystyle\sum_{i=0}^n(2i+1)^2=\frac{(n+1)(2n+1)(2n+3)}3$ for every nonnegative integer $n$.
---
**Keywords:** "prove" a formula "for every nonnegative integer $n$" with a sum: mathematical induction, starting at $n=0$.

**How to solve:** (the template of Lecture 2, slide 32)

1. Write $P(n)$ and the first value $b$ (here $b=0$, because $n$ is nonnegative).
2. **Basis step**: compute the left side and the right side at $n=b$ and show they are equal.
3. **Inductive hypothesis**: "Assume $P(k)$ is true for an arbitrary integer $k\ge b$", and write $P(k)$ out.
4. Write what you must show: $P(k+1)$, with $k+1$ put in for $n$ on both sides.
5. **Inductive step**: split the sum into (sum up to $k$) + (the term for $i=k+1$), replace the first part by the hypothesis, factor, and reach the right side of $P(k+1)$.
6. Conclusion: "By mathematical induction, $P(n)$ is true for all $n\ge b$."

**Solution:**

Let $P(n)$: $\sum_{i=0}^n(2i+1)^2=\frac{(n+1)(2n+1)(2n+3)}3$.

1. **Basis step** ($n=0$): left side $=(2\cdot0+1)^2=1$. Right side $=\frac{1\cdot1\cdot3}3=1$. Equal, so $P(0)$ is true. (1 mark)
2. **Inductive hypothesis**: assume $P(k)$ is true for an arbitrary integer $k\ge0$: $\sum_{i=0}^k(2i+1)^2=\frac{(k+1)(2k+1)(2k+3)}3$. (1 mark)
3. **To show** $P(k+1)$: $\sum_{i=0}^{k+1}(2i+1)^2=\frac{(k+2)(2k+3)(2k+5)}3$.
4. **Inductive step**: the term for $i=k+1$ is $(2(k+1)+1)^2=(2k+3)^2$. So

$$\sum_{i=0}^{k+1}(2i+1)^2=\underbrace{\frac{(k+1)(2k+1)(2k+3)}3}_{\text{by the hypothesis}}+(2k+3)^2$$

$$=\frac{(2k+3)\big[(k+1)(2k+1)+3(2k+3)\big]}3\quad\text{(take out }(2k+3)\text{)}$$

$$=\frac{(2k+3)\big[2k^2+3k+1+6k+9\big]}3=\frac{(2k+3)(2k^2+9k+10)}3$$

$$=\frac{(2k+3)(k+2)(2k+5)}3\quad\text{since }(k+2)(2k+5)=2k^2+9k+10$$

This is the right side of $P(k+1)$. This completes the inductive step.

5. **Conclusion**: by mathematical induction, the formula is true for every nonnegative integer $n$. (0.5 mark: do not forget to write it)

The inductive step carries the remaining 3.5 marks, so show every line of the algebra.
:::
::: q 3 (II) True or false, with a reason (4 marks)
(a) If $A\subset B$ and $B\subset C$, then $A\subset C$ and $A\ne C$. (b) $R=\{(a,b)\mid a^2=b^2\}$ on the integers is reflexive and symmetric but not transitive. (c) If $|A\times B|=|B\times A|$ then $|A|=|B|$. (d) The empty relation on a non-empty set is symmetric and transitive.
---
**Keywords:** "true or false" with "a reason", and the words subset, reflexive, symmetric, transitive, $A\times B$.

**How to solve:**

1. Write the definition that the statement uses. Subset: every element of $A$ is in $B$. Reflexive: $(a,a)\in R$ for every $a$. Symmetric: $(a,b)\in R\Rightarrow(b,a)\in R$. Transitive: $(a,b)\in R$ and $(b,c)\in R\Rightarrow(a,c)\in R$. Size of a product: $|A\times B|=|A|\cdot|B|$.
2. To show **True**: give a general reason from the definition that works for all elements.
3. To show **False**: give one concrete counterexample and check it (Lecture 2, slide 22).
4. For a relation, test each property separately. An "if" that never starts (no pairs at all) is true (vacuous).
5. Write the verdict and a one-line reason for every part. The question asks for the reason.

**Solution:**

**(a)** Model answer: **False**, because $A=B=C=\{1\}$ satisfies $A\subseteq B$ and $B\subseteq C$ but $A=C$. This reads $\subset$ as "subset, equality allowed".
With $\subset$ as a **proper** subset (Lecture 3, slide 16), it is true: every element of $A$ is in $B$, so in $C$, so $A\subseteq C$. $B$ has an element $z\notin A$, and $z\in C$, so $A\ne C$. Write which meaning you use.

**(b)** **False.** Reflexive: $a^2=a^2$ ✓. Symmetric: $a^2=b^2\Rightarrow b^2=a^2$ ✓. Transitive: $a^2=b^2$ and $b^2=c^2$ give $a^2=c^2$ ✓. For example $(2,-2)$ and $(-2,2)$ give $(2,2)$, which is in $R$. So it **is** transitive, and the statement is false.

**(c)** **False.** $|A\times B|=|A|\cdot|B|=|B|\cdot|A|=|B\times A|$ always. Counterexample: $A=\{1\}$, $B=\{1,2\}$: $|A\times B|=2=|B\times A|$, but $|A|=1\ne2=|B|$.

**(d)** **True.** $R=\emptyset$ has no pairs. Symmetric: "if $(a,b)\in R$ then $(b,a)\in R$" never has a true "if", so it holds. Transitive: the same. (It is **not** reflexive, because the set has an element $a$ and $(a,a)\notin\emptyset$.)
:::
::: watch Part (a) depends on what $\subset$ means
In the lecture slides $A\subset B$ means a **proper** subset ($A\subseteq B$ and $A\ne B$). With that meaning (a) is true. The model answer says false, which only works if $\subset$ allows equality. In the exam write both lines: the counterexample $A=B=C$ for "$\subseteq$", and the proof for proper subsets.
:::
## Question 4
::: q 4 (I) A directed graph (6 marks)
!graph dir | a 0 0; b 2.4 0; c 4.4 0.9; e 0 1.8; d 2.4 1.8; f 1.4 3.2 | a-b; b-a; b-c; c-b; c-c; b-d; d-c; e-a; e-d; e-f; f-e; f-d; f-f |
(a) Strongly connected? (b) Any circuits? (c) Is the underlying undirected graph simple? (d) Adjacency list. (e) Adjacency matrix.
---
**Keywords:** "directed graph", "strongly connected", "circuits", "underlying undirected graph", "simple", "adjacency list", "adjacency matrix".

**How to solve:**

1. First write every edge as an ordered pair $(u,v)$ from the drawing, and count them.
2. **Strongly connected** (Lecture 5, slide 9): there must be a directed path from every vertex to every other vertex. Find the set each vertex can reach by following arrows. If one vertex cannot reach some vertex, the answer is no. (Weakly connected: ignore the arrows and check connected.)
3. **Circuit**: a path that follows the arrows and ends where it started. A loop is a circuit of length 1.
4. **Underlying undirected graph**: remove the arrows. It is **simple** only if it has no loops and no two edges between the same pair.
5. **Adjacency list**: for each vertex, list the end vertices of the edges that start there. **Adjacency matrix**: entry $(i,j)$ = number of edges from $v_i$ to $v_j$, a loop gives 1 on the diagonal. Check: row sums are out-degrees, column sums are in-degrees, both add up to the number of edges (Lecture 4, Theorem 3).

**Solution:**

Edges (13): $(a,b),(b,a),(b,c),(c,b),(c,c),(b,d),(d,c),(e,a),(e,d),(e,f),(f,e),(f,d),(f,f)$.

**(a)** From $a$: $a\to b$, then $b\to a, c, d$, then $c\to b, c$ and $d\to c$. So $a$ reaches only $\{a,b,c,d\}$. None of $a,b,c,d$ has an edge to $e$ or $f$, so there is no path from $a$ to $e$. **Not strongly connected.** (It is weakly connected: without arrows, $e$–$a$ joins the two parts.)

**(b)** **Yes.** For example $a\to b\to a$, $b\to d\to c\to b$, $e\to f\to e$, and the loops at $c$ and $f$.

**(c)** **No.** Without arrows there are loops at $c$ and $f$, and double edges $a$–$b$, $b$–$c$, $e$–$f$. So it is not simple.

**(d)** Adjacency list:

| Vertex | Terminal vertices |
|---|---|
| a | b |
| b | a, c, d |
| c | b, c |
| d | c |
| e | a, d, f |
| f | d, e, f |

**(e)** Order a, b, c, d, e, f:

$$\begin{bmatrix}0&1&0&0&0&0\\1&0&1&1&0&0\\0&1&1&0&0&0\\0&0&1&0&0&0\\1&0&0&1&0&1\\0&0&0&1&1&1\end{bmatrix}$$

Check: row sums (out-degrees) $1+3+2+1+3+3=13$. Column sums (in-degrees) $2+2+3+3+1+2=13$. Both equal the 13 edges ✓
:::
::: watch The model answer and the drawing do not agree
On Moodle the list leaves out $b\to a$, the matrix has edges that are not in the figure, and one listed cycle uses $d\to e$, which does not exist. The answer above follows the drawing. Row sums: $1+3+2+1+3+3=13$ edges ✓
:::
::: q 4 (II) If $n^2+2n$ is divisible by 4 then $n$ is even (4 marks)
(a) contraposition (b) contradiction
---
**Keywords:** "if ... then" about integers, "contraposition", "contradiction", "even", "divisible by 4".

**How to solve:**

1. Name the parts: $p$ = "$n^2+2n$ is divisible by 4", $q$ = "$n$ is even". The statement is $p\to q$.
2. **Contraposition**: write $\neg q\to\neg p$ in words, assume $\neg q$, and prove $\neg p$ directly.
3. **Contradiction** (Lecture 2, slide 19): assume $p$ **and** $\neg q$ together, and reach a statement that is false.
4. For "$n$ is odd" write $n=2k+1$ with $k$ an integer. Expand and write the result as $4(\dots)+r$ to read the remainder.
5. End with the sentence that names the method and the conclusion.

**Solution:**

**(a) By contraposition.** The contrapositive is: if $n$ is odd, then $n^2+2n$ is not divisible by 4.

1. Assume $n$ is odd: $n=2k+1$ for some integer $k$.
2. $n^2+2n=(2k+1)^2+2(2k+1)=4k^2+4k+1+4k+2=4k^2+8k+3=4(k^2+2k)+3$.
3. $k^2+2k$ is an integer, so $n^2+2n$ leaves remainder 3 when divided by 4. It is **not** divisible by 4.
4. The contrapositive is true, so the statement is true. ∎

**(b) By contradiction.**

1. Assume $n^2+2n$ is divisible by 4 **and** $n$ is odd, $n=2k+1$.
2. The same algebra gives $n^2+2n=4(k^2+2k)+3$, which is not divisible by 4.
3. So $n^2+2n$ is divisible by 4 and not divisible by 4: a contradiction.
4. So the assumption "$n$ is odd" is false, and $n$ is even. ∎
:::

=== mids | exam | Midterms, solved | Fall 2026, Spring 2026 and two from Fall 2025 | Midterm exams with model answers, checked
## Fall 2026 (this semester, 20 marks)
::: q Q1 (I) If $x$ is irrational, then $5x-4$ is irrational (3 marks)
By contradiction.
---
**Keywords:** "irrational", "if ... then", "by contradiction".

**How to solve:** (Lecture 2, slide 19)

1. Write "Proof by contradiction". Name $p$ (the "if" part) and $q$ (the "then" part).
2. Assume $p$ **and** $\neg q$ at the same time.
3. Use the definition: a number is rational if it equals $\frac ab$ with integers $a,b$ and $b\ne0$.
4. Solve for the other quantity and show it is also a ratio of integers with a nonzero bottom.
5. That contradicts $p$. Conclude that $q$ is true.

**Solution:**

1. Proof by contradiction. Suppose $x$ is irrational **and** $5x-4$ is rational.
2. Then $5x-4=\frac pq$ for some integers $p,q$ with $q\ne0$.
3. Add 4: $5x=\frac pq+4=\frac{p+4q}q$. Divide by 5: $x=\frac{p+4q}{5q}$.
4. $p+4q$ and $5q$ are integers and $5q\ne0$, so $x$ is **rational**.
5. This contradicts "$x$ is irrational". So $5x-4$ is irrational. ∎

Marks: say "by contradiction" 0.5, assumption 0.5, algebra 0.5, contradiction 1, conclusion 0.5.
:::
::: q Q1 (II) Translate (2 marks)
$a$: thermostat on, $b$: window open, $c$: energy saving active. (1) The window being open and the thermostat being on is sufficient for energy saving. (2) The thermostat is on but energy saving is not active. (3) Energy saving is active iff the window is open or the thermostat is off. (4) The window is open, the thermostat is on, and energy saving is not active.
---
**Keywords:** "sufficient for", "but", "iff", "or", "not", "and".

**How to solve:** (Lecture 1, slides 26, 32 and 40)

1. Use the letters you are given. Do not make new ones.
2. Find the connective words: "and", "but" → $\land$. "or" → $\lor$. "not", "off" → $\neg$. "iff" → $\leftrightarrow$.
3. "$p$ is sufficient for $q$", "if $p$ then $q$", "$p$ only if $q$", "$q$ is necessary for $p$" → $p\to q$. The sufficient part goes on the **left**.
4. Put brackets around each side of $\to$ and $\leftrightarrow$.

**Solution:**

1. "Window open and thermostat on" is the sufficient part, so it is on the left: **$(b\land a)\to c$**.
2. "but" means "and": **$a\land\neg c$**.
3. "iff" is $\leftrightarrow$, "thermostat off" is $\neg a$: **$c\leftrightarrow(b\lor\neg a)$**.
4. Three facts joined by "and": **$b\land a\land\neg c$**.

The 2 marks cover all four sentences, so give every one.
:::
::: q Q1 (III) Represent the graph (3 marks)
!graph | a 0 0; b 2.4 0; d 0 2; c 2.4 2 | a-a; a-b; a-b; a-d; b-c; b-d; c-c; c-d; c-d; d-d |
---
**Keywords:** "represent" a graph that has loops and multiple edges (a pseudograph): adjacency list, adjacency matrix, incidence matrix.

**How to solve:** (Lecture 4, slides 32 to 37)

1. Name the edges $e_1,e_2,\dots$ in a fixed order and write that order down.
2. **Adjacency list**: for each vertex, list its neighbours. A loop puts the vertex in its own list.
3. **Adjacency matrix**: entry $(i,j)$ = number of edges between $v_i$ and $v_j$. A loop gives 1 on the diagonal. The matrix is symmetric.
4. **Incidence matrix**: rows are vertices, columns are edges. Put 1 where the edge touches the vertex. A loop gives a single 1 in its column.
5. Check: each normal column has two 1s, each loop column one 1. The degrees add up to twice the number of edges.

**Solution:**

Edges: $e_1$ = loop at a, $e_2,e_3$ = a–b, $e_4$ = a–d, $e_5$ = b–c, $e_6$ = b–d, $e_7$ = loop at c, $e_8,e_9$ = c–d, $e_{10}$ = loop at d. (10 edges.)

Adjacency list:

| Vertex | Adjacent vertices |
|---|---|
| a | a, b, d |
| b | a, c, d |
| c | b, c, d |
| d | a, b, c, d |

Adjacency matrix (order a, b, c, d):

$$\begin{bmatrix}1&2&0&1\\2&0&1&1\\0&1&1&2\\1&1&2&1\end{bmatrix}$$

Incidence matrix:

$$\begin{array}{c|cccccccccc}&e_1&e_2&e_3&e_4&e_5&e_6&e_7&e_8&e_9&e_{10}\\\hline a&1&1&1&1&0&0&0&0&0&0\\b&0&1&1&0&1&1&0&0&0&0\\c&0&0&0&0&1&0&1&1&1&0\\d&0&0&0&1&0&1&0&1&1&1\end{array}$$

Check: degrees (a loop counts 2) are $\deg a=2+2+1=5$, $\deg b=2+1+1=4$, $\deg c=1+2+2=5$, $\deg d=1+1+2+2=6$. Sum $20=2\times10$ edges ✓
:::
::: q Q1 (IV) True or false (2 marks)
(1) "$p$ only if $q$" means $q\to p$. (2) $a_n=a_{n-1}+2a_{n-2}$ with $a_0=1,a_1=2$ gives 1, 2, 4, 10. (3) $A\times B=B\times A$. (4) Every tree is bipartite.
---
**Keywords:** "true or false", "only if", a recurrence relation with first terms, Cartesian product, tree, bipartite.

**How to solve:**

1. Go back to the definition behind each statement.
2. For a recurrence, compute the terms one by one from the given first terms. Never guess.
3. To show **False**, give one small counterexample.
4. To show **True**, give a short reason that works for every case.

**Solution:**

1. **False.** "$p$ only if $q$" means $p\to q$ (Lecture 1, slide 26). $q\to p$ is its converse.
2. **False.** $a_2=a_1+2a_0=2+2\cdot1=4$. $a_3=a_2+2a_1=4+2\cdot2=8$. The terms are 1, 2, 4, **8**, not 10.
3. **False.** $A=\{1\},B=\{2\}$: $A\times B=\{(1,2)\}$ but $B\times A=\{(2,1)\}$, and $(1,2)\ne(2,1)$.
4. **True.** A tree has no cycles, so no odd cycle. Pick any vertex as root and colour the levels red, blue, red, ... Every edge joins level $k$ and level $k+1$, so it joins two colours.
:::
::: q Q2 (I) Isomorphic? Bipartite? (5 marks)
!graph | u1 0 0.6; u2 1 0.6; u3 2 0.6; u4 2 -0.3; u5 3 0.6; u6 4 0.6; u7 4.8 0; u8 4.8 1.2 | u1-u2; u2-u3; u3-u4; u3-u5; u5-u6; u6-u7; u6-u8 | 2(a)
!graph | v1 0 0.6; v2 1 0.6; v3 2 0.6; v4 2 -0.3; v5 2 1.5; v6 3 0.6; v7 4 0.6; v8 5 0.6 | v1-v2; v2-v3; v3-v4; v3-v5; v3-v6; v6-v7; v7-v8 | 2(b)
!graph | v1 1.2 0; v2 0 1; v3 1.6 1; v4 1.2 2; v5 2.8 1 | v1-v2; v1-v3; v1-v5; v2-v3; v2-v4; v3-v4; v4-v5 | 3(c)
!graph | u3 0 0; u4 2 0; u1 0 2; u2 2 2; u5 1 1 | u3-u4; u4-u2; u2-u1; u1-u3; u3-u5; u5-u1; u5-u2 | 3(d)
---
**Keywords:** "isomorphic", "bipartite", two pairs of graphs.

**How to solve:** (Lecture 4, slides 25, 26, 38 and 39)

1. Count vertices and edges in both graphs. If they differ: not isomorphic.
2. Write the degree of every vertex and sort the degree lists. If they differ: not isomorphic.
3. If they agree: match vertices of equal degree (and equal neighbour degrees), write the function $f$, then check **every** edge: $u v$ is an edge exactly when $f(u)f(v)$ is an edge.
4. Bipartite: colour one vertex red, its neighbours blue, their neighbours red, and so on. If two neighbours get the same colour (for example inside a triangle), it is not bipartite. Otherwise give the two sets.
5. A tree is always bipartite. A graph with a triangle is never bipartite.

**Solution:**

**Pair 2(a), 2(b).**

1. Both have 8 vertices and 7 edges, and both are connected, so both are trees.
2. Degrees of 2(a): $u_3=3$, $u_6=3$, $u_2=2$, $u_5=2$, $u_1=u_4=u_7=u_8=1$. Sorted: 3, 3, 2, 2, 1, 1, 1, 1.
3. Degrees of 2(b): $v_3=4$, $v_2=v_6=v_7=2$, $v_1=v_4=v_5=v_8=1$. Sorted: **4**, 2, 2, 2, 1, 1, 1, 1.
4. 2(b) has a vertex of degree 4 and 2(a) has none: **not isomorphic**.
5. Both are trees, so both are **bipartite**. 2(a): $\{u_1,u_3,u_6\}$ and $\{u_2,u_4,u_5,u_7,u_8\}$. 2(b): $\{v_1,v_3,v_7\}$ and $\{v_2,v_4,v_5,v_6,v_8\}$.

**Pair 3(c), 3(d).**

1. Both have 5 vertices and 7 edges.
2. Degrees of 3(c): $v_1=v_2=v_3=v_4=3$, $v_5=2$. Degrees of 3(d): $u_1=u_2=u_3=u_5=3$, $u_4=2$. Same list 3, 3, 3, 3, 2.
3. The degree-2 vertices must match: $v_5\to u_4$. Their neighbours $v_1,v_4$ go to $u_3,u_2$. The rest: $v_2\to u_1$, $v_3\to u_5$.
4. Check all 7 edges with $f$: $v_1\to u_3,\ v_2\to u_1,\ v_3\to u_5,\ v_4\to u_2,\ v_5\to u_4$.

| Edge in 3(c) | Image | Edge in 3(d)? |
|---|---|---|
| $v_1v_2$ | $u_3u_1$ | yes |
| $v_1v_3$ | $u_3u_5$ | yes |
| $v_1v_5$ | $u_3u_4$ | yes |
| $v_2v_3$ | $u_1u_5$ | yes |
| $v_2v_4$ | $u_1u_2$ | yes |
| $v_3v_4$ | $u_5u_2$ | yes |
| $v_4v_5$ | $u_2u_4$ | yes |

All 7 edges map to edges, and $f$ is one-to-one and onto: **isomorphic**.

5. Bipartite? 3(c) has the triangle $v_1v_2v_3$. Colour $v_1$ red, $v_2$ blue; $v_3$ is next to both, so it has no colour left. **Not bipartite.** The same for 3(d) with the triangle $u_1u_3u_5$.
:::
::: q Q2 (II) Induction (5 marks)
The sum of odd squares, the same as the Fall 2025 final.
---
**Keywords:** "prove" a sum formula "for every nonnegative integer $n$": mathematical induction from $n=0$.

**How to solve:** (Lecture 2, slide 32)

1. Write $P(n)$ and the start value (here $n=0$).
2. **Basis step**: check both sides at the start value.
3. **Inductive hypothesis**: assume $P(k)$ for an arbitrary $k\ge0$ and write it out.
4. Write $P(k+1)$, the target.
5. **Inductive step**: sum up to $k+1$ = (sum up to $k$) + last term. Use the hypothesis, factor, reach the target.
6. Conclusion sentence.

**Solution:** Prove $\sum_{i=0}^n(2i+1)^2=\frac{(n+1)(2n+1)(2n+3)}3$.

1. **Basis step** ($n=0$): left $=1^2=1$, right $=\frac{1\cdot1\cdot3}3=1$ ✓
2. **Inductive hypothesis**: assume $\sum_{i=0}^k(2i+1)^2=\frac{(k+1)(2k+1)(2k+3)}3$ for an arbitrary $k\ge0$.
3. **To show**: $\sum_{i=0}^{k+1}(2i+1)^2=\frac{(k+2)(2k+3)(2k+5)}3$.
4. **Inductive step**: $\sum_{i=0}^{k+1}(2i+1)^2=\frac{(k+1)(2k+1)(2k+3)}3+(2k+3)^2=\frac{(2k+3)\left[(k+1)(2k+1)+3(2k+3)\right]}3$
5. $=\frac{(2k+3)(2k^2+9k+10)}3=\frac{(k+2)(2k+3)(2k+5)}3$ ✓ This completes the inductive step.
6. **Conclusion**: by mathematical induction the formula holds for all $n\ge0$. ∎

Full working with every line: [Final exam, question 3](#final25). It was asked twice, so learn it by heart.
:::

## Spring 2026 (20 marks)
::: q Translate, prove, choose
(1) The engine runs ($x$), the door is closed ($y$) and the belt is fastened ($z$). (2) For the engine to run it is necessary that the door is closed. (3) Belt fastened and door closed is sufficient for the engine to run. (4) The engine runs iff the door is closed or the belt is fastened.
---
**Keywords:** "necessary", "sufficient", "iff", "or", "and".

**How to solve:** (Lecture 1, slides 26 and 40)

1. Use the given letters.
2. "and" → $\land$, "or" → $\lor$, "iff" → $\leftrightarrow$.
3. "$q$ is necessary for $p$" → $p\to q$: the necessary part goes on the **right**.
4. "$p$ is sufficient for $q$" → $p\to q$: the sufficient part goes on the **left**.
5. Bracket each side of an arrow.

**Solution:**

1. Three facts joined by "and": **$x\land y\land z$**.
2. "Door closed" is necessary for "engine runs", so it goes on the right: **$x\to y$**.
3. "Belt fastened and door closed" is sufficient, so it goes on the left: **$(z\land y)\to x$**.
4. **$x\leftrightarrow(y\lor z)$**.
:::
::: q Induction: $\sum_{i=1}^ni^3=\left(\frac{n(n+1)}2\right)^2$ (6 marks)
---
**Keywords:** "induction", a sum formula for positive integers $n$ (start at $n=1$).

**How to solve:** (Lecture 2, slide 32)

1. Write $P(n)$ and the start value $n=1$.
2. **Basis step**: check both sides at $n=1$.
3. **Inductive hypothesis**: assume $P(k)$ for an arbitrary $k\ge1$.
4. Write the target $P(k+1)$.
5. **Inductive step**: add the term $(k+1)^3$ to the hypothesis, take out the common factor $(k+1)^2$, and reach the target.
6. Conclusion sentence.

**Solution:**

Let $P(n)$: $\sum_{i=1}^ni^3=\frac{n^2(n+1)^2}4$.

1. **Basis step** ($n=1$): left $=1^3=1$. Right $=\left(\frac{1\cdot2}2\right)^2=1$ ✓
2. **Inductive hypothesis**: assume $\sum_{i=1}^ki^3=\frac{k^2(k+1)^2}4$ for an arbitrary integer $k\ge1$.
3. **To show**: $\sum_{i=1}^{k+1}i^3=\frac{(k+1)^2(k+2)^2}4$.
4. **Inductive step**:

$$\sum_{i=1}^{k+1}i^3=\frac{k^2(k+1)^2}4+(k+1)^3\quad\text{(hypothesis)}$$

$$=\frac{(k+1)^2\left[k^2+4(k+1)\right]}4\quad\text{(take out }(k+1)^2\text{)}$$

$$=\frac{(k+1)^2(k^2+4k+4)}4=\frac{(k+1)^2(k+2)^2}4$$

This is $P(k+1)$. This completes the inductive step.

5. **Conclusion**: by mathematical induction, $P(n)$ is true for every positive integer $n$. ∎
:::
::: q Graph with loops and multiple edges (4 marks)
!graph | a 0 0; b 2.4 0; c 0 2; d 2.4 2 | a-a; a-b; a-b; a-c; b-b; b-d; b-d; c-d; c-d; d-d |
---
**Keywords:** loops, multiple edges (a pseudograph), adjacency list, adjacency matrix, incidence matrix.

**How to solve:** (Lecture 4, slides 32 to 37)

1. Number the edges $e_1,e_2,\dots$ and write the order down.
2. Adjacency list: neighbours of each vertex (a loop lists the vertex itself).
3. Adjacency matrix: entry = number of edges between the two vertices, a loop = 1 on the diagonal.
4. Incidence matrix: 1 where an edge touches a vertex. A loop column has a single 1.
5. Check the degree sum is twice the number of edges.

**Solution:**

Edges: $e_1$ = loop at a, $e_2,e_3$ = a–b, $e_4$ = a–c, $e_5$ = loop at b, $e_6,e_7$ = b–d, $e_8,e_9$ = c–d, $e_{10}$ = loop at d. (10 edges.)

Adjacency list:

| Vertex | Adjacent vertices |
|---|---|
| a | a, b, c |
| b | a, b, d |
| c | a, d |
| d | b, c, d |

Adjacency matrix (order a, b, c, d):

$$\begin{bmatrix}1&2&1&0\\2&1&0&2\\1&0&0&2\\0&2&2&1\end{bmatrix}$$

Incidence matrix:

$$\begin{array}{c|cccccccccc}&e_1&e_2&e_3&e_4&e_5&e_6&e_7&e_8&e_9&e_{10}\\\hline a&1&1&1&1&0&0&0&0&0&0\\b&0&1&1&0&1&1&1&0&0&0\\c&0&0&0&1&0&0&0&1&1&0\\d&0&0&0&0&0&1&1&1&1&1\end{array}$$

Check: $\deg a=2+2+1=5$, $\deg b=2+2+2=6$, $\deg c=1+2=3$, $\deg d=2+2+2=6$. Sum $20=2\times10$ ✓

(The same figure was in the ECE midterm of Fall 2025.)
:::
::: q Isomorphic? Bipartite? (4 marks)
!graph | u1 0 0; u2 2 0; u3 3 1.2; u4 2 2.4; u5 0 2.4; u6 1 1.2 | u1-u2; u1-u6; u1-u5; u2-u6; u2-u3; u3-u4; u4-u5; u5-u6 | Figure 2
!graph | v1 0 0; v2 1.8 0; v6 0 1.3; v3 1.8 1.3; v5 0 2.5; v4 1.8 2.5 | v1-v2; v1-v6; v2-v6; v2-v3; v6-v3; v3-v4; v6-v5; v5-v4 | Figure 3
---
**Keywords:** "isomorphic", "bipartite".

**How to solve:** (Lecture 4, slides 25, 38 and 39)

1. Count vertices and edges.
2. Write every degree and compare the sorted lists. Different lists: not isomorphic.
3. Same lists: build a mapping and check every edge.
4. Bipartite: try to colour with two colours. A triangle makes it impossible.

**Solution:**

1. Both have 6 vertices and 8 edges.
2. Figure 2: $u_1=3$ ($u_2,u_5,u_6$), $u_2=3$ ($u_1,u_3,u_6$), $u_5=3$ ($u_1,u_4,u_6$), $u_6=3$ ($u_1,u_2,u_5$), $u_3=2$, $u_4=2$. Sorted: 3, 3, 3, 3, 2, 2.
3. Figure 3: $v_6=4$ ($v_1,v_2,v_3,v_5$), $v_2=3$, $v_3=3$, $v_1=2$, $v_4=2$, $v_5=2$. Sorted: **4**, 3, 3, 2, 2, 2.
4. The degree lists differ: **not isomorphic.**
5. Figure 2 has the triangle $u_1u_2u_6$ and Figure 3 has the triangle $v_1v_2v_6$. A triangle cannot be coloured with two colours, so both are **not bipartite**.
:::
::: q The product of a nonzero rational and an irrational is irrational (2 marks)
---
**Keywords:** "rational", "irrational", "product": proof by contradiction.

**How to solve:** (Lecture 2, slide 19)

1. Name the numbers: $r$ rational and nonzero, $s$ irrational.
2. Assume the opposite of the conclusion: $rs$ is rational.
3. Write each rational number as a ratio of integers with a nonzero bottom.
4. Solve for $s$ and show it is a ratio of integers. That contradicts "$s$ is irrational".

**Solution:**

1. Suppose $r=\frac ab$ with integers $a\ne0$, $b\ne0$, $s$ is irrational, and $rs=\frac pq$ is rational ($q\ne0$).
2. Divide by $r$ (allowed, because $r\ne0$): $s=\frac pq\cdot\frac ba=\frac{pb}{qa}$.
3. $pb$ and $qa$ are integers and $qa\ne0$, so $s$ is rational. This contradicts "$s$ is irrational".
4. So $rs$ is irrational. ∎
:::

## Fall 2025 (two versions)
::: q CSE version: home security (6 marks) and $5n+2$ (4 marks)
Prove: if $5n+2$ is even, then $n$ is even, by contraposition and by contradiction.
---
**Keywords:** security system with rules and observations (fault diagnosis), and "if ... then ... even" with "contraposition" and "contradiction".

**How to solve the security part:** (Lecture 1, slides 51 to 54)

1. Name the variables. Write every rule as an implication.
2. Write the observations as T or F.
3. Go rule by rule: a true left side forces a true right side.
4. Find what the observations break or leave unexplained. That points to the faulty part.

**How to solve the proof part:**

1. Contraposition: prove "if $n$ is odd then $5n+2$ is odd".
2. Contradiction: assume "$5n+2$ is even" **and** "$n$ is odd", reach an impossible line.
3. Odd means $n=2k+1$. Write the result as $2(\dots)+1$ to show it is odd.

**Solution, security part** (full text in the [fault diagnosis sheet](#prac2), problem 3):

1. Rules: $(M_1\lor M_2)\to A$, $(\neg D_1\land\neg D_2)\to\neg A$, $(D_1\land(M_1\lor M_2))\to C$, $\neg A\to\neg C$.
2. Observed: no motion, D1 open, D2 closed, alarm on, camera off.
3. Rule 1: left side F, so nothing should switch the alarm on. Rule 2: D1 is open, so it does not force the alarm off. Rule 3: no motion, so camera off is right. Rule 4: the alarm is on, so it asks nothing.
4. No rule is broken, but **nothing explains why the alarm is on**. Several failures fit: a motion detector that missed a movement, faulty alarm logic, a door sensor wired to the alarm, or an earlier event not reset.

**Solution, proof part:**

1. **Contraposition.** Assume $n$ is odd: $n=2k+1$. Then $5n+2=5(2k+1)+2=10k+7=2(5k+3)+1$, which is odd. So "if $n$ is odd then $5n+2$ is odd" is true, and so is the original statement.
2. **Contradiction.** Suppose $5n+2$ is even **and** $n$ is odd, $n=2k+1$. The same line gives $5n+2=2(5k+3)+1$: odd. It is even and odd at once: impossible. So $n$ is even. ∎
:::
::: q CSE version: are these trees isomorphic? (6 marks)
!graph | u1 0 1; u2 1 1; u3 2 1; u4 3 1; u5 4 1; u6 1 0; u7 2 0; u8 1 2; u9 2 2; u10 3 2 | u1-u2; u2-u3; u3-u4; u4-u5; u2-u6; u2-u8; u3-u7; u3-u9; u4-u10 | Figure 2
!graph | v1 0 1; v2 1 1; v3 2 1; v4 3 1; v5 4 1; v6 1 0; v7 3 0; v8 1 2; v9 2 2; v10 3 2 | v1-v2; v2-v3; v3-v4; v4-v5; v2-v6; v2-v8; v4-v7; v4-v10; v3-v9 | Figure 3
---
**Keywords:** "trees", "isomorphic" (and the course also asks "bipartite" for every pair).

**How to solve:** (Lecture 4, slides 38 and 39)

1. Count vertices and edges. A tree with $n$ vertices has $n-1$ edges.
2. Compare the sorted degree lists.
3. If they are equal, do not stop. Look at **who is next to whom**: for example, are the two highest-degree vertices adjacent in both graphs?
4. A mapping must keep every edge. One edge that has no image proves "not isomorphic".
5. Trees are bipartite: give the two colour sets.

**Solution:**

1. Both: 10 vertices and 9 edges, both trees.
2. Figure 2 degrees: $u_2=4$ ($u_1,u_3,u_6,u_8$), $u_3=4$ ($u_2,u_4,u_7,u_9$), $u_4=3$ ($u_3,u_5,u_{10}$), the other 7 vertices have degree 1.
3. Figure 3 degrees: $v_2=4$ ($v_1,v_3,v_6,v_8$), $v_4=4$ ($v_3,v_5,v_7,v_{10}$), $v_3=3$ ($v_2,v_4,v_9$), the other 7 have degree 1.
4. Same list 4, 4, 3, 1, 1, 1, 1, 1, 1, 1. Now look at the two vertices of degree 4. In Figure 2, $u_2$ and $u_3$ are **adjacent**. In Figure 3, $v_2$ and $v_4$ are **not adjacent** ($v_3$ is between them).
5. An isomorphism must send the degree-4 vertices to the degree-4 vertices, so the edge $u_2u_3$ would need an edge $v_2v_4$. There is none. **Not isomorphic.**
6. Both are trees, so both are **bipartite**: $\{u_1,u_3,u_5,u_6,u_8,u_{10}\}$ and $\{u_2,u_4,u_7,u_9\}$. $\{v_1,v_3,v_5,v_6,v_7,v_8,v_{10}\}$ and $\{v_2,v_4,v_9\}$.
:::
::: watch The model answer says "isomorphic". It is wrong.
It stops after matching the degree lists. Its mapping sends $u_2,u_3$ to $v_2,v_4$: the edge $u_2u_3$ would need an edge $v_2v_4$, and there is none. In the exam always check the edges of your mapping.
:::
::: q ECE version: two lights (6 marks)
(1) Power on → junction box has power. (2) T1 closed and junction powered → light A gets power. (3) A powered and not faulty → A is lit. (4) T2 closed → light B gets power. (5) B powered and not faulty → B is lit. Observed: power on, T1 and T2 closed, A lit, B dark. Find the fault and the minimum number of components to check.
---
**Keywords:** rules about power and lights, "observed", "find the fault", "minimum number of components to check" (fault diagnosis).

**How to solve:** (Lecture 1, slides 51 to 55)

1. Name a variable for every part and write each rule as an implication.
2. Write the observations as T or F.
3. Fire the rules in order: a true left side makes the right side true.
4. Where a rule says "lit" but you observe "dark", its left side must be false. The only part left that can be false is the "not faulty" assumption: that part is broken.
5. Minimum check: only the parts that are not already proved to work.

**Solution:**

1. Variables: $P$ power on, $J$ junction has power, $T_1,T_2$ closed, $A_p,B_p$ light gets power, $F_A,F_B$ light faulty, $A_l,B_l$ lit.
2. Rules: $P\to J$, $(T_1\land J)\to A_p$, $(A_p\land\neg F_A)\to A_l$, $T_2\to B_p$, $(B_p\land\neg F_B)\to B_l$.
3. Observations: $P=T$, $T_1=T$, $T_2=T$, $A_l=T$, $B_l=F$.
4. Light A: $P=T$ gives $J=T$, then $T_1\land J$ gives $A_p=T$. A is lit, so everything on A's side works.
5. Light B: $T_2=T$ gives $B_p=T$. But $B_l=F$, so $B_p\land\neg F_B$ must be F. $B_p$ is T, so $\neg F_B=F$: $F_B=T$.
6. **Light B is faulty.** Minimum to check: **1 component**, light B. A being lit already proves the power, the junction box and T1.
:::

=== quizzes | exam | Quizzes, solved | Fall 2026 and Spring 2026 | Quiz 1 (A, B, C), Quiz 1 compensation, Quiz 2
## Fall 2026, Quiz 1: proofs and sets
::: q Contraposition
(A) If $5n+1$ is even then $n$ is odd. (B) If $3n+1$ is even then $n$ is odd. (C) If 5 divides $n^2$ then 5 divides $n$.
---
**Keywords:** "if ... then ..." about an integer $n$, and the box title "contraposition". Prove $\neg q\to\neg p$ instead of $p\to q$ (they are equivalent).

**How to solve:**

1. Name the parts: $p$ is the "if" part, $q$ is the "then" part.
2. Write the contrapositive: "if not $q$, then not $p$".
3. Turn "not $q$" into a formula: even is $n=2k$, odd is $n=2k+1$, "5 does not divide $n$" is $n=5k+r$ with $r=1,2,3,4$.
4. Put it into the expression and simplify until it has the form of "not $p$" (for example $2(\dots)+1$ is odd).
5. Conclude: $\neg q\to\neg p$ is true, so $p\to q$ is true.

**Solution:**

(A) $p$: $5n+1$ is even. $q$: $n$ is odd. Contrapositive: if $n$ is even, then $5n+1$ is odd.
Let $n=2k$. Then $5n+1=10k+1=2(5k)+1$, which is **odd**. So $\neg q\to\neg p$ holds, and the statement is proved.

(B) Contrapositive: if $n$ is even, then $3n+1$ is odd.
Let $n=2k$. Then $3n+1=6k+1=2(3k)+1$, which is **odd**. Proved.

(C) Contrapositive: if 5 does not divide $n$, then 5 does not divide $n^2$.
Let $n=5k+r$ with $r\in\{1,2,3,4\}$. Then $n^2=25k^2+10kr+r^2=5(5k^2+2kr)+r^2$.
$r^2=1,4,9,16$, which leave remainders $1,4,4,1$ when divided by 5. So $n^2$ leaves remainder 1 or 4, **never 0**. 5 does not divide $n^2$. Proved.
:::
::: q Contradiction
(A) If 4 divides $n^2$ then $n$ is even. (B) If 3 divides $n^2$ then 3 divides $n$. (C) If $n$ is even then $n^2+1$ is odd.
---
**Keywords:** "prove by contradiction" (the box title). Assume the "if" part is true and the "then" part is false, and reach something impossible.

**How to solve:**

1. Write the statement as $p\to q$.
2. Assume $p$ and $\neg q$ are both true (lecture 2, slide 19).
3. Write $\neg q$ as a formula ($n=2k+1$, $n=3k+1$ or $3k+2$, ...).
4. Simplify until you get a fact that contradicts $p$ (or contradicts your own assumption).
5. Say "this is a contradiction", so $\neg q$ is false and $q$ is true.

**Solution:**

(A) Assume 4 divides $n^2$ and $n$ is odd, $n=2k+1$.
$n^2=4k^2+4k+1=4(k^2+k)+1$. This leaves remainder 1 when divided by 4, so 4 does **not** divide $n^2$. This contradicts "4 divides $n^2$". So $n$ is even.

(B) Assume 3 divides $n^2$ and 3 does not divide $n$. Then $n=3k+1$ or $n=3k+2$.
$(3k+1)^2=9k^2+6k+1=3(3k^2+2k)+1$.
$(3k+2)^2=9k^2+12k+4=3(3k^2+4k+1)+1$.
Both leave remainder 1, so 3 does **not** divide $n^2$. Contradiction. So 3 divides $n$.

(C) Assume $n$ is even and $n^2+1$ is even (not odd). Let $n=2k$.
$n^2+1=4k^2+1=2(2k^2)+1$, which is **odd**. This contradicts "$n^2+1$ is even". So $n^2+1$ is odd.
:::
::: q Counterexamples and induction
Disprove: (A) $n^2\ge n+1$ for all positive $n$. (B) Every positive integer is a perfect square. (C) Every positive integer is prime. Prove: (A) $1+3+\dots+(2n-1)=n^2$ (B) $2+4+\dots+2n=n(n+1)$ (C) $3^n\ge2n+1$
---
**Keywords:** "disprove", "for all", "every": one counterexample is enough. "Prove" a formula for all positive $n$ (a sum or an inequality): mathematical induction.

**How to solve:**

Counterexample (lecture 2, slide 22):

1. The claim says "for all" or "every". To disprove it you need only **one** value where it fails.
2. Try small values first: $n=1,2,3,\dots$
3. Plug the value in and show clearly that the statement is false there.

Induction (lecture 2, slide 32 template):

1. Write $P(n)$. **Basis step:** check $P(1)$ (left side = right side, or the inequality holds).
2. **Inductive hypothesis:** assume $P(k)$ is true for an arbitrary $k\ge1$.
3. Write what $P(k+1)$ says (the target).
4. Start from the left side of $P(k+1)$. Replace the part that is $P(k)$ by the hypothesis. Simplify to the right side.
5. Conclude: by mathematical induction, $P(n)$ is true for all $n\ge1$.

**Solution:**

Counterexamples:

1. (A) $n=1$: $n^2=1$ and $n+1=2$. $1\ge2$ is **false**.
2. (B) $n=2$: $1^2=1$ and $2^2=4$, so no integer squares to 2. **2 is not a perfect square.**
3. (C) $n=1$ is **not prime** (a prime must be greater than 1). $n=4=2\cdot2$ also works.

Induction (A): $P(n)$: $1+3+\dots+(2n-1)=n^2$.

1. Basis: $n=1$: left $=1$, right $=1^2=1$ ✓.
2. Hypothesis: $1+3+\dots+(2k-1)=k^2$.
3. Target: $1+3+\dots+(2k-1)+(2k+1)=(k+1)^2$.
4. Left $=k^2+(2k+1)=k^2+2k+1=(k+1)^2$ ✓.
5. So $P(n)$ is true for all $n\ge1$.

Induction (B): $P(n)$: $2+4+\dots+2n=n(n+1)$.

1. Basis: $n=1$: left $=2$, right $=1\cdot2=2$ ✓.
2. Hypothesis: $2+4+\dots+2k=k(k+1)$.
3. Target: $2+4+\dots+2k+2(k+1)=(k+1)(k+2)$.
4. Left $=k(k+1)+2(k+1)=(k+1)(k+2)$ ✓ (take out the common factor $k+1$).
5. So $P(n)$ is true for all $n\ge1$.

Induction (C): $P(n)$: $3^n\ge2n+1$.

1. Basis: $n=1$: $3^1=3\ge2(1)+1=3$ ✓.
2. Hypothesis: $3^k\ge2k+1$.
3. Target: $3^{k+1}\ge2(k+1)+1=2k+3$.
4. $3^{k+1}=3\cdot3^k\ge3(2k+1)=6k+3\ge2k+3$, because $4k\ge0$ ✓.
5. So $P(n)$ is true for all $n\ge1$.
:::
::: mcq
Q: $|S|=3$. $|\mathcal P(S)|=$
- 3
- 6
* 8
- 9
> $2^3$.
Q: Which is always true?
- $A\cup B=A\cap B$
- $A-(A-B)=A-B$
* $A\cap B\subseteq A$
- $A\cup\overline A=A$
> $A-(A-B)$ is $A\cap B$.
Q: Which is always true?
- $A\cup(A\cap B)=A\cap B$
* $A\cap(A\cup B)=A$
- $A-(A\cap B)=A\cap B$
- $A\cup\overline A=A$
> Absorption law.
Q: Always true for any sets?
- $A\cap\overline B=B\cap\overline A$
* $A-B=A\cap\overline B$
- $A\cup B=A\cap B$
- $A-B=B-A$
> The definition of difference.
Q: Which is **not** a subset of $\{a,b,c\}$?
* $\{a,d\}$
- $\{a,c\}$
- $\varnothing$
- $\{a,b,c\}$
> $d$ is not in the set.
:::
## Fall 2026, Quiz 2: graphs and machines
::: q Part 1: MST and Dijkstra from P
The five MST edges are QT 1, QS 2, RS 3, SU 4, PQ 5. The other edges are heavier: ST 6, PR 7, QR 10 and TU. Find the first rejected edge, the MST weight, Prim's order from P and the shortest path from P to U.
---
**Keywords:** "rejected edge" and "MST weight" (Kruskal), "Prim's order from P" (Prim), "shortest path from P to U" (Dijkstra). The weight of TU is not given here. We only use that it is heavier than 5.

**How to solve:**

1. Kruskal: sort the edges, take each one that makes no cycle, write "NO, cycle" for the others. The first "NO" is the first rejected edge. Stop at $n-1$ edges and add.
2. Prim: start the tree at P. Each step list the edges from the tree to the outside and take the smallest. The order of the picked edges is Prim's order.
3. Dijkstra: table with 0 at P and ∞ elsewhere. From the current vertex, update each unvisited neighbour if (distance + weight) is smaller. Visit the smallest unvisited next.
4. Read the path to U backwards through the vertex that last lowered each distance.

**Solution:**

$n=6$ (P, Q, R, S, T, U), so the MST has 5 edges.

**Kruskal**

| Sorted edge | Selected? | Reason | Weight |
|---|---|---|---|
| (Q,T,1) | YES | No cycle (1 of 5) | 1 |
| (Q,S,2) | YES | No cycle (2 of 5) | 2 |
| (R,S,3) | YES | No cycle (3 of 5) | 3 |
| (S,U,4) | YES | No cycle (4 of 5) | 4 |
| (P,Q,5) | YES | No cycle (5 of 5) | 5 |
| (S,T,6) | NO | Cycle Q–S–T: **first rejected** | - |
| (P,R,7) | NO | Cycle P–Q–S–R | - |
| (Q,R,10) | NO | Cycle Q–S–R | - |
| TU | NO | Cycle T–Q–S–U | - |

MST weight $1+2+3+4+5=\mathbf{15}$. First rejected edge: **ST 6**.

**Prim from P**

| Step | Tree vertices | Candidate edges | Edge picked |
|---|---|---|---|
| 0 | {P} | (P,Q,5) (P,R,7) | **(P,Q,5)** |
| 1 | {P, Q} | (Q,T,1) (Q,S,2) (P,R,7) (Q,R,10) | **(Q,T,1)** |
| 2 | {P, Q, T} | (Q,S,2) (T,S,6) (P,R,7) (Q,R,10) (T,U) | **(Q,S,2)** |
| 3 | {P, Q, T, S} | (S,R,3) (S,U,4) (P,R,7) (Q,R,10) (T,U) | **(S,R,3)** |
| 4 | {P, Q, T, S, R} | (S,U,4) (T,U) | **(S,U,4)** |

Prim's order: **PQ, QT, QS, SR, SU**. Weight 15.

**Dijkstra from P**

| Vertex | Start | From P | From Q | From T | From R | From S |
|---|---|---|---|---|---|---|
| P | **0 ✓** | 0 | 0 | 0 | 0 | 0 |
| Q | ∞ | **5 ✓** | 5 | 5 | 5 | 5 |
| R | ∞ | 7 | 7 | **7 ✓** | 7 | 7 |
| S | ∞ | ∞ | 7 | 7 | **7 ✓** | 7 |
| T | ∞ | ∞ | **6 ✓** | 6 | 6 | 6 |
| U | ∞ | ∞ | ∞ | 6+TU | 6+TU | **11 ✓** |

1. From P (0): Q: 0+5=5, update; R: 0+7=7, update. Smallest unvisited: **Q = 5** ✓.
2. From Q (5): R: 5+10=15, keep 7; S: 5+2=7, update; T: 5+1=6, update. Smallest unvisited: **T = 6** ✓.
3. From T (6): S: 6+6=12, keep 7; U: 6+TU, update (TU is more than 5, so this is at least 12). Smallest unvisited: **R = 7** ✓ (tie with S).
4. From R (7): S: 7+3=10, keep 7. Smallest unvisited: **S = 7** ✓.
5. From S (7): U: 7+4=11, smaller than 6+TU, update. Smallest unvisited: **U = 11** ✓.

Backwards: U came from S, S from Q, Q from P. Path **P → Q → S → U = 5+2+4 = 11**.
:::
::: q Part 2: machine output for 10011
The run uses these arrows: $s_0\xrightarrow{1/0}s_1$, $s_1\xrightarrow{0/1}s_0$, $s_0\xrightarrow{0/1}s_3$, $s_3\xrightarrow{1/0}s_2$, $s_2\xrightarrow{1/1}s_3$.
---
**Keywords:** "output" for an "input string" on a state diagram. An arrow label $x/y$ means: on input $x$, output $y$.

**How to solve:**

1. Start in $s_0$.
2. Read the next input symbol. Follow the arrow out of the current state whose label starts with that symbol.
3. Write down the number after the slash (the output) and move to the arrow's end state.
4. Repeat for every symbol. The output string has the same length as the input.

**Solution:**

| Step | Current state | Input | Next state | Output |
|---|---|---|---|---|
| 1 | $s_0$ | 1 | $s_1$ | 0 |
| 2 | $s_1$ | 0 | $s_0$ | 1 |
| 3 | $s_0$ | 0 | $s_3$ | 1 |
| 4 | $s_3$ | 1 | $s_2$ | 0 |
| 5 | $s_2$ | 1 | $s_3$ | 1 |

Output **01101**.
:::
## Spring 2026
::: q Quiz 1: represent, compare, prove
!graph | a 0 0; b 2 0; c 0 2; d 2 2 | a-a; b-b; c-c; d-d; a-c; a-c; b-d; b-d; a-d; b-c | Figure 1
!graph | u1 1 0; u6 0 0.6; u2 2 0.6; u5 0 1.8; u3 2 1.8; u4 1 2.4 | u1-u6; u1-u2; u6-u2; u5-u4; u4-u3; u5-u3; u1-u4; u6-u5; u2-u3 | Figure 2
!graph | v1 0 0; v2 2 0; v5 1 0.7; v6 1 1.7; v4 0 2.4; v3 2 2.4 | v1-v2; v1-v5; v2-v5; v5-v6; v4-v6; v3-v6; v4-v3; v1-v4; v2-v3 | Figure 3
(I) List and matrices for Figure 1. (II) Are Figures 2 and 3 isomorphic? Bipartite? (III) If $5n+2$ is even then $n$ is even.
---
**Keywords:** "adjacency list", "adjacency matrix", "incidence matrix" (representing graphs), "isomorphic", "bipartite", and "if ... then" about an integer (proof by contraposition).

**How to solve:**

Representing a graph (lecture 4, slides 32 to 37):

1. Adjacency list: for each vertex, list every vertex joined to it. A loop lists the vertex itself.
2. Adjacency matrix: fix an order of the vertices. Entry $(i,j)$ is the **number** of edges between $v_i$ and $v_j$. A loop puts 1 on the diagonal. The matrix is symmetric.
3. Incidence matrix: rows are vertices, columns are edges $e_1,e_2,\dots$ Put 1 where the edge touches the vertex. A normal edge has two 1s in its column, a loop has a single 1.

Isomorphism (lecture 4, slide 38):

1. Compare the number of vertices, the number of edges and the degrees. If any differ, the graphs are not isomorphic.
2. Find the same shape in both (here: two triangles joined by three edges).
3. Write a one-to-one map $f$ and check that every edge $ab$ goes to an edge $f(a)f(b)$.

Bipartite (lecture 4, slides 25 and 26): try to colour the vertices with 2 colours so that every edge joins different colours. A triangle (any odd cycle) makes this impossible.

**Solution:**

(I) Figure 1 has loops at a, b, c, d, two edges ac, two edges bd, one edge ad and one edge bc (10 edges).

1. Adjacency list: a: a, c (2 edges), d · b: b, c, d (2 edges) · c: a (2 edges), b, c · d: a, b (2 edges), d.
2. Adjacency matrix (order a, b, c, d): $\begin{bmatrix}1&0&2&1\\0&1&1&2\\2&1&1&0\\1&2&0&1\end{bmatrix}$
3. Incidence matrix. Edges: $e_1$ loop a, $e_2$ loop b, $e_3$ loop c, $e_4$ loop d, $e_5,e_6$ = ac, $e_7,e_8$ = bd, $e_9$ = ad, $e_{10}$ = bc. Rows a, b, c, d:

$$\begin{bmatrix}1&0&0&0&1&1&0&0&1&0\\0&1&0&0&0&0&1&1&0&1\\0&0&1&0&1&1&0&0&0&1\\0&0&0&1&0&0&1&1&1&0\end{bmatrix}$$

(II) Isomorphism.

1. Both graphs: 6 vertices, 9 edges, every vertex has degree 3.
2. Figure 2: triangles $u_1u_6u_2$ and $u_5u_4u_3$, joined by $u_1u_4$, $u_6u_5$, $u_2u_3$. Figure 3: triangles $v_1v_2v_5$ and $v_4v_6v_3$, joined by $v_5v_6$, $v_1v_4$, $v_2v_3$.
3. Map triangle to triangle: $f(u_1)=v_5,\ f(u_6)=v_1,\ f(u_2)=v_2,\ f(u_4)=v_6,\ f(u_5)=v_4,\ f(u_3)=v_3$.
4. Check all 9 edges:

| Edge in Fig. 2 | Image | Edge in Fig. 3? |
|---|---|---|
| $u_1u_6$ | $v_5v_1$ | yes |
| $u_1u_2$ | $v_5v_2$ | yes |
| $u_6u_2$ | $v_1v_2$ | yes |
| $u_5u_4$ | $v_4v_6$ | yes |
| $u_4u_3$ | $v_6v_3$ | yes |
| $u_5u_3$ | $v_4v_3$ | yes |
| $u_1u_4$ | $v_5v_6$ | yes |
| $u_6u_5$ | $v_1v_4$ | yes |
| $u_2u_3$ | $v_2v_3$ | yes |

All 9 edges map to edges, so the graphs are **isomorphic**.

5. Bipartite: Figure 2 has the triangle $u_1u_6u_2$. Colour $u_1$ red, then $u_6$ and $u_2$ must both be blue, but $u_6u_2$ is an edge. So **not bipartite**. Figure 3 has the triangle $v_1v_2v_5$, so it is **not bipartite** either.

(III) Contrapositive: if $n$ is odd, then $5n+2$ is odd. Let $n=2k+1$. Then $5n+2=10k+7=2(5k+3)+1$, which is **odd**. So the statement is proved (same as the Fall 2025 midterm).
:::
::: q Quiz 2-A: MST and Dijkstra
!graph w | A 1.6 3.6; B 2.8 2.4; C 0.4 2.4; D 0.4 1.2; E 2.8 1.2; F 1.6 0 | A-B 2; A-C 4; B-C 1; B-D 7; C-D 3; C-E 5; D-E 2; D-F 6; E-F 4; B-E 5 |
(The exam calls the vertices P, Q, R, S, T, U.)
---
**Keywords:** "minimum spanning tree" (Kruskal and Prim), "shortest path" from A (Dijkstra).

**How to solve:**

1. Kruskal: sort the edges by weight. Take each edge that makes no cycle, write "NO, cycle" for the others. Stop at $n-1$ edges and add.
2. Prim: start at A. Each step list the edges from the tree to the outside and take the smallest. The total must match Kruskal.
3. Dijkstra: table with 0 at A and ∞ elsewhere. From the current vertex, update each unvisited neighbour if (distance + weight) is smaller. Visit the smallest unvisited next.
4. Read each path backwards through the vertex that last lowered its distance.

**Solution:**

$n=6$, so the MST has 5 edges.

**Kruskal**

| Sorted edge | Selected? | Reason | Weight |
|---|---|---|---|
| (B,C,1) | YES | No cycle (1 of 5) | 1 |
| (A,B,2) | YES | No cycle (2 of 5) | 2 |
| (D,E,2) | YES | No cycle (3 of 5) | 2 |
| (C,D,3) | YES | No cycle (4 of 5) | 3 |
| (A,C,4) | NO | Cycle A–B–C | - |
| (E,F,4) | YES | No cycle (5 of 5) | 4 |
| (B,E,5) | NO | Cycle | - |
| (C,E,5) | NO | Cycle | - |
| (D,F,6) | NO | Cycle | - |
| (B,D,7) | NO | Cycle | - |

MST = {BC, AB, DE, CD, EF}. Weight $1+2+2+3+4=\mathbf{12}$.

**Prim from A**

| Step | Tree vertices | Candidate edges | Edge picked |
|---|---|---|---|
| 0 | {A} | (A,B,2) (A,C,4) | **(A,B,2)** |
| 1 | {A, B} | (B,C,1) (A,C,4) (B,E,5) (B,D,7) | **(B,C,1)** |
| 2 | {A, B, C} | (C,D,3) (B,E,5) (C,E,5) (B,D,7) | **(C,D,3)** |
| 3 | {A, B, C, D} | (D,E,2) (B,E,5) (C,E,5) (D,F,6) | **(D,E,2)** |
| 4 | {A, B, C, D, E} | (E,F,4) (D,F,6) | **(E,F,4)** |

Weight $2+1+3+2+4=\mathbf{12}$.

**Dijkstra from A**

| Vertex | Start | From A | From B | From C | From D | From E |
|---|---|---|---|---|---|---|
| A | **0 ✓** | 0 | 0 | 0 | 0 | 0 |
| B | ∞ | **2 ✓** | 2 | 2 | 2 | 2 |
| C | ∞ | 4 | **3 ✓** | 3 | 3 | 3 |
| D | ∞ | ∞ | 9 | **6 ✓** | 6 | 6 |
| E | ∞ | ∞ | 7 | 7 | **7 ✓** | 7 |
| F | ∞ | ∞ | ∞ | ∞ | 12 | **11 ✓** |

1. From A (0): B: 0+2=2, update; C: 0+4=4, update. Smallest unvisited: **B = 2** ✓.
2. From B (2): C: 2+1=3 < 4, update; D: 2+7=9, update; E: 2+5=7, update. Smallest unvisited: **C = 3** ✓.
3. From C (3): D: 3+3=6 < 9, update; E: 3+5=8, keep 7. Smallest unvisited: **D = 6** ✓.
4. From D (6): E: 6+2=8, keep 7; F: 6+6=12, update. Smallest unvisited: **E = 7** ✓.
5. From E (7): F: 7+4=11 < 12, update. Smallest unvisited: **F = 11** ✓.

Paths: B = **A→B (2)**, C = **A→B→C (3)**, D = **A→B→C→D (6)**, E = **A→B→E (7)**, F = **A→B→E→F = 2 + 5 + 4 = 11**.
:::
::: watch Slip in the model answer
It writes the path to F as A→B→C→D→E→F. That path costs $2+1+3+2+4=12$, not 11. The 11 comes from A→B→E→F.
:::
::: q Quiz 2-A: machine, input 01110
The diagram is the one from Sheet 7, question 3.
---
**Keywords:** "output" for the "input" 01110 on a state diagram (labels are input/output).

**How to solve:**

1. Start in $s_0$.
2. Read the next input symbol and follow the arrow out of the current state that starts with that symbol.
3. Write the output after the slash and move to the arrow's end.
4. Repeat for every symbol. The output has the same length as the input.

**Solution:** (arrows from [Sheet 7](#sheet7), question 3: $s_0$: $0/0\to s_3$, $1/1\to s_1$; $s_1$: $0/0\to s_0$, $1/1\to s_1$; $s_3$: $0/0\to s_1$, $1/0\to s_3$)

| Step | Current state | Input | Next state | Output |
|---|---|---|---|---|
| 1 | $s_0$ | 0 | $s_3$ | 0 |
| 2 | $s_3$ | 1 | $s_3$ | 0 |
| 3 | $s_3$ | 1 | $s_3$ | 0 |
| 4 | $s_3$ | 1 | $s_3$ | 0 |
| 5 | $s_3$ | 0 | $s_1$ | 0 |

States $s_0,s_3,s_3,s_3,s_3,s_1$. Output **00000**.
:::
::: q Quiz 2-B: MST, Dijkstra and a machine
Edges: V1V2 3, V1V3 6, V2V3 2, V2V4 5, V3V4 3, V3V5 4, V4V5 2, V4V6 6, V5V6 1. The model answer only says "same steps".
!graph w | V1 0 1.2; V2 1.4 0; V3 1.4 2.4; V4 3.2 0; V5 3.2 2.4; V6 4.6 1.2 | V1-V2 3; V1-V3 6; V2-V3 2; V2-V4 5; V3-V4 3; V3-V5 4; V4-V5 2; V4-V6 6; V5-V6 1 |
!graph state | s0 0 0; s1 2 0; s2 4 0 | s0-s0 0/0; s0-s1 1/0; s1-s0 0/0; s1-s2 1/0; s2-s2 1/1; s2-s0 0/0; >s0 | Output for 0111?
---
**Keywords:** "MST" (Kruskal, Prim), shortest paths from V1 (Dijkstra), state diagram with "output for 0111" (finite-state machine with output).

**How to solve:**

1. Kruskal: sort the edges, take each one that makes no cycle, stop at $n-1$ edges and add.
2. Prim: start at V1 and always add the smallest edge from the tree to the outside.
3. Dijkstra: 0 at V1, ∞ elsewhere. From the current vertex update each unvisited neighbour if (distance + weight) is smaller. Visit the smallest unvisited next. Read paths backwards.
4. Machine: write the state table from the arrows (one arrow per input per state), then trace the input from $s_0$ one symbol at a time, writing the output of each arrow.

**Solution:**

$n=6$, so the MST has 5 edges.

**1. Kruskal**

| Sorted edge | Selected? | Reason | Weight |
|---|---|---|---|
| (V5,V6,1) | YES | No cycle (1 of 5) | 1 |
| (V2,V3,2) | YES | No cycle (2 of 5) | 2 |
| (V4,V5,2) | YES | No cycle (3 of 5) | 2 |
| (V1,V2,3) | YES | No cycle (4 of 5) | 3 |
| (V3,V4,3) | YES | No cycle (5 of 5) | 3 |
| (V3,V5,4) | NO | Cycle V3–V4–V5 | - |
| (V2,V4,5) | NO | Cycle | - |
| (V1,V3,6) | NO | Cycle | - |
| (V4,V6,6) | NO | Cycle | - |

Weight $1+2+2+3+3=\mathbf{11}$.

**2. Prim from V1**

| Step | Tree vertices | Candidate edges | Edge picked |
|---|---|---|---|
| 0 | {V1} | (V1,V2,3) (V1,V3,6) | **(V1,V2,3)** |
| 1 | {V1, V2} | (V2,V3,2) (V2,V4,5) (V1,V3,6) | **(V2,V3,2)** |
| 2 | {V1, V2, V3} | (V3,V4,3) (V3,V5,4) (V2,V4,5) | **(V3,V4,3)** |
| 3 | {V1, V2, V3, V4} | (V4,V5,2) (V3,V5,4) (V4,V6,6) | **(V4,V5,2)** |
| 4 | {V1, V2, V3, V4, V5} | (V5,V6,1) (V4,V6,6) | **(V5,V6,1)** |

Weight $3+2+3+2+1=\mathbf{11}$.

**3. Dijkstra from V1**

| Vertex | Start | From V1 | From V2 | From V3 | From V4 | From V5 |
|---|---|---|---|---|---|---|
| V1 | **0 ✓** | 0 | 0 | 0 | 0 | 0 |
| V2 | ∞ | **3 ✓** | 3 | 3 | 3 | 3 |
| V3 | ∞ | 6 | **5 ✓** | 5 | 5 | 5 |
| V4 | ∞ | ∞ | 8 | **8 ✓** | 8 | 8 |
| V5 | ∞ | ∞ | ∞ | 9 | **9 ✓** | 9 |
| V6 | ∞ | ∞ | ∞ | ∞ | 14 | **10 ✓** |

1. From V1 (0): V2: 0+3=3, update; V3: 0+6=6, update. Smallest unvisited: **V2 = 3** ✓.
2. From V2 (3): V3: 3+2=5 < 6, update; V4: 3+5=8, update. Smallest unvisited: **V3 = 5** ✓.
3. From V3 (5): V4: 5+3=8, not less than 8, keep; V5: 5+4=9, update. Smallest unvisited: **V4 = 8** ✓.
4. From V4 (8): V5: 8+2=10, keep 9; V6: 8+6=14, update. Smallest unvisited: **V5 = 9** ✓.
5. From V5 (9): V6: 9+1=10 < 14, update. Smallest unvisited: **V6 = 10** ✓.

Distances: **V2 3, V3 5, V4 8, V5 9, V6 10**. Paths: V6 = **V1→V2→V3→V5→V6**. V4 = **V1→V2→V4** or **V1→V2→V3→V4** (both 8).

**4. Machine.** State table from the arrows:

| State | $f$: 0 | $f$: 1 | $g$: 0 | $g$: 1 |
|---|---|---|---|---|
| $s_0$ | $s_0$ | $s_1$ | 0 | 0 |
| $s_1$ | $s_0$ | $s_2$ | 0 | 0 |
| $s_2$ | $s_0$ | $s_2$ | 0 | 1 |

Run 0111:

| Step | Current state | Input | Next state | Output |
|---|---|---|---|---|
| 1 | $s_0$ | 0 | $s_0$ | 0 |
| 2 | $s_0$ | 1 | $s_1$ | 0 |
| 3 | $s_1$ | 1 | $s_2$ | 0 |
| 4 | $s_2$ | 1 | $s_2$ | 1 |

States $s_0,s_0,s_1,s_2,s_2$. Output **0001**. It outputs 1 whenever the last three inputs were 1.
:::
::: watch Fixed on this page
The earlier version listed the states as $s_0,s_1,s_2,s_2$ and skipped the first step (input 0 keeps the machine in $s_0$). The full list is $s_0,s_0,s_1,s_2,s_2$. The output 0001 was already right.
:::

=== ideas | exam | Question ideas: keywords and steps | See the word, know the method | All lectures, sheets and exams
| The question says | Do this | Learn it in |
|---|---|---|
| only if, sufficient, necessary, whenever | write $p\to q$ carefully | [Lecture 1](#lec1) |
| truth table, tautology, equivalent | $2^n$ rows, compare columns | [Lecture 1](#lec1) |
| system rules and observations | implications, fire the rules, find the broken one | [Diagnosis](#prac2) |
| using laws, simplify, DNF, CNF | remove arrows, De Morgan, distribute | [Lecture 2](#lec2) |
| contraposition | assume not $q$, reach not $p$ | [Lecture 2](#lec2) |
| contradiction, irrational | assume $p$ and not $q$, reach nonsense | [Lecture 2](#lec2) |
| for all integers $n\ge\dots$ | induction, five parts | [Lecture 2](#lec2) |
| prove or disprove a set identity | De Morgan and distributive, or a counterexample | [Lecture 3](#lec3) |
| reflexive, symmetric, transitive | test pairs | [Lecture 3](#lec3) |
| degree, handshake | sum = $2\lvert E\rvert$ | [Lecture 4](#lec4) |
| adjacency list, matrix, incidence matrix | label the edges first | [Lecture 4](#lec4) |
| isomorphic | vertices, edges, degrees, structure, mapping | [Lecture 4](#lec4) |
| bipartite | two colours, look for a triangle | [Lecture 4](#lec4) |
| strongly, weakly connected | look for a dead end | [Lecture 5](#lec5) |
| full $m$-ary tree | $n=mi+1$, $n=i+l$ | [Lecture 5](#lec5) |
| minimum spanning tree | Kruskal table, Prim table | [Lecture 6](#lec6) |
| shortest path | Dijkstra table | [Lecture 6](#lec6) |
| state diagram, input string | table, then trace | [Lecture 7](#lec7) |
| five-tuples, tape | apply rules until none fits | [Lecture 7](#lec7) |

::: rule Answer templates
**Contraposition**: "We prove the contrapositive: if (not $q$) then (not $p$). Assume … Then … Therefore (not $p$). Since the contrapositive is true, the statement is true."
**Contradiction**: "Suppose, for contradiction, that $p$ is true and $q$ is false. Then … This contradicts … Therefore $q$ is true."
**Isomorphic**: "Both have … vertices, … edges, degree sequence … The mapping … keeps every edge: (check them). So they are isomorphic." or "$G$ has a vertex of degree … and $H$ has none, so they are not."
**Bipartite**: "Set A = {…}, set B = {…}. Every edge joins A and B." or "It has the triangle …, an odd cycle, so it is not bipartite."
:::
::: tip Marks people lose
No conclusion line in the induction · no "assume" sentence in a contradiction · an incidence matrix without edge labels · Kruskal without the rejected edges and the reason · Dijkstra without the paths · an MST without its total weight.
:::

=== proofs | exam | Every proof, explained | All 77 proofs from the course plus 40 practice proofs | Lectures, Sheets 1 to 7, quizzes, midterms and the Fall 2025 final

## 1. Mathematical induction: sums
::: rule How to spot it and what to write
**Spot it:** "prove ... for every positive (or nonnegative) integer $n$", "for all $n\ge b$", "use mathematical induction", and a sum $1+\dots$ or $\sum$ on the left.

**Write these lines** (Lecture 2, slide 32 template):

1. Let $P(n)$ be: (the formula). Say the start value $b$ ($b=1$ for positive, $b=0$ for nonnegative).
2. **Basis step:** compute the left side and the right side at $n=b$. Show they are equal.
3. **Inductive hypothesis:** assume $P(k)$ is true for an arbitrary integer $k\ge b$. Write $P(k)$ out.
4. **To show $P(k+1)$:** write the formula with $k+1$ in place of $n$ on both sides.
5. **Inductive step:** left side of $P(k+1)$ = (sum up to $k$) + (last term). Replace the sum up to $k$ by the hypothesis. Take out the common factor and reach the right side of $P(k+1)$. Write "this completes the inductive step".
6. **Conclusion:** by mathematical induction, $P(n)$ is true for all integers $n\ge b$.

The last term is the general term with $n=k+1$. Never forget the conclusion line: it carries marks.
:::
::: q $1+2+\dots+n=\frac{n(n+1)}2$ {Lecture 2, slide 28}
Prove $\displaystyle\sum_{i=1}^{n}i=\frac{n(n+1)}2$ for all positive integers $n$.
---
1. Let $P(n)$ be $1+2+\dots+n=\frac{n(n+1)}2$, for $n\ge1$.
2. **Basis step** ($n=1$): left side $=1$. Right side $=\frac{1\cdot2}2=1$. Equal, so $P(1)$ is true.
3. **Inductive hypothesis:** assume $1+2+\dots+k=\frac{k(k+1)}2$ for an arbitrary integer $k\ge1$.
4. **To show** $P(k+1)$: $1+2+\dots+k+(k+1)=\frac{(k+1)(k+2)}2$.
5. **Inductive step:** $1+2+\dots+k+(k+1)=\frac{k(k+1)}2+(k+1)$ (inductive hypothesis)
6. $=\frac{k(k+1)+2(k+1)}2$ (common denominator 2)
7. $=\frac{(k+1)(k+2)}2$ (take out the common factor $k+1$). This is the right side of $P(k+1)$. This completes the inductive step.

**Therefore**, by mathematical induction, $1+2+\dots+n=\frac{n(n+1)}2$ for all positive integers $n$. ∎
:::
::: q $1+3+5+\dots+(2n-1)=n^2$ {Quiz 1 Fall 2026, version A}
Prove it for all positive integers $n$.
---
1. Let $P(n)$ be $1+3+\dots+(2n-1)=n^2$, for $n\ge1$.
2. **Basis step** ($n=1$): left side $=1$. Right side $=1^2=1$. Equal, so $P(1)$ is true.
3. **Inductive hypothesis:** assume $1+3+\dots+(2k-1)=k^2$ for an arbitrary integer $k\ge1$.
4. **To show** $P(k+1)$: $1+3+\dots+(2k-1)+(2k+1)=(k+1)^2$. (Last term: $2(k+1)-1=2k+1$.)
5. **Inductive step:** left side $=k^2+(2k+1)$ (inductive hypothesis)
6. $=k^2+2k+1=(k+1)^2$ (perfect square). This is the right side of $P(k+1)$. This completes the inductive step.

**Therefore**, by mathematical induction, $1+3+\dots+(2n-1)=n^2$ for all positive integers $n$. ∎
:::
::: q $2+4+6+\dots+2n=n(n+1)$ {Quiz 1 Fall 2026, version B}
Prove it for all positive integers $n$.
---
1. Let $P(n)$ be $2+4+\dots+2n=n(n+1)$, for $n\ge1$.
2. **Basis step** ($n=1$): left side $=2$. Right side $=1\cdot2=2$. Equal, so $P(1)$ is true.
3. **Inductive hypothesis:** assume $2+4+\dots+2k=k(k+1)$ for an arbitrary integer $k\ge1$.
4. **To show** $P(k+1)$: $2+4+\dots+2k+2(k+1)=(k+1)(k+2)$.
5. **Inductive step:** left side $=k(k+1)+2(k+1)$ (inductive hypothesis)
6. $=(k+1)(k+2)$ (take out the common factor $k+1$). This is the right side of $P(k+1)$. This completes the inductive step.

**Therefore**, by mathematical induction, $2+4+\dots+2n=n(n+1)$ for all positive integers $n$. ∎
:::
::: q $1^2+2^2+\dots+n^2=\frac{n(n+1)(2n+1)}6$ {Sheet 2, 5.1 Q1}
Prove it for all $n\ge1$.
---
1. Let $P(n)$ be $1^2+2^2+\dots+n^2=\frac{n(n+1)(2n+1)}6$, for $n\ge1$.
2. **Basis step** ($n=1$): left side $=1^2=1$. Right side $=\frac{1\cdot2\cdot3}6=1$. Equal, so $P(1)$ is true.
3. **Inductive hypothesis:** assume $1^2+\dots+k^2=\frac{k(k+1)(2k+1)}6$ for an arbitrary integer $k\ge1$.
4. **To show** $P(k+1)$: $1^2+\dots+k^2+(k+1)^2=\frac{(k+1)(k+2)(2k+3)}6$.
5. **Inductive step:** left side $=\frac{k(k+1)(2k+1)}6+(k+1)^2$ (inductive hypothesis)
6. $=\frac{(k+1)\big[k(2k+1)+6(k+1)\big]}6$ (common factor $k+1$, common denominator 6)
7. $=\frac{(k+1)(2k^2+7k+6)}6$ (expand the bracket)
8. $=\frac{(k+1)(k+2)(2k+3)}6$ (factor: $(k+2)(2k+3)=2k^2+7k+6$). This is the right side of $P(k+1)$. This completes the inductive step.

**Therefore**, by mathematical induction, $1^2+2^2+\dots+n^2=\frac{n(n+1)(2n+1)}6$ for all $n\ge1$. ∎
:::
::: q $\sum_{i=0}^n(2i+1)^2=\frac{(n+1)(2n+1)(2n+3)}3$ {Fall 2025 final, Q3 (I); Fall 2026 midterm, Q2 (II); Sheet 2, 5.1 Q2}
Prove it for every nonnegative integer $n$. (Asked twice in exams: learn it by heart.)
---
1. Let $P(n)$ be $\sum_{i=0}^n(2i+1)^2=\frac{(n+1)(2n+1)(2n+3)}3$, for $n\ge0$. The start is $b=0$ because $n$ is nonnegative.
2. **Basis step** ($n=0$): left side $=(2\cdot0+1)^2=1$. Right side $=\frac{1\cdot1\cdot3}3=1$. Equal, so $P(0)$ is true.
3. **Inductive hypothesis:** assume $\sum_{i=0}^k(2i+1)^2=\frac{(k+1)(2k+1)(2k+3)}3$ for an arbitrary integer $k\ge0$.
4. **To show** $P(k+1)$: $\sum_{i=0}^{k+1}(2i+1)^2=\frac{(k+2)(2k+3)(2k+5)}3$. (Put $n=k+1$: $n+1=k+2$, $2n+1=2k+3$, $2n+3=2k+5$.)
5. **Inductive step:** the term for $i=k+1$ is $(2(k+1)+1)^2=(2k+3)^2$. So $\sum_{i=0}^{k+1}(2i+1)^2=\frac{(k+1)(2k+1)(2k+3)}3+(2k+3)^2$ (inductive hypothesis)
6. $=\frac{(2k+3)\big[(k+1)(2k+1)+3(2k+3)\big]}3$ (take out the common factor $2k+3$, common denominator 3)
7. $=\frac{(2k+3)\big[2k^2+3k+1+6k+9\big]}3=\frac{(2k+3)(2k^2+9k+10)}3$ (expand and collect)
8. $=\frac{(2k+3)(k+2)(2k+5)}3$ (factor: $(k+2)(2k+5)=2k^2+9k+10$). This is the right side of $P(k+1)$. This completes the inductive step.

**Therefore**, by mathematical induction, the formula is true for every nonnegative integer $n$. ∎

Marks in the final: basis 1, hypothesis 1, inductive step 3.5, conclusion 0.5.
:::
::: q $\sum_{i=1}^ni^3=\left(\frac{n(n+1)}2\right)^2$ {Spring 2026 midterm (6 marks)}
Prove it for every positive integer $n$.
---
1. Let $P(n)$ be $\sum_{i=1}^ni^3=\frac{n^2(n+1)^2}4$, for $n\ge1$.
2. **Basis step** ($n=1$): left side $=1^3=1$. Right side $=\left(\frac{1\cdot2}2\right)^2=1$. Equal, so $P(1)$ is true.
3. **Inductive hypothesis:** assume $\sum_{i=1}^ki^3=\frac{k^2(k+1)^2}4$ for an arbitrary integer $k\ge1$.
4. **To show** $P(k+1)$: $\sum_{i=1}^{k+1}i^3=\frac{(k+1)^2(k+2)^2}4$.
5. **Inductive step:** $\sum_{i=1}^{k+1}i^3=\frac{k^2(k+1)^2}4+(k+1)^3$ (inductive hypothesis)
6. $=\frac{(k+1)^2\big[k^2+4(k+1)\big]}4$ (take out the common factor $(k+1)^2$, common denominator 4)
7. $=\frac{(k+1)^2(k^2+4k+4)}4=\frac{(k+1)^2(k+2)^2}4$ (perfect square). This is the right side of $P(k+1)$. This completes the inductive step.

**Therefore**, by mathematical induction, $\sum_{i=1}^ni^3=\left(\frac{n(n+1)}2\right)^2$ for every positive integer $n$. ∎
:::

## 2. Induction: inequalities
::: rule How to spot it and what to write
**Spot it:** "prove $<$, $\le$, $>$ or $\ge$ for all $n\ge b$" with powers or factorials.

**Write these lines:** the same template as for sums (Basis step, Inductive hypothesis, To show $P(k+1)$, Inductive step, Conclusion). In the inductive step:

1. Start from the **left** side of $P(k+1)$ and split off the part that is in $P(k)$ (for example $2^{k+1}=2\cdot2^k$, or $(k+1)$ as $k+1$).
2. Use the hypothesis once (it changes $=$ into $<$ or $\le$).
3. Finish with a simple fact that is true for $k\ge b$ (like $1\le2^k$ or $2<k+1$). Write the reason beside it.
4. Check the start value $b$: the statement may be false below it (for $2^n<n!$ it starts at 4).
:::
::: q $n<2^n$ {Lecture 2, slide 29}
Prove $n<2^n$ for all positive integers $n$.
---
1. Let $P(n)$ be $n<2^n$, for $n\ge1$.
2. **Basis step** ($n=1$): $1<2^1=2$. True.
3. **Inductive hypothesis:** assume $k<2^k$ for an arbitrary integer $k\ge1$.
4. **To show** $P(k+1)$: $k+1<2^{k+1}$.
5. **Inductive step:** $k+1<2^k+1$ (inductive hypothesis)
6. $\le2^k+2^k$ (because $1\le2^k$)
7. $=2\cdot2^k=2^{k+1}$. So $k+1<2^{k+1}$. This completes the inductive step.

**Therefore**, by mathematical induction, $n<2^n$ for all positive integers $n$. ∎
:::
::: q $2^n<n!$ for $n\ge4$ {Lecture 2, slide 30}
Prove $2^n<n!$ for every integer $n\ge4$.
---
1. Let $P(n)$ be $2^n<n!$, for $n\ge4$. (It is false for $n=1,2,3$, so the basis is $n=4$.)
2. **Basis step** ($n=4$): $2^4=16<4!=24$. True.
3. **Inductive hypothesis:** assume $2^k<k!$ for an arbitrary integer $k\ge4$.
4. **To show** $P(k+1)$: $2^{k+1}<(k+1)!$.
5. **Inductive step:** $2^{k+1}=2\cdot2^k$ (law of exponents)
6. $<2\cdot k!$ (inductive hypothesis)
7. $<(k+1)\cdot k!$ (because $2<k+1$ when $k\ge4$)
8. $=(k+1)!$. So $2^{k+1}<(k+1)!$. This completes the inductive step.

**Therefore**, by mathematical induction, $2^n<n!$ for every integer $n\ge4$. ∎
:::
::: q $3^n\ge2n+1$ {Quiz 1 Fall 2026, version C}
Prove it for all positive integers $n$.
---
1. Let $P(n)$ be $3^n\ge2n+1$, for $n\ge1$.
2. **Basis step** ($n=1$): $3^1=3$ and $2(1)+1=3$. $3\ge3$ is true.
3. **Inductive hypothesis:** assume $3^k\ge2k+1$ for an arbitrary integer $k\ge1$.
4. **To show** $P(k+1)$: $3^{k+1}\ge2(k+1)+1=2k+3$.
5. **Inductive step:** $3^{k+1}=3\cdot3^k$ (law of exponents)
6. $\ge3(2k+1)=6k+3$ (inductive hypothesis, multiplied by 3)
7. $\ge2k+3$ (because $6k+3-(2k+3)=4k\ge0$). So $3^{k+1}\ge2k+3$. This completes the inductive step.

**Therefore**, by mathematical induction, $3^n\ge2n+1$ for all positive integers $n$. ∎
:::

## 3. Induction: divisibility
::: rule How to spot it and what to write
**Spot it:** "divisible by $d$", "$d$ divides", "$d\mid$", "is a multiple of $d$", for all $n\ge b$.

**Write these lines:** the same template (Basis step, Inductive hypothesis, To show $P(k+1)$, Inductive step, Conclusion). In the inductive step:

1. Expand $(k+1)^m$ with the binomial expansion.
2. Regroup as (the old expression $P(k)$ talks about) + $d\times$(an integer).
3. Say: the first part is divisible by $d$ by the hypothesis, the second is $d$ times an integer, and a sum of two multiples of $d$ is a multiple of $d$.
:::
::: q $3$ divides $n^3-n$ {Lecture 2, slide 31}
Prove $n^3-n$ is divisible by 3 for every positive integer $n$.
---
1. Let $P(n)$ be "$3$ divides $n^3-n$", for $n\ge1$.
2. **Basis step** ($n=1$): $1^3-1=0=3\cdot0$, divisible by 3. True.
3. **Inductive hypothesis:** assume 3 divides $k^3-k$ for an arbitrary integer $k\ge1$.
4. **To show** $P(k+1)$: 3 divides $(k+1)^3-(k+1)$.
5. **Inductive step:** $(k+1)^3-(k+1)=(k^3+3k^2+3k+1)-(k+1)$ (binomial expansion)
6. $=(k^3-k)+3(k^2+k)$ (regroup)
7. $k^3-k$ is divisible by 3 (inductive hypothesis). $3(k^2+k)$ is 3 times an integer. The sum of two multiples of 3 is a multiple of 3. This completes the inductive step.

**Therefore**, by mathematical induction, $n^3-n$ is divisible by 3 for every positive integer $n$. ∎
:::
::: q $5$ divides $n^5-n$ {Sheet 2, 5.1 Q3}
Prove it for all $n\ge0$.
---
1. Let $P(n)$ be "$5$ divides $n^5-n$", for $n\ge0$.
2. **Basis step** ($n=0$): $0^5-0=0=5\cdot0$, divisible by 5. True.
3. **Inductive hypothesis:** assume 5 divides $k^5-k$ for an arbitrary integer $k\ge0$.
4. **To show** $P(k+1)$: 5 divides $(k+1)^5-(k+1)$.
5. **Inductive step:** $(k+1)^5=k^5+5k^4+10k^3+10k^2+5k+1$ (binomial expansion, coefficients 1, 5, 10, 10, 5, 1)
6. $(k+1)^5-(k+1)=k^5+5k^4+10k^3+10k^2+4k$ (subtract $k+1$)
7. $=(k^5-k)+5(k^4+2k^3+2k^2+k)$ (regroup)
8. $k^5-k$ is divisible by 5 (inductive hypothesis). $5(k^4+2k^3+2k^2+k)$ is 5 times an integer. Their sum is divisible by 5. This completes the inductive step.

**Therefore**, by mathematical induction, 5 divides $n^5-n$ for all $n\ge0$. ∎
:::

## 4. Direct proof
::: rule How to spot it and what to write
**Spot it:** "prove: if $p$ then $q$" where $p$ gives you something easy to write down (like $n=2k$, $x=10k$), and nothing in the question asks for another method.

**Write these lines:**

1. "Direct proof. Assume $p$."
2. Translate $p$ with a definition: even $n=2k$, odd $n=2k+1$, multiple of $d$: $n=dk$, rational $\frac ab$ with $b\ne0$.
3. Do algebra, one step per line, until you reach the form of $q$ (for example $2(\dots)$ for even, $2(\dots)+1$ for odd).
4. "So $q$ is true. Therefore $p\to q$." ∎
:::
::: q The converse in the practice slide {Lecture 2, slide 33 (c)}
For integers $x,y$: prove "if $x$ is a multiple of 10 or $y$ is a multiple of 10, then $xy$ is a multiple of 10".
---
1. Direct proof. Assume $x$ is a multiple of 10 or $y$ is a multiple of 10. There are two cases.
2. Case 1: $x=10k$ for an integer $k$ (definition of multiple). Then $xy=10ky=10(ky)$, and $ky$ is an integer. So $xy$ is a multiple of 10.
3. Case 2: $y=10k$ for an integer $k$. Then $xy=10(xk)$, and $xk$ is an integer. So $xy$ is a multiple of 10.
4. In both cases $xy$ is a multiple of 10.

**Therefore** the converse is **true**. ∎ (Parts (a) and (b) of this slide are false: see section 8.)
:::
::: tip More direct proofs in this file
The two direct steps $p_1\to p_2$ and $p_2\to p_3$ of Lecture 2, slides 20 and 21, and the forward direction of "$n$ odd iff $5n+6$ odd" (Sheet 2, 1.4 Q4) are written out in section 7. The proper-subset proof of the Fall 2025 final Q3 (II)(a) is in section 8.
:::

## 5. Proof by contraposition
::: rule How to spot it and what to write
**Spot it:** "by contraposition", or "if $p$ then $q$" where $q$ is short and easy to deny ("$n$ is even", "$n$ is odd", "5 divides $n$", an "or" in the conclusion).

**Write these lines:**

1. "Proof by contraposition. $p$: ... $q$: ... We prove $\neg q\to\neg p$, which is equivalent to $p\to q$."
2. Write the contrapositive in words: "If (not $q$), then (not $p$)." Deny "or" with "and" (De Morgan).
3. "Assume $\neg q$." Translate it: not even means $n=2k+1$, not odd means $n=2k$, 5 does not divide $n$ means $n=5k+r$ with $r=1,2,3,4$.
4. Algebra, one step per line, until you reach $\neg p$.
5. "So $\neg q\to\neg p$ is true. Therefore $p\to q$ is true." ∎
:::
::: q If $x+y\ge2$ then $x\ge1$ or $y\ge1$ {Sheet 2, 1.4 Q1; Lecture 2, end-of-lecture quiz (its contrapositive)}
$x,y$ are real numbers. Prove it.
---
1. Proof by contraposition. $p$: $x+y\ge2$. $q$: $x\ge1$ or $y\ge1$.
2. $\neg q=\neg(x\ge1\lor y\ge1)\equiv(x<1)\land(y<1)$ (De Morgan). $\neg p$: $x+y<2$.
3. Contrapositive: if $x<1$ and $y<1$, then $x+y<2$.
4. Assume $x<1$ and $y<1$.
5. Add the two inequalities: $x+y<1+1=2$. So $\neg p$ holds.

**Therefore** the contrapositive is true, so if $x+y\ge2$ then $x\ge1$ or $y\ge1$. ∎
:::
::: q If $n^3+5$ is odd then $n$ is even, by contraposition {Sheet 2, 1.4 Q2 (a)}
---
1. Proof by contraposition. $p$: $n^3+5$ is odd. $q$: $n$ is even.
2. Contrapositive: if $n$ is odd, then $n^3+5$ is even.
3. Assume $n$ is odd: $n=2k+1$ for an integer $k$.
4. $n^3=(2k+1)^3=8k^3+12k^2+6k+1$ (binomial expansion)
5. $n^3+5=8k^3+12k^2+6k+6=2(4k^3+6k^2+3k+3)$ (take out 2)
6. $4k^3+6k^2+3k+3$ is an integer, so $n^3+5$ is even.

**Therefore** the contrapositive is true, so if $n^3+5$ is odd then $n$ is even. ∎
:::
::: q If $3n+2$ is even then $n$ is even, by contraposition {Sheet 2, 1.4 Q3 (a)}
---
1. Proof by contraposition. $p$: $3n+2$ is even. $q$: $n$ is even.
2. Contrapositive: if $n$ is odd, then $3n+2$ is odd.
3. Assume $n=2k+1$ for an integer $k$.
4. $3n+2=3(2k+1)+2=6k+5=2(3k+2)+1$ (expand, then write as $2(\dots)+1$)
5. $3k+2$ is an integer, so $3n+2$ is odd.

**Therefore** if $3n+2$ is even then $n$ is even. ∎
:::
::: q If $5n+1$ is even then $n$ is odd {Quiz 1 Fall 2026, version A}
Prove it by contraposition.
---
1. Proof by contraposition. $p$: $5n+1$ is even. $q$: $n$ is odd.
2. Contrapositive: if $n$ is even, then $5n+1$ is odd.
3. Assume $n$ is even: $n=2k$ for an integer $k$.
4. $5n+1=10k+1=2(5k)+1$ (write as $2(\dots)+1$)
5. $5k$ is an integer, so $5n+1$ is odd.

**Therefore** $\neg q\to\neg p$ is true, so if $5n+1$ is even then $n$ is odd. ∎
:::
::: q If $3n+1$ is even then $n$ is odd {Quiz 1 Fall 2026, version B}
Prove it by contraposition.
---
1. Proof by contraposition. $p$: $3n+1$ is even. $q$: $n$ is odd.
2. Contrapositive: if $n$ is even, then $3n+1$ is odd.
3. Assume $n=2k$ for an integer $k$.
4. $3n+1=6k+1=2(3k)+1$.
5. $3k$ is an integer, so $3n+1$ is odd.

**Therefore** if $3n+1$ is even then $n$ is odd. ∎
:::
::: q If 5 divides $n^2$ then 5 divides $n$ {Quiz 1 Fall 2026, version C}
Prove it by contraposition.
---
1. Proof by contraposition. $p$: 5 divides $n^2$. $q$: 5 divides $n$.
2. Contrapositive: if 5 does not divide $n$, then 5 does not divide $n^2$.
3. Assume 5 does not divide $n$. Then $n=5k+r$ with $k$ an integer and $r\in\{1,2,3,4\}$ (division by 5 leaves a remainder that is not 0).
4. $n^2=(5k+r)^2=25k^2+10kr+r^2=5(5k^2+2kr)+r^2$ (expand)
5. $r^2$ is $1,4,9,16$, which leave remainders $1,4,4,1$ when divided by 5.
6. So $n^2$ leaves remainder 1 or 4 when divided by 5, never 0. 5 does not divide $n^2$.

**Therefore** if 5 divides $n^2$ then 5 divides $n$. ∎
:::
::: q If $5n+2$ is even then $n$ is even, by contraposition {Spring 2026 Quiz 1, (III); Fall 2025 midterm (CSE), proof part}
---
1. Proof by contraposition. $p$: $5n+2$ is even. $q$: $n$ is even.
2. Contrapositive: if $n$ is odd, then $5n+2$ is odd.
3. Assume $n$ is odd: $n=2k+1$ for an integer $k$.
4. $5n+2=5(2k+1)+2=10k+7=2(5k+3)+1$.
5. $5k+3$ is an integer, so $5n+2$ is odd.

**Therefore** the contrapositive is true, so if $5n+2$ is even then $n$ is even. ∎
:::
::: q If $n^2+2n$ is divisible by 4 then $n$ is even, by contraposition {Fall 2025 final, Q4 (II)(a)}
---
1. Proof by contraposition. $p$: $n^2+2n$ is divisible by 4. $q$: $n$ is even.
2. Contrapositive: if $n$ is odd, then $n^2+2n$ is not divisible by 4.
3. Assume $n$ is odd: $n=2k+1$ for an integer $k$.
4. $n^2+2n=(2k+1)^2+2(2k+1)=4k^2+4k+1+4k+2$ (expand)
5. $=4k^2+8k+3=4(k^2+2k)+3$ (write as $4(\dots)+$ remainder)
6. $k^2+2k$ is an integer, so $n^2+2n$ leaves remainder 3 when divided by 4. It is not divisible by 4.

**Therefore** the contrapositive is true, so if $n^2+2n$ is divisible by 4 then $n$ is even. ∎
:::

## 6. Proof by contradiction
::: rule How to spot it and what to write
**Spot it:** "by contradiction", "irrational", "there is no largest ...", "is not ...", or a question that asks for both methods.

**Write these lines** (Lecture 2, slides 18 and 19):

1. "Proof by contradiction. Suppose $p$ **and** $\neg q$." (For a single statement $p$: "Suppose $\neg p$.")
2. Translate both with the definitions (even, odd, rational $=\frac ab$ with integers and $b\ne0$).
3. Algebra, one step per line, until you get a statement and its negation (for example "$n$ is even and odd", or "$x$ is irrational and rational").
4. "This is a contradiction. So the assumption $\neg q$ is false, and $q$ is true." ∎

Difference from contraposition: here you assume $p$ too, and the end is an impossible statement, not $\neg p$ by itself.
:::
::: q If $3n+2$ is odd, then $n$ is odd {Lecture 2, slide 19}
---
1. Proof by contradiction. $p$: $3n+2$ is odd. $q$: $n$ is odd. Suppose $p$ and $\neg q$: $3n+2$ is odd and $n$ is not odd.
2. $n$ is not odd, so $n$ is even: $n=2k$ for an integer $k$.
3. $3n+2=3(2k)+2=6k+2=2(3k+1)$ (substitute, take out 2)
4. $3k+1$ is an integer, so $3n+2$ is even, that is $\neg p$.
5. Now $p$ and $\neg p$ are both true: a contradiction.

**Therefore** the assumption is false, and if $3n+2$ is odd then $n$ is odd. ∎
:::
::: q If $n^3+5$ is odd then $n$ is even, by contradiction {Sheet 2, 1.4 Q2 (b)}
---
1. Proof by contradiction. Suppose $n^3+5$ is odd **and** $n$ is odd: $n=2k+1$.
2. $n^3+5=(2k+1)^3+5=8k^3+12k^2+6k+6=2(4k^3+6k^2+3k+3)$ (expand, take out 2)
3. So $n^3+5$ is even.
4. $n^3+5$ is both odd and even: a contradiction.

**Therefore** the assumption "$n$ is odd" is false, and $n$ is even. ∎
:::
::: q If $3n+2$ is even then $n$ is even, by contradiction {Sheet 2, 1.4 Q3 (b)}
---
1. Proof by contradiction. Suppose $3n+2$ is even **and** $n$ is odd: $n=2k+1$.
2. $3n+2=6k+5=2(3k+2)+1$, so $3n+2$ is odd.
3. $3n+2$ is both even and odd: a contradiction.

**Therefore** $n$ is even. ∎
:::
::: q If 4 divides $n^2$ then $n$ is even {Quiz 1 Fall 2026, version A}
Prove it by contradiction.
---
1. Proof by contradiction. Suppose 4 divides $n^2$ **and** $n$ is odd: $n=2k+1$.
2. $n^2=4k^2+4k+1=4(k^2+k)+1$ (expand, take out 4)
3. So $n^2$ leaves remainder 1 when divided by 4: 4 does not divide $n^2$.
4. This contradicts "4 divides $n^2$".

**Therefore** $n$ is even. ∎
:::
::: q If 3 divides $n^2$ then 3 divides $n$ {Quiz 1 Fall 2026, version B}
Prove it by contradiction.
---
1. Proof by contradiction. Suppose 3 divides $n^2$ **and** 3 does not divide $n$. Then $n=3k+1$ or $n=3k+2$ for an integer $k$.
2. Case $n=3k+1$: $n^2=9k^2+6k+1=3(3k^2+2k)+1$.
3. Case $n=3k+2$: $n^2=9k^2+12k+4=3(3k^2+4k+1)+1$.
4. In both cases $n^2$ leaves remainder 1 when divided by 3, so 3 does not divide $n^2$.
5. This contradicts "3 divides $n^2$".

**Therefore** 3 divides $n$. ∎
:::
::: q If $n$ is even then $n^2+1$ is odd {Quiz 1 Fall 2026, version C}
Prove it by contradiction.
---
1. Proof by contradiction. Suppose $n$ is even **and** $n^2+1$ is even (not odd). Let $n=2k$.
2. $n^2+1=4k^2+1=2(2k^2)+1$, so $n^2+1$ is odd.
3. $n^2+1$ is both even and odd: a contradiction.

**Therefore** $n^2+1$ is odd. ∎
:::
::: q If $x$ is irrational, then $5x-4$ is irrational {Fall 2026 midterm, Q1 (I) (3 marks)}
Prove it by contradiction.
---
1. Proof by contradiction. Suppose $x$ is irrational **and** $5x-4$ is rational.
2. Then $5x-4=\frac pq$ for some integers $p,q$ with $q\ne0$ (definition of rational).
3. $5x=\frac pq+4=\frac{p+4q}q$ (add 4 to both sides)
4. $x=\frac{p+4q}{5q}$ (divide by 5)
5. $p+4q$ and $5q$ are integers and $5q\ne0$, so $x$ is rational.
6. This contradicts "$x$ is irrational".

**Therefore** $5x-4$ is irrational. ∎

Marks: "by contradiction" 0.5, assumption 0.5, algebra 0.5, contradiction 1, conclusion 0.5.
:::
::: q The product of a nonzero rational and an irrational is irrational {Spring 2026 midterm (2 marks)}
---
1. Proof by contradiction. Let $r$ be rational with $r\ne0$, and $s$ irrational. Suppose $rs$ is rational.
2. $r=\frac ab$ with integers $a\ne0,b\ne0$, and $rs=\frac pq$ with integers $p,q$, $q\ne0$ (definition of rational).
3. $s=\frac pq\div\frac ab=\frac{pb}{qa}$ (divide by $r$, allowed because $r\ne0$)
4. $pb$ and $qa$ are integers and $qa\ne0$, so $s$ is rational.
5. This contradicts "$s$ is irrational".

**Therefore** $rs$ is irrational. ∎
:::
::: q If $5n+2$ is even then $n$ is even, by contradiction {Fall 2025 midterm (CSE), proof part}
---
1. Proof by contradiction. Suppose $5n+2$ is even **and** $n$ is odd: $n=2k+1$.
2. $5n+2=10k+7=2(5k+3)+1$, so $5n+2$ is odd.
3. $5n+2$ is both even and odd: a contradiction.

**Therefore** $n$ is even. ∎
:::
::: q If $n^2+2n$ is divisible by 4 then $n$ is even, by contradiction {Fall 2025 final, Q4 (II)(b)}
---
1. Proof by contradiction. Suppose $n^2+2n$ is divisible by 4 **and** $n$ is odd: $n=2k+1$.
2. $n^2+2n=4k^2+8k+3=4(k^2+2k)+3$ (same algebra as the contraposition proof)
3. So $n^2+2n$ leaves remainder 3 when divided by 4: it is not divisible by 4.
4. $n^2+2n$ is divisible by 4 and not divisible by 4: a contradiction.

**Therefore** the assumption "$n$ is odd" is false, and $n$ is even. ∎
:::
::: q There is no largest integer {Lecture 2, end-of-lecture quiz}
Prove it by contradiction.
---
1. Proof by contradiction. Suppose there is a largest integer $N$: $m\le N$ for every integer $m$.
2. $N+1$ is an integer (a sum of integers).
3. $N+1>N$, so $N+1$ is an integer larger than the largest integer.
4. This contradicts the choice of $N$.

**Therefore** there is no largest integer. ∎
:::

## 7. Equivalent statements and if-and-only-if
::: rule How to spot it and what to write
**Spot it:** "if and only if", "iff", "show these statements are equivalent".

**Write these lines:**

1. For $p\leftrightarrow q$: "We prove $p\to q$ and $q\to p$" (Table 8: $p\leftrightarrow q\equiv(p\to q)\land(q\to p)$).
2. Prove each direction with its own method (direct, contraposition or contradiction), and label it ($\Rightarrow$) and ($\Leftarrow$).
3. For three statements $p_1,p_2,p_3$: prove the circle $p_1\to p_2$, $p_2\to p_3$, $p_3\to p_1$.
4. "Both directions hold, so $p\leftrightarrow q$." ∎ One direction alone gets only half the marks.
:::
::: q Three equivalent statements about $n$ {Lecture 2, slides 20 and 21}
For an integer $n$: $p_1$: $n$ is even. $p_2$: $n-1$ is odd. $p_3$: $n^2$ is even. Show they are equivalent.
---
1. Plan: prove $p_1\to p_2$, $p_2\to p_3$ and $p_3\to p_1$.
2. $p_1\to p_2$ (direct). Suppose $n$ is even: $n=2k$. Then $n-1=2k-1=2(k-1)+1$. $k-1$ is an integer, so $n-1$ is odd.
3. $p_2\to p_3$ (direct). Suppose $n-1$ is odd: $n-1=2k+1$. Then $n=2k+2$ and $n^2=(2k+2)^2=4k^2+8k+4=2(2k^2+4k+2)$. So $n^2$ is even.
4. $p_3\to p_1$ (contraposition). Prove "if $n$ is odd, then $n^2$ is odd". Let $n=2k+1$: $n^2=4k^2+4k+1=2(2k^2+2k)+1$, odd.
5. All three conditionals in the circle hold.

**Therefore** $p_1$, $p_2$ and $p_3$ are equivalent. ∎
:::
::: q $n$ is odd if and only if $5n+6$ is odd {Sheet 2, 1.4 Q4}
Prove both directions.
---
1. We prove ($\Rightarrow$) "if $n$ is odd then $5n+6$ is odd" and ($\Leftarrow$) "if $5n+6$ is odd then $n$ is odd".
2. ($\Rightarrow$) Direct proof. Assume $n=2k+1$. Then $5n+6=10k+5+6=10k+11=2(5k+5)+1$, which is odd.
3. ($\Leftarrow$) Contraposition: prove "if $n$ is even, then $5n+6$ is even". Assume $n=2k$. Then $5n+6=10k+6=2(5k+3)$, which is even.
4. Both directions are proved.

**Therefore** $n$ is odd if and only if $5n+6$ is odd. ∎
:::
::: watch The sheet's model answer proves only one direction
It shows only ($\Rightarrow$). "If and only if" needs both directions, so write ($\Leftarrow$) too.
:::

## 8. Counterexample and true or false with a reason
::: rule How to spot it and what to write
**Spot it:** "disprove", "show it is false", "prove or disprove", "true or false, give a reason", and words like "every", "for all", "always".

**Write these lines:**

1. Write the verdict first: **True** or **False**.
2. **False** for a "for all" claim: one concrete counterexample is enough. Write the values, put them in, and show the claim fails there (Lecture 2, slide 22). Try small values first ($0,1,2,3$, $\{1\}$, $\{1,2\}$).
3. **True**: a short general reason from the definition that works for every case. An example is not a proof.
4. End with one sentence: "So the statement is false (true)."
:::
::: q Every positive integer is the sum of the squares of two integers {Lecture 2, slide 22}
Show that this statement is false.
---
1. The claim is a "for all" statement, so one counterexample disproves it.
2. Try $3$. The only squares not larger than 3 are $0^2=0$ and $1^2=1$ (since $2^2=4>3$).
3. A sum of two of them can only be $0+0=0$, $0+1=1$ or $1+1=2$. None is 3.
4. So 3 is not the sum of two squares.

**Therefore** 3 is a counterexample and the statement is false. ∎
:::
::: q Prove or disprove: (a) and (b) {Lecture 2, slide 33 (a), (b)}
For integers $x,y$: (a) if $xy$ is a multiple of 10, then $x$ is a multiple of 10 or $y$ is a multiple of 10. (b) The contrapositive of (a).
---
1. (a) **False.** Counterexample $x=2$, $y=5$: $xy=10$ is a multiple of 10, but neither 2 nor 5 is a multiple of 10.
2. (b) The contrapositive is "if $x$ is not a multiple of 10 **and** $y$ is not a multiple of 10, then $xy$ is not a multiple of 10" (De Morgan turns "or" into "and").
3. A statement and its contrapositive are equivalent, so (b) is **false** too. The same pair $x=2$, $y=5$ shows it: neither is a multiple of 10, but $xy=10$ is.

**Therefore** (a) and (b) are both false. (Part (c), the converse, is true: section 4.)
:::
::: q Three "for all" claims to disprove {Quiz 1 Fall 2026, versions A, B and C}
(A) $n^2\ge n+1$ for all positive integers $n$. (B) Every positive integer is a perfect square. (C) Every positive integer is prime.
---
1. (A) **False.** Take $n=1$: $n^2=1$ and $n+1=2$, and $1\ge2$ is false.
2. (B) **False.** Take $n=2$: $1^2=1<2<4=2^2$, so no integer squares to 2. 2 is not a perfect square.
3. (C) **False.** Take $n=4=2\cdot2$: it has the divisor 2, so it is not prime. ($n=1$ also works: a prime must be greater than 1.)

**Therefore** each claim is false, shown by one counterexample.
:::
::: q $x^2>x$ for every real $x$ {Lecture 2, end-of-lecture quiz}
Disprove it.
---
1. One counterexample is enough. Take $x=\frac12$.
2. $x^2=\frac14$ and $x=\frac12$. $\frac14>\frac12$ is false.

**Therefore** the statement is false. ($x=0$ and $x=1$ also work, since $x^2=x$ there.)
:::
::: q True or false (2 marks) {Fall 2026 midterm, Q1 (IV)}
(1) "$p$ only if $q$" means $q\to p$. (2) $a_n=a_{n-1}+2a_{n-2}$ with $a_0=1,a_1=2$ gives 1, 2, 4, 10. (3) $A\times B=B\times A$. (4) Every tree is bipartite.
---
1. (1) **False.** "$p$ only if $q$" means $p\to q$ (Lecture 1, slide 26). $q\to p$ is its converse, and the two differ when $p=F,q=T$.
2. (2) **False.** $a_2=a_1+2a_0=2+2=4$, $a_3=a_2+2a_1=4+4=8$. The terms are 1, 2, 4, 8, not 10.
3. (3) **False.** Counterexample $A=\{1\}$, $B=\{2\}$: $A\times B=\{(1,2)\}$ and $B\times A=\{(2,1)\}$, and $(1,2)\ne(2,1)$ because pairs are ordered.
4. (4) **True.** A tree has no circuits, so it has no odd cycle. Pick any vertex as the root and colour the levels red, blue, red, ... Every edge joins a vertex at level $j$ to one at level $j+1$, so it joins two different colours. So every tree is bipartite.

**Therefore** F, F, F, T.
:::
::: q True or false, with a reason (4 marks) {Fall 2025 final, Q3 (II); Sheet 3, practice sheet true or false}
(a) If $A\subset B$ and $B\subset C$, then $A\subset C$ and $A\ne C$. (b) $R=\{(a,b)\mid a^2=b^2\}$ on the integers is reflexive and symmetric but not transitive. (c) If $|A\times B|=|B\times A|$ then $|A|=|B|$. (d) The empty relation on a non-empty set is symmetric and transitive.
---
1. (a) With $\subset$ meaning **proper** subset (Lecture 3, slide 16): **True.** Take $x\in A$. Then $x\in B$ (since $A\subseteq B$), so $x\in C$ (since $B\subseteq C$). So $A\subseteq C$. Also $B\ne C$ gives an element $z\in C$ with $z\notin B$; then $z\notin A$ (because $A\subseteq B$). So $A\ne C$, and $A\subset C$.
2. (a) With $\subset$ allowing equality (the model answer): **False**, because $A=B=C=\{1\}$ gives $A\subseteq B$, $B\subseteq C$ but $A=C$. In the exam, write which meaning you use and give that line.
3. (b) **False.** Reflexive: $a^2=a^2$ for every $a$. Symmetric: $a^2=b^2$ gives $b^2=a^2$. Transitive: $a^2=b^2$ and $b^2=c^2$ give $a^2=c^2$, so $(a,c)\in R$. It **is** transitive, so "not transitive" is false.
4. (c) **False.** $|A\times B|=|A|\cdot|B|=|B|\cdot|A|=|B\times A|$ for all sets. Counterexample $A=\{1\}$, $B=\{1,2\}$: both products have 2 elements, but $|A|=1\ne2=|B|$.
5. (d) **True.** $R=\varnothing$ has no pairs. Symmetric: "if $(a,b)\in R$ then $(b,a)\in R$" never has a true "if", so it is vacuously true. Transitive: the same reason. (It is **not** reflexive: the set has some element $a$, and $(a,a)\notin\varnothing$.)

**Therefore** (a) true for proper subsets (false if $\subset$ allows equality), (b) false, (c) false, (d) true.
:::
::: watch Part (a) in the model answer
The model answer says (a) is false with $A=B=C$. That only works if $\subset$ allows equality. The lecture uses $\subset$ for a proper subset, and then (a) is true. Write both lines in the exam.
:::

## 9. Find the mistake in a proof
::: rule How to spot it and what to write
**Spot it:** "find the mistake", "what is wrong", "is this solution right", a list of numbered steps.

**Write these lines:**

1. Check each step and its reason. Say "steps 1 to ... are valid" for the good ones.
2. Look for: division by something that may be 0, squaring (a one-way step that adds roots), using what you want to prove, a "for all" proved by one example.
3. Name the wrong step, and say exactly why it is wrong.
4. If it is an equation, put every answer back into the **original** equation and keep only those that work.
:::
::: q "1 = 2" {Lecture 2, slide 23}
$a=b$ are equal positive integers. Steps: (1) $a=b$ (2) $a^2=ab$ (3) $a^2-b^2=ab-b^2$ (4) $(a-b)(a+b)=b(a-b)$ (5) $a+b=b$ (6) $2b=b$ (7) $2=1$. Find the mistake.
---
1. Step 2: multiply both sides of (1) by $a$. Valid.
2. Step 3: subtract $b^2$ from both sides. Valid.
3. Step 4: factor both sides ($a^2-b^2=(a-b)(a+b)$). Valid.
4. Step 5 divides both sides by $a-b$. But $a=b$, so $a-b=0$. Division by zero is not allowed.
5. Steps 6 and 7 are valid algebra, but they start from the false line 5.

**Therefore** the mistake is **step 5**: it divides by $a-b=0$. ∎
:::
::: q Is this solution right? {Sheet 2, 1.4 Q5}
$\sqrt{x+3}=3-x$. Square: $x+3=x^2-6x+9$, so $0=x^2-7x+6=(x-1)(x-6)$, so $x=1$ or $x=6$.
---
1. The algebra after squaring is right: $x+3=x^2-6x+9$ gives $x^2-7x+6=(x-1)(x-6)=0$.
2. Squaring is a one-way step: $a=b\to a^2=b^2$, but $a^2=b^2$ does not give $a=b$. It can add false roots, so test each root in the original equation.
3. $x=1$: $\sqrt{1+3}=2$ and $3-1=2$. Equal ✓
4. $x=6$: $\sqrt{6+3}=3$ but $3-6=-3$. $3\ne-3$ ✗

**Therefore** the solution is **not** right: only $x=1$ solves the equation. $x=6$ is a false root added by the squaring step. ∎
:::

## 10. Equivalence and tautology by the laws of logic
::: rule How to spot it and what to write
**Spot it:** "show ... is logically equivalent to ... using the laws", "show it is a tautology without a truth table", "simplify".

**Write these lines** (Lecture 2, slides 9 and 10): one law per line, with the law's name on the right.

1. Remove every arrow: $a\to b\equiv\neg a\lor b$ and $a\leftrightarrow b\equiv(a\land b)\lor(\neg a\land\neg b)$.
2. Push $\neg$ inside with De Morgan, and remove $\neg\neg$ (double negation).
3. Use commutative and associative laws to put $x$ next to $\neg x$, then negation law ($x\lor\neg x\equiv T$, $x\land\neg x\equiv F$).
4. Finish with domination ($x\lor T\equiv T$) or identity ($x\lor F\equiv x$).
5. Tautology: the chain must end in **T**. Equivalence: transform one side into the other, or both sides into the same formula.
:::
::: q $\neg(p\lor(\neg p\land q))\equiv\neg p\land\neg q$ {Lecture 2, slide 9}
---
1. $\neg(p\lor(\neg p\land q))\equiv\neg p\land\neg(\neg p\land q)$ (second De Morgan law)
2. $\equiv\neg p\land[\neg(\neg p)\lor\neg q]$ (first De Morgan law)
3. $\equiv\neg p\land(p\lor\neg q)$ (double negation law)
4. $\equiv(\neg p\land p)\lor(\neg p\land\neg q)$ (second distributive law)
5. $\equiv F\lor(\neg p\land\neg q)$ (negation law: $\neg p\land p\equiv F$)
6. $\equiv(\neg p\land\neg q)\lor F$ (commutative law for disjunction)
7. $\equiv\neg p\land\neg q$ (identity law for F)

**Therefore** $\neg(p\lor(\neg p\land q))\equiv\neg p\land\neg q$. ∎
:::
::: q $(p\land q)\to(p\lor q)$ is a tautology {Lecture 2, slide 10}
---
1. $(p\land q)\to(p\lor q)\equiv\neg(p\land q)\lor(p\lor q)$ (conditional law $a\to b\equiv\neg a\lor b$)
2. $\equiv(\neg p\lor\neg q)\lor(p\lor q)$ (first De Morgan law)
3. $\equiv(\neg p\lor p)\lor(\neg q\lor q)$ (associative and commutative laws for disjunction)
4. $\equiv T\lor T$ (negation law)
5. $\equiv T$ (domination law)

**Therefore** $(p\land q)\to(p\lor q)$ is a tautology. ∎
:::
::: q Six tautologies by the laws {Sheet 2, 1.3 Q3}
Show each is a tautology: (a) $[\neg p\land(p\lor q)]\to q$ (b) $p\to(p\lor q)$ (c) $\neg p\to(p\to q)$ (d) $(p\land q)\to(p\to q)$ (e) $\neg(p\to q)\to p$ (f) $\neg(p\to q)\to\neg q$
---
**(a)**

1. $[\neg p\land(p\lor q)]\to q\equiv\neg[\neg p\land(p\lor q)]\lor q$ (conditional law)
2. $\equiv[p\lor\neg(p\lor q)]\lor q$ (first De Morgan law, double negation)
3. $\equiv[p\lor(\neg p\land\neg q)]\lor q$ (second De Morgan law)
4. $\equiv[(p\lor\neg p)\land(p\lor\neg q)]\lor q$ (distributive law)
5. $\equiv[T\land(p\lor\neg q)]\lor q\equiv(p\lor\neg q)\lor q$ (negation law, identity law)
6. $\equiv p\lor(\neg q\lor q)\equiv p\lor T\equiv T$ (associative, negation, domination laws)

**(b)**

1. $p\to(p\lor q)\equiv\neg p\lor(p\lor q)$ (conditional law)
2. $\equiv(\neg p\lor p)\lor q\equiv T\lor q\equiv T$ (associative, negation, domination laws)

**(c)**

1. $\neg p\to(p\to q)\equiv\neg\neg p\lor(\neg p\lor q)$ (conditional law, twice)
2. $\equiv p\lor(\neg p\lor q)$ (double negation)
3. $\equiv(p\lor\neg p)\lor q\equiv T\lor q\equiv T$ (associative, negation, domination laws)

**(d)**

1. $(p\land q)\to(p\to q)\equiv\neg(p\land q)\lor(\neg p\lor q)$ (conditional law, twice)
2. $\equiv(\neg p\lor\neg q)\lor(\neg p\lor q)$ (first De Morgan law)
3. $\equiv(\neg p\lor\neg p)\lor(\neg q\lor q)$ (associative and commutative laws)
4. $\equiv\neg p\lor T\equiv T$ (idempotent, negation, domination laws)

**(e)**

1. $\neg(p\to q)\to p\equiv\neg\neg(p\to q)\lor p$ (conditional law)
2. $\equiv(\neg p\lor q)\lor p$ (double negation, conditional law)
3. $\equiv(\neg p\lor p)\lor q\equiv T\lor q\equiv T$ (commutative and associative, negation, domination laws)

**(f)**

1. $\neg(p\to q)\to\neg q\equiv\neg\neg(p\to q)\lor\neg q$ (conditional law)
2. $\equiv(\neg p\lor q)\lor\neg q$ (double negation, conditional law)
3. $\equiv\neg p\lor(q\lor\neg q)\equiv\neg p\lor T\equiv T$ (associative, negation, domination laws)

**Therefore** all six are tautologies. ∎ (The same six by truth table are in section 11.)
:::
::: q $\neg(p\leftrightarrow q)\equiv p\leftrightarrow\neg q$ by laws {Sheet 2, 1.3 Q4}
---
Left side:

1. $\neg(p\leftrightarrow q)\equiv\neg[(p\land q)\lor(\neg p\land\neg q)]$ (Table 8)
2. $\equiv\neg(p\land q)\land\neg(\neg p\land\neg q)$ (second De Morgan law)
3. $\equiv(\neg p\lor\neg q)\land(p\lor q)$ (first De Morgan law twice, double negation)

Right side:

4. $p\leftrightarrow\neg q\equiv(p\land\neg q)\lor(\neg p\land q)$ (Table 8 with $\neg q$ for $q$, double negation)
5. $\equiv[(p\land\neg q)\lor\neg p]\land[(p\land\neg q)\lor q]$ (distributive law)
6. $\equiv[(p\lor\neg p)\land(\neg q\lor\neg p)]\land[(p\lor q)\land(\neg q\lor q)]$ (distributive and commutative laws)
7. $\equiv[T\land(\neg q\lor\neg p)]\land[(p\lor q)\land T]$ (negation law)
8. $\equiv(\neg p\lor\neg q)\land(p\lor q)$ (identity and commutative laws)

**Therefore** both sides equal $(\neg p\lor\neg q)\land(p\lor q)$, so $\neg(p\leftrightarrow q)\equiv p\leftrightarrow\neg q$. ∎
:::

## 11. Equivalence by truth table
::: rule How to spot it and what to write
**Spot it:** "show using a truth table", "construct a truth table to show", "not equivalent", "tautology" (when laws are not asked for).

**Write these lines:**

1. $n$ letters give $2^n$ rows, in the lecture order (TT, TF, FT, FF).
2. One column per piece, inside brackets first. $\to$ is F only for T→F; $\leftrightarrow$ is T when both sides match.
3. **Equivalent:** "The columns of $A$ and $B$ agree in every row, so $A\equiv B$."
4. **Not equivalent:** one row where they differ is enough: "In row ..., $A$ is T and $B$ is F, so $A\not\equiv B$."
5. **Tautology:** "The last column is T in every row, so it is a tautology."
:::
::: q $p\to q\equiv\neg q\to\neg p$ {Lecture 1, slides 34 and 35}
Show with a truth table that a conditional and its contrapositive are equivalent.
---
| $p$ | $q$ | $\neg p$ | $\neg q$ | $p\to q$ | $\neg q\to\neg p$ |
|---|---|---|---|---|---|
| T | T | F | F | **T** | **T** |
| T | F | F | T | **F** | **F** |
| F | T | T | F | **T** | **T** |
| F | F | T | T | **T** | **T** |

1. Two letters, so 4 rows. Columns $\neg p$, $\neg q$, then the two conditionals (F only for T→F).
2. The last two columns agree in every row.

**Therefore** $p\to q\equiv\neg q\to\neg p$. ∎
:::
::: q Converse and inverse are not equivalent to $p\to q$ {Lecture 1, slide 36}
---
| $p$ | $q$ | $p\to q$ | $\neg p\to\neg q$ (inverse) | $q\to p$ (converse) |
|---|---|---|---|---|
| T | T | T | T | T |
| T | F | **F** | **T** | **T** |
| F | T | **T** | **F** | **F** |
| F | F | T | T | T |

1. In row 2 ($p=T,q=F$), $p\to q$ is F but the inverse and the converse are T.
2. One different row is enough.

**Therefore** neither the converse nor the inverse is equivalent to $p\to q$. (The converse and the inverse agree in every row, so they are equivalent to each other.) ∎
:::
::: q $\neg p\lor q\equiv p\to q$ {Lecture 2, slide 4}
---
| $p$ | $q$ | $\neg p$ | $\neg p\lor q$ | $p\to q$ |
|---|---|---|---|---|
| T | T | F | **T** | **T** |
| T | F | F | **F** | **F** |
| F | T | T | **T** | **T** |
| F | F | T | **T** | **T** |

**Therefore** the last two columns agree in every row, so $\neg p\lor q\equiv p\to q$. ∎
:::
::: q De Morgan's second law $\neg(p\lor q)\equiv\neg p\land\neg q$ {Lecture 2, slide 5}
---
| $p$ | $q$ | $\neg p$ | $\neg q$ | $p\lor q$ | $\neg(p\lor q)$ | $\neg p\land\neg q$ |
|---|---|---|---|---|---|---|
| T | T | F | F | T | **F** | **F** |
| T | F | F | T | T | **F** | **F** |
| F | T | T | F | T | **F** | **F** |
| F | F | T | T | F | **T** | **T** |

**Therefore** the last two columns agree in every row, so the law holds. ∎
:::
::: q Six tautologies by truth table {Sheet 2, 1.3 Q3}
(a) $[\neg p\land(p\lor q)]\to q$ (b) $p\to(p\lor q)$ (c) $\neg p\to(p\to q)$ (d) $(p\land q)\to(p\to q)$ (e) $\neg(p\to q)\to p$ (f) $\neg(p\to q)\to\neg q$
---
| $p$ | $q$ | $\neg p\land(p\lor q)$ | $p\to q$ | $\neg(p\to q)$ | (a) | (b) | (c) | (d) | (e) | (f) |
|---|---|---|---|---|---|---|---|---|---|---|
| T | T | F | T | F | **T** | **T** | **T** | **T** | **T** | **T** |
| T | F | F | F | T | **T** | **T** | **T** | **T** | **T** | **T** |
| F | T | T | T | F | **T** | **T** | **T** | **T** | **T** | **T** |
| F | F | F | T | F | **T** | **T** | **T** | **T** | **T** | **T** |

1. Each final column uses: a conditional is F only when the left is T and the right is F. That never happens here. For example (f) in row 2: $\neg(p\to q)=T$ and $\neg q=T$, so $T\to T=T$.

**Therefore** all six columns are T in every row: all six are tautologies. ∎
:::
::: q $\neg(p\leftrightarrow q)\equiv p\leftrightarrow\neg q$ by truth table {Sheet 2, 1.3 Q4}
---
| $p$ | $q$ | $p\leftrightarrow q$ | $\neg(p\leftrightarrow q)$ | $\neg q$ | $p\leftrightarrow\neg q$ |
|---|---|---|---|---|---|
| T | T | T | **F** | F | **F** |
| T | F | F | **T** | T | **T** |
| F | T | F | **T** | F | **T** |
| F | F | T | **F** | T | **F** |

**Therefore** the bold columns agree in every row, so $\neg(p\leftrightarrow q)\equiv p\leftrightarrow\neg q$. ∎
:::
::: q $(p\to q)\to r$ and $p\to(q\to r)$ are not equivalent {Sheet 2, 1.3 Q5}
---
1. One row where they differ is enough. Take $p=F$, $q=F$, $r=F$.
2. $(p\to q)\to r=(F\to F)\to F=T\to F=$ **F**.
3. $p\to(q\to r)=F\to(F\to F)=F\to T=$ **T**.
4. The values differ in this row. (They also differ at $p=F$, $q=T$, $r=F$.)

**Therefore** $(p\to q)\to r\not\equiv p\to(q\to r)$. ∎
:::
::: q $(p\leftrightarrow q)\oplus(\neg p\leftrightarrow q)$ is a tautology {Sheet 1, 1.1 Q11 (d)}
---
| $p$ | $q$ | $\neg p$ | $p\leftrightarrow q$ | $\neg p\leftrightarrow q$ | (d) |
|---|---|---|---|---|---|
| T | T | F | T | F | **T** |
| T | F | F | F | T | **T** |
| F | T | T | F | T | **T** |
| F | F | T | T | F | **T** |

1. $\oplus$ is T when the two sides differ. $\neg p\leftrightarrow q$ is always the opposite of $p\leftrightarrow q$, so they always differ.

**Therefore** the last column is T in every row: it is a tautology. ∎
:::

## 12. Set identities (laws, membership table, element argument)
::: rule How to spot it and what to write
**Spot it:** "prove the set identity", "show $X=Y$", "membership table", "prove or disprove" with $\cup,\cap,-,\overline{\ },\oplus$.

**Three ways** (Lecture 3, slide 34). Write the one the question asks for:

1. **Laws:** rewrite $A-B=A\cap\overline B$, then one set law per line with its name (distributive, De Morgan, complement $A\cup\overline A=U$, identity $X\cap U=X$, ...), until you reach the other side.
2. **Membership table:** $2^n$ rows of 1 and 0, a column per piece, and "the two final columns are identical, so the identity holds".
3. **Element argument (each side is a subset of the other):** "Let $x\in$ left side. Then ... so $x\in$ right side. So left $\subseteq$ right." Then the other direction. "So the two sets are equal."

To **disprove**, give small sets (like $A=\{1\}$, $B=\{2\}$) and compute both sides.
:::
::: q Distributive law by membership table {Lecture 3, slide 35}
Show $A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$ with a membership table.
---
| $A$ | $B$ | $C$ | $B\cap C$ | $A\cup(B\cap C)$ | $A\cup B$ | $A\cup C$ | $(A\cup B)\cap(A\cup C)$ |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | **1** | 1 | 1 | **1** |
| 1 | 1 | 0 | 0 | **1** | 1 | 1 | **1** |
| 1 | 0 | 1 | 0 | **1** | 1 | 1 | **1** |
| 1 | 0 | 0 | 0 | **1** | 1 | 1 | **1** |
| 0 | 1 | 1 | 1 | **1** | 1 | 1 | **1** |
| 0 | 1 | 0 | 0 | **0** | 1 | 0 | **0** |
| 0 | 0 | 1 | 0 | **0** | 0 | 1 | **0** |
| 0 | 0 | 0 | 0 | **0** | 0 | 0 | **0** |

1. Three sets give $2^3=8$ rows. 1 means "in the set", 0 means "not in it".
2. $\cap$ is 1 only when both are 1. $\cup$ is 1 when at least one is 1.

**Therefore** columns 5 and 8 are identical in every row, so the identity holds. ∎
:::
::: q Prove or disprove four set statements {Lecture 3, slide 60}
(a) $A\cap(B-A)=A$. (b) $A\cup(B-A)=A\cup B$. (c) $A-B=B-A$. (d) $A\cup B=A\cap B$.
---
1. (a) **False.** $B-A$ has no element of $A$, so $A\cap(B-A)=\varnothing$. Counterexample $A=\{1\}$, $B=\{2\}$: $A\cap(B-A)=\{1\}\cap\{2\}=\varnothing\ne\{1\}=A$.
2. (b) **True.** $A\cup(B-A)=A\cup(B\cap\overline A)$ (definition of difference)
3. $=(A\cup B)\cap(A\cup\overline A)$ (distributive law)
4. $=(A\cup B)\cap U$ (complement law)
5. $=A\cup B$ (identity law)
6. (c) **False.** $A=\{1\}$, $B=\{2\}$: $A-B=\{1\}\ne\{2\}=B-A$.
7. (d) **False.** $A=\{1\}$, $B=\{2\}$: $A\cup B=\{1,2\}\ne\varnothing=A\cap B$.

**Therefore** only (b) is true.
:::
::: q If $A-B=\varnothing$ then $A\subseteq B$ {Sheet 3, practice sheet true or false}
---
1. **True.** Element argument. Let $x\in A$.
2. Suppose $x\notin B$. Then $x\in A-B$ (definition of difference). But $A-B=\varnothing$ has no elements: a contradiction.
3. So $x\in B$. Every element of $A$ is in $B$.

**Therefore** $A\subseteq B$. ∎
:::
::: q $A\oplus B=(A\cup B)-(A\cap B)$ {Sheet 3, practice sheet true or false}
---
| $A$ | $B$ | $A-B$ | $B-A$ | $A\oplus B=(A-B)\cup(B-A)$ | $A\cup B$ | $A\cap B$ | $(A\cup B)-(A\cap B)$ |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 0 | 0 | **0** | 1 | 1 | **0** |
| 1 | 0 | 1 | 0 | **1** | 1 | 0 | **1** |
| 0 | 1 | 0 | 1 | **1** | 1 | 0 | **1** |
| 0 | 0 | 0 | 0 | **0** | 0 | 0 | **0** |

**Therefore** the two bold columns agree in every row, so the statement is **true**. ∎
:::
::: tip Set statements in the true or false questions
$A\times B\ne B\times A$ and the proper-subset chain are in section 8 (Fall 2026 midterm Q1 (IV), Fall 2025 final Q3 (II)).
:::

## 13. Relation properties
::: rule How to spot it and what to write
**Spot it:** "reflexive", "symmetric", "transitive", "is $R$ ...? justify".

**Write these lines** (Lecture 3, slides 55 to 58):

1. Reflexive: $(a,a)\in R$ for **every** $a$. Yes: "put $b=a$: ... is true for every $a$". No: name one missing $(a,a)$.
2. Symmetric: $(a,b)\in R\Rightarrow(b,a)\in R$. Yes: "swap $a$ and $b$: the rule says the same". No: one pair $(a,b)\in R$ with $(b,a)\notin R$, with numbers.
3. Transitive: $(a,b),(b,c)\in R\Rightarrow(a,c)\in R$. Yes: a general reason. No: one chain $(a,b),(b,c)\in R$ with $(a,c)\notin R$.
4. An "if" that never starts (no pairs) is vacuously true.
:::
::: q The six relations on the integers {Lecture 3, slides 55 to 57}
$R_1$: $a\le b$. $R_2$: $a>b$. $R_3$: $a=b$ or $a=-b$. $R_4$: $a=b$. $R_5$: $a=b+1$. $R_6$: $a+b\le3$. Which are reflexive? Symmetric? (Transitive is added here because the final asks it.)
---
1. $R_1$: reflexive, since $a\le a$ for every $a$. Not symmetric: $3\le4$ but $4\not\le3$. Transitive: $a\le b$ and $b\le c$ give $a\le c$.
2. $R_2$: not reflexive: $3>3$ is false. Not symmetric: $4>3$ but $3\not>4$. Transitive: $a>b>c$ gives $a>c$.
3. $R_3$: reflexive, $a=a$. Symmetric: $a=\pm b$ gives $b=\pm a$. Transitive: $a=\pm b$ and $b=\pm c$ give $a=\pm c$.
4. $R_4$: reflexive, symmetric and transitive (equality).
5. $R_5$: not reflexive: $3\ne3+1$. Not symmetric: $(4,3)\in R_5$ since $4=3+1$, but $3\ne4+1$. Not transitive: $(3,2)$ and $(2,1)$ are in $R_5$, but $3\ne1+1$.
6. $R_6$: not reflexive: $(4,4)$ gives $8\not\le3$. Symmetric: $a+b=b+a$. Not transitive: $(2,1)$ and $(1,2)$ are in $R_6$ ($3\le3$), but $(2,2)$ gives $4\not\le3$.

**Therefore** reflexive: $R_1,R_3,R_4$. Symmetric: $R_3,R_4,R_6$. Transitive: $R_1,R_2,R_3,R_4$.
:::
::: q Equality, subset and "greater than" {Lecture 3, slides 56 and 58}
Are $=$, $\subseteq$ and $>$ reflexive? Symmetric?
---
1. $=$: reflexive, every $x$ has $x=x$. Symmetric: $x=y$ gives $y=x$.
2. $\subseteq$ on sets: reflexive, $A\subseteq A$ for every set $A$ (every element of $A$ is in $A$). Not symmetric: $\{1\}\subseteq\{1,2\}$ but $\{1,2\}\not\subseteq\{1\}$.
3. $>$: not reflexive, $x>x$ is never true (for example $5>5$ is false). Not symmetric: $5>3$ but $3>5$ is false.

**Therefore** $=$ is reflexive and symmetric, $\subseteq$ is reflexive only, $>$ is neither.
:::
::: q Relations given as lists of pairs {Sheet 3, Q6}
On $\{1,2,3,4\}$: (a) $\{(1,1),(1,2),(2,1),(2,2),(3,3),(4,4)\}$ (b) $\{(2,4),(4,2)\}$ (c) $\{(1,1),(2,2),(3,3),(4,4)\}$ (d) $\{(1,3),(1,4),(2,3),(2,4),(3,1),(3,4)\}$. Reflexive? Symmetric?
---
1. (a) $(1,1),(2,2),(3,3),(4,4)$ are all in: reflexive. $(1,2)$ and $(2,1)$ are both in, loops are their own reverse: symmetric.
2. (b) $(1,1)\notin R$: not reflexive. $(2,4)$ and $(4,2)$ are both in: symmetric.
3. (c) all four loops are in: reflexive. Every pair is a loop: symmetric.
4. (d) $(1,1)\notin R$: not reflexive. $(1,4)\in R$ but $(4,1)\notin R$: not symmetric.

**Therefore** (a) R, S. (b) S only. (c) R, S. (d) neither.
:::
::: q Relations given by a rule on the integers {Sheet 3, Q7}
(a) $x\ne y$ (b) $xy\ge1$ (c) $x=y+1$ or $x=y-1$ (d) $x\equiv y\pmod7$ (e) $x$ is a multiple of $y$ (f) $x,y$ both negative or both nonnegative. Reflexive? Symmetric?
---
1. (a) Not reflexive: $(1,1)$ fails since $1\ne1$ is false. Symmetric: $x\ne y$ gives $y\ne x$.
2. (b) Not reflexive: $(0,0)$ gives $0\ge1$, false. Symmetric: $yx=xy\ge1$.
3. (c) Not reflexive: $(1,1)$ fails since $1=2$ and $1=0$ are false. Symmetric: $x=y+1$ means $y=x-1$, and $x=y-1$ means $y=x+1$, so $(y,x)\in R$.
4. (d) Reflexive: $x-x=0=7\cdot0$. Symmetric: $x-y=7k$ gives $y-x=7(-k)$.
5. (e) Reflexive: $x=1\cdot x$ (also $0=1\cdot0$). Not symmetric: $(6,3)\in R$ since $6=2\cdot3$, but 3 is not a multiple of 6.
6. (f) Reflexive: $x$ is on the same side of 0 as itself. Symmetric: the sentence does not change when $x,y$ swap.

**Therefore** reflexive: (d), (e), (f). Symmetric: (a), (b), (c), (d), (f).
:::
::: q If $R_1$ and $R_2$ are reflexive, so is $R_1\cap R_2$ {Sheet 3, practice sheet true or false}
Both are relations on a set $A$.
---
1. **True.** Let $a\in A$.
2. $R_1$ is reflexive, so $(a,a)\in R_1$. $R_2$ is reflexive, so $(a,a)\in R_2$.
3. So $(a,a)\in R_1\cap R_2$ (definition of intersection). This holds for every $a\in A$.

**Therefore** $R_1\cap R_2$ is reflexive. ∎
:::
::: tip Relation statements in the final
$a^2=b^2$ (it is transitive) and the empty relation (symmetric and transitive, not reflexive) are proved in section 8, Fall 2025 final Q3 (II)(b) and (d).
:::

## 14. Graph and tree facts
::: rule How to spot it and what to write
**Spot it:** "can a graph have ...", "is it bipartite? justify", "are they isomorphic? justify", "is it a tree", "show that ...".

**Write these lines:**

1. **Degree question:** add the degrees. Handshake: $\sum\deg(v)=2|E|$ must be even. Odd sum: "no such graph". In a simple graph each degree is at most $n-1$.
2. **Bipartite yes:** give $V_1$ and $V_2$, and say every edge goes from $V_1$ to $V_2$ (check each edge). **Bipartite no:** colour $v$ red, its neighbours blue, ...; name the edge whose ends get the same colour, and the odd cycle (a triangle). A tree is always bipartite.
3. **Not isomorphic:** name **one** invariant that differs: number of vertices, number of edges, sorted degree list, a triangle, or how the special vertices are joined.
4. **Isomorphic:** same counts and degrees, then write $f$ (one-to-one and onto) and check **every** edge: $uv$ edge $\Rightarrow f(u)f(v)$ edge. Same number of edges, so $f$ keeps non-edges too. Same degrees alone is not a proof.
5. **Tree:** connected and no simple circuit. Check: $n$ vertices and $n-1$ edges.
:::
::: q Handshake theorem {Lecture 4, degree theorems (proof added here, the slide states it)}
Show that $\sum_v\deg(v)=2|E|$ in an undirected graph, and that the number of vertices of odd degree is even.
---
1. Every edge has two ends. An edge $uv$ with $u\ne v$ adds 1 to $\deg(u)$ and 1 to $\deg(v)$. A loop at $v$ adds 2 to $\deg(v)$.
2. So every edge adds exactly 2 to the sum of all degrees: $\sum_v\deg(v)=2|E|$.
3. Split the sum: (sum of the even degrees) + (sum of the odd degrees) $=2|E|$, which is even.
4. The sum of the even degrees is even, so the sum of the odd degrees is even (even minus even).
5. A sum of odd numbers is even only when there is an even number of them.

**Therefore** $\sum\deg(v)=2|E|$, and the number of odd-degree vertices is even. (Directed version: each edge has one start and one end, so $\sum\deg^-(v)=\sum\deg^+(v)=|E|$.) ∎
:::
::: q Can a simple graph have 15 vertices, each of degree 5? {Sheet 4, Q3; Lecture 4, end-of-lecture quiz}
---
1. The sum of the degrees would be $15\cdot5=75$.
2. By the handshake theorem the sum of the degrees is $2|E|$, which is always even.
3. 75 is odd, so it cannot equal $2|E|$. (Same fact: 15 vertices of odd degree is an odd number of odd vertices.)

**Therefore** no such graph exists. ∎
:::
::: q A tree with $n$ vertices has $n-1$ edges {Lecture 5, slide 21, Theorem 2 (proof added here, the slide states it)}
---
1. Induction on $n$. Let $P(n)$: every tree with $n$ vertices has $n-1$ edges, for $n\ge1$.
2. **Basis step** ($n=1$): a tree with one vertex has no edge (a loop would be a circuit), and $1-1=0$. True.
3. **Inductive hypothesis:** assume every tree with $k$ vertices has $k-1$ edges, for an arbitrary $k\ge1$.
4. **To show:** a tree $T$ with $k+1$ vertices has $k$ edges.
5. $T$ has a leaf: take a longest simple path in $T$. Its last vertex $v$ has no other neighbour (another neighbour on the path would make a circuit, one off the path would make a longer path). So $\deg(v)=1$.
6. Remove $v$ and its one edge. What is left is still connected (no path between two other vertices passes through a vertex of degree 1) and has no circuit. So it is a tree with $k$ vertices, and has $k-1$ edges (inductive hypothesis).
7. Put $v$ back: $T$ has $(k-1)+1=k=(k+1)-1$ edges. This completes the inductive step.

**Therefore**, by mathematical induction, every tree with $n$ vertices has $n-1$ edges. ∎
:::
::: q Which graphs are trees? {Lecture 5, slide 14}
On vertices $a,\dots,f$: $G_1$: $ac, bc, cd, cf, ef$. $G_2$: $ac, af, be, df, ef$. $G_3$: $ab, ac, ad, be, cf, de$. $G_4$: $af, be, bd, ce$.
---
1. $G_4$ is not connected: $\{a,f\}$ has no edge to $\{b,c,d,e\}$. **Not a tree.**
2. $G_3$ has the simple circuit $e,b,a,d,e$ (edges $eb, ba, ad, de$). **Not a tree.**
3. $G_1$ and $G_2$ are connected, have no simple circuit, and have $5=6-1$ edges. **Trees.**

**Therefore** $G_1$ and $G_2$ are trees, $G_3$ and $G_4$ are not. (Edge count check: $G_3$ has 6 edges, one too many; $G_4$ has 4, too few.)
:::
::: q $C_6$ is bipartite and $C_3$ is not {Lecture 4, slide 26}
---
1. (a) $C_6$ has edges $v_1v_2, v_2v_3, v_3v_4, v_4v_5, v_5v_6, v_6v_1$. Take $V_1=\{v_1,v_3,v_5\}$, $V_2=\{v_2,v_4,v_6\}$.
2. Every edge joins an odd-numbered and an even-numbered vertex, so it goes from $V_1$ to $V_2$. $C_6$ is bipartite.
3. (b) Suppose $C_3$ splits into $V_1$ and $V_2$. Three vertices in two sets: one set holds two vertices.
4. In $C_3$ every two vertices are joined, so those two are joined by an edge inside one set. That is not allowed.

**Therefore** $C_6$ is bipartite and $C_3$ is not. ∎
:::
::: q Is $G$ bipartite? Is $H$? {Lecture 4, slide 25}
$G$: edges $ag, af, ae, ac, bf, be, bc, dg, df, de, dc$. $H$: edges $ab, af, ae, bf, be, bc, bd, fc, fe, fd, cd, ed$.
---
1. $G$: let $V_1=\{a,b,d\}$, $V_2=\{c,e,f,g\}$. Each of the 11 edges has one end in $\{a,b,d\}$ and the other in $\{c,e,f,g\}$. So $G$ **is bipartite**.
2. $H$: colour $a$ red. Its neighbours $b$ and $f$ must be blue. But $bf$ is an edge with both ends blue.
3. $a,b,f$ is a triangle (odd cycle), which cannot be coloured with two colours.

**Therefore** $G$ is bipartite and $H$ is not. ∎
:::
::: q Bipartite or not (show how) {Sheet 4, Q5}
(a) star with centre $e$ and leaves $a,b,c,d$ (b) edges $ab, bc, cd, da, ae, ec$ (c) edges $ab, bc, ad, ae, bf, cf, cd, ce$ (d) $f$ and $c$ each joined to $a,b,d,e$ (e) edges $ab, af, fe, eb, ed, bd, dc, cf$
---
1. (a) $V_1=\{e\}$, $V_2=\{a,b,c,d\}$: every edge joins $e$ to a leaf. **Bipartite.**
2. (b) $a$ red; $b,d,e$ blue; $c$ red. Edges $ab, bc, cd, da, ae, ec$ all join red and blue. **Bipartite**, $V_1=\{a,c\}$, $V_2=\{b,d,e\}$.
3. (c) $a$ red; $b,d,e$ blue; neighbours of $b$: $c,f$ red. But $cf$ is an edge with both ends red: triangle $b,c,f$. **Not bipartite.**
4. (d) $V_1=\{c,f\}$, $V_2=\{a,b,d,e\}$: all 8 edges go across. **Bipartite** ($K_{2,4}$).
5. (e) $a$ red; $b,f$ blue; neighbours of $b$: $e,d$ red. But $ed$ is an edge with both ends red: triangle $b,d,e$. **Not bipartite.**

**Therefore** (a), (b), (d) are bipartite; (c) and (e) are not. ∎
:::
::: q Build the mapping {Lecture 4, slide 39}
$G$: edges $u_1u_2, u_1u_3, u_2u_4, u_3u_4$. $H$: edges $v_1v_3, v_2v_4, v_1v_4, v_2v_3$. Show they are isomorphic.
---
1. Both have 4 vertices, 4 edges, all degrees 2.
2. $f(u_1)=v_1,\ f(u_2)=v_4,\ f(u_3)=v_3,\ f(u_4)=v_2$: one-to-one and onto.
3. $u_1u_2\to v_1v_4$ ✓, $u_1u_3\to v_1v_3$ ✓, $u_2u_4\to v_4v_2$ ✓, $u_3u_4\to v_3v_2$ ✓.
4. Every edge of $G$ goes to an edge of $H$, and both have 4 edges, so non-edges go to non-edges too.

**Therefore** $f$ is an isomorphism and $G\cong H$. ∎
:::
::: q Isomorphic? Bipartite? {Lecture 4, slide 42}
Figure 1: edges $ZY, ZX, YW, YU, XW, XU$. Figure 2: edges $DA, DB, AE, AC, EB, BC$.
---
1. Both have 5 vertices and 6 edges. Degrees: Figure 1 $Y=X=3$, $Z=W=U=2$. Figure 2 $A=B=3$, $D=E=C=2$. Same list 3, 3, 2, 2, 2.
2. $f(Y)=A,\ f(X)=B,\ f(Z)=D,\ f(W)=E,\ f(U)=C$.
3. $ZY\to DA$ ✓, $ZX\to DB$ ✓, $YW\to AE$ ✓, $YU\to AC$ ✓, $XW\to EB$ ✓, $XU\to CB$ ✓. All 6 edges map to edges.
4. Bipartite: Figure 1 with $V_1=\{Y,X\}$, $V_2=\{Z,W,U\}$, Figure 2 with $V_1=\{A,B\}$, $V_2=\{D,E,C\}$: every edge goes across. Both are $K_{2,3}$.

**Therefore** they are isomorphic, and both are bipartite. ∎
:::
::: q Pentagon and star, heptagon and star {Sheet 4, Q10}
(a) pentagon $u_1\dots u_5$ and five-pointed star $v_1\dots v_5$ (b) heptagon and seven-pointed star.
---
1. (a) Both: 5 vertices, 5 edges, all degrees 2. Star edges: $v_1v_3, v_3v_5, v_5v_2, v_2v_4, v_4v_1$, one 5-cycle $v_1,v_3,v_5,v_2,v_4$.
2. $f(u_1)=v_1,\ f(u_2)=v_3,\ f(u_3)=v_5,\ f(u_4)=v_2,\ f(u_5)=v_4$.
3. $u_1u_2\to v_1v_3$ ✓, $u_2u_3\to v_3v_5$ ✓, $u_3u_4\to v_5v_2$ ✓, $u_4u_5\to v_2v_4$ ✓, $u_5u_1\to v_4v_1$ ✓. **Isomorphic.**
4. (b) Both: 7 vertices, 7 edges, all degrees 2. The star walk $v_1,v_3,v_5,v_7,v_2,v_4,v_6,v_1$ is one 7-cycle.
5. $u_1\to v_1,\ u_2\to v_3,\ u_3\to v_5,\ u_4\to v_7,\ u_5\to v_2,\ u_6\to v_4,\ u_7\to v_6$. Each heptagon edge $u_iu_{i+1}$ (and $u_7u_1$) goes to two consecutive vertices of the star walk, which is a star edge ✓. **Isomorphic.**

**Therefore** both pairs are isomorphic. ∎
:::
::: q Two triangles joined by three edges {Spring 2026 Quiz 1, (II)}
Figure 2: $u_1u_6, u_1u_2, u_6u_2, u_5u_4, u_4u_3, u_5u_3, u_1u_4, u_6u_5, u_2u_3$. Figure 3: $v_1v_2, v_1v_5, v_2v_5, v_5v_6, v_4v_6, v_3v_6, v_4v_3, v_1v_4, v_2v_3$. Isomorphic? Bipartite?
---
1. Both: 6 vertices, 9 edges, every degree 3.
2. Figure 2: triangles $u_1u_6u_2$ and $u_5u_4u_3$, joined by $u_1u_4, u_6u_5, u_2u_3$. Figure 3: triangles $v_1v_2v_5$ and $v_4v_6v_3$, joined by $v_5v_6, v_1v_4, v_2v_3$.
3. $f(u_1)=v_5,\ f(u_6)=v_1,\ f(u_2)=v_2,\ f(u_4)=v_6,\ f(u_5)=v_4,\ f(u_3)=v_3$.
4. $u_1u_6\to v_5v_1$ ✓, $u_1u_2\to v_5v_2$ ✓, $u_6u_2\to v_1v_2$ ✓, $u_5u_4\to v_4v_6$ ✓, $u_4u_3\to v_6v_3$ ✓, $u_5u_3\to v_4v_3$ ✓, $u_1u_4\to v_5v_6$ ✓, $u_6u_5\to v_1v_4$ ✓, $u_2u_3\to v_2v_3$ ✓. All 9 edges map to edges.
5. Bipartite: Figure 2 has the triangle $u_1u_6u_2$ and Figure 3 the triangle $v_1v_2v_5$. A triangle needs three colours.

**Therefore** the graphs are isomorphic, and neither is bipartite. ∎
:::
::: q Two pairs of graphs (5 marks) {Fall 2026 midterm, Q2 (I)}
2(a): $u_1u_2, u_2u_3, u_3u_4, u_3u_5, u_5u_6, u_6u_7, u_6u_8$. 2(b): $v_1v_2, v_2v_3, v_3v_4, v_3v_5, v_3v_6, v_6v_7, v_7v_8$. 3(c): $v_1v_2, v_1v_3, v_1v_5, v_2v_3, v_2v_4, v_3v_4, v_4v_5$. 3(d): $u_3u_4, u_4u_2, u_2u_1, u_1u_3, u_3u_5, u_5u_1, u_5u_2$. Isomorphic? Bipartite?
---
1. 2(a), 2(b): both have 8 vertices and 7 edges and are connected, so both are trees.
2. Degrees 2(a): $u_3=u_6=3$, $u_2=u_5=2$, the other four 1. Degrees 2(b): $v_3=4$, $v_2=v_6=v_7=2$, the other four 1.
3. 2(b) has a vertex of degree 4 and 2(a) has none. **Not isomorphic.**
4. Both are trees, so both are **bipartite**: 2(a) $\{u_1,u_3,u_6\}$ and $\{u_2,u_4,u_5,u_7,u_8\}$; 2(b) $\{v_1,v_3,v_7\}$ and $\{v_2,v_4,v_5,v_6,v_8\}$.
5. 3(c), 3(d): both have 5 vertices and 7 edges. Degrees: 3(c) $v_1=v_2=v_3=v_4=3$, $v_5=2$; 3(d) $u_1=u_2=u_3=u_5=3$, $u_4=2$.
6. $f$: $v_1\to u_3,\ v_2\to u_1,\ v_3\to u_5,\ v_4\to u_2,\ v_5\to u_4$ (degree-2 vertex to degree-2 vertex).
7. $v_1v_2\to u_3u_1$ ✓, $v_1v_3\to u_3u_5$ ✓, $v_1v_5\to u_3u_4$ ✓, $v_2v_3\to u_1u_5$ ✓, $v_2v_4\to u_1u_2$ ✓, $v_3v_4\to u_5u_2$ ✓, $v_4v_5\to u_2u_4$ ✓. **Isomorphic.**
8. 3(c) has the triangle $v_1v_2v_3$ and 3(d) the triangle $u_1u_3u_5$: **not bipartite.**

**Therefore** 2(a), 2(b) are not isomorphic and both bipartite; 3(c), 3(d) are isomorphic and neither is bipartite. ∎
:::
::: q Isomorphic? Bipartite? (4 marks) {Spring 2026 midterm}
Figure 2: $u_1u_2, u_1u_6, u_1u_5, u_2u_6, u_2u_3, u_3u_4, u_4u_5, u_5u_6$. Figure 3: $v_1v_2, v_1v_6, v_2v_6, v_2v_3, v_6v_3, v_3v_4, v_6v_5, v_5v_4$.
---
1. Both have 6 vertices and 8 edges.
2. Figure 2 degrees: $u_1=u_2=u_5=u_6=3$, $u_3=u_4=2$. Sorted 3, 3, 3, 3, 2, 2.
3. Figure 3 degrees: $v_6=4$, $v_2=v_3=3$, $v_1=v_4=v_5=2$. Sorted 4, 3, 3, 2, 2, 2.
4. The degree lists differ. **Not isomorphic.**
5. Figure 2 has the triangle $u_1u_2u_6$, Figure 3 the triangle $v_1v_2v_6$. **Neither is bipartite.**

**Therefore** not isomorphic, and neither is bipartite. ∎
:::
::: q Are these trees isomorphic? (6 marks) {Fall 2025 midterm (CSE)}
Figure 2: $u_1u_2, u_2u_3, u_3u_4, u_4u_5, u_2u_6, u_2u_8, u_3u_7, u_3u_9, u_4u_{10}$. Figure 3: $v_1v_2, v_2v_3, v_3v_4, v_4v_5, v_2v_6, v_2v_8, v_4v_7, v_4v_{10}, v_3v_9$.
---
1. Both: 10 vertices, 9 edges, connected: both are trees.
2. Figure 2: $\deg u_2=4$, $\deg u_3=4$, $\deg u_4=3$, the other 7 have degree 1. Figure 3: $\deg v_2=4$, $\deg v_4=4$, $\deg v_3=3$, the other 7 have degree 1. Same list 4, 4, 3, 1, ..., 1.
3. An isomorphism keeps degrees, so it sends $\{u_2,u_3\}$ onto $\{v_2,v_4\}$.
4. $u_2u_3$ is an edge, so $f(u_2)f(u_3)=v_2v_4$ (in some order) would have to be an edge. But $v_2$ and $v_4$ are not adjacent ($v_3$ is between them).
5. So no mapping keeps every edge. **Not isomorphic.**
6. Both are trees, so both are **bipartite**: $\{u_1,u_3,u_5,u_6,u_8,u_{10}\}$ and $\{u_2,u_4,u_7,u_9\}$; $\{v_1,v_3,v_5,v_6,v_7,v_8,v_{10}\}$ and $\{v_2,v_4,v_9\}$.

**Therefore** the trees are not isomorphic, and both are bipartite. ∎
:::
::: watch The model answer says "isomorphic"
It stops after the degree lists match. Its mapping sends $u_2,u_3$ to $v_2,v_4$, but $u_2u_3$ is an edge and $v_2v_4$ is not. Equal degree lists never prove isomorphism: always check the edges.
:::

## 15. Machines
::: rule How to spot it and what to write
**Spot it:** "can a finite-state machine (automaton) ...?", "why do we need a Turing machine", "explain".

**Write these lines:** the answer (yes or no), then the two properties of the machine that decide it: **memory** (an FSM has only its current state, finitely many) and **read or write** (an FSM only reads its input once, left to right; a Turing machine reads and writes a tape and moves both ways).
:::
::: q Can a finite-state automaton add two numbers? {Lecture 7, slides 38 and 39}
Explain why an FSA cannot add, while a Turing machine can.
---
1. **No.** Reason 1, limited memory: an FSM remembers nothing except its current state, and it has finitely many states. It cannot store numbers of any length or keep a running count, so it cannot remember the first number to combine it with the second. It can only accept or reject a string, not turn "11+1" into "111".
2. Reason 2, read only: an FSA reads its input once from left to right and cannot change it. Adding in unary needs the machine to **write** (replace the separator 0 by 1, then erase one 1).
3. A Turing machine has an unlimited tape that it can read **and write**, moving left or right, so it can do this. In binary addition the carry is kept in its states.

**Therefore** an FSA cannot add two numbers of any length, but a Turing machine can. ∎
:::

## Extra practice proofs (not from the course material)
::: watch These are practice questions
The proofs below were written for practice. They are **not** taken from Moodle, the sheets, the quizzes or the past exams. They copy the style and level of the past final and midterms, so you can train on fresh questions. Each proof was checked: the algebra was expanded by a computer, each claim was tested for many values, and each logic or set identity was checked with a full truth table or membership table.
:::

## Practice: induction for sums
::: q S1. $1+5+9+\dots+(4n-3)=n(2n-1)$ {Practice}
Prove by mathematical induction that $1+5+9+\dots+(4n-3)=n(2n-1)$ for every positive integer $n$.
---
**Method:** induction from $n=1$ (Lecture 2, slide 32 template). Let $P(n)$: $1+5+\dots+(4n-3)=n(2n-1)$.

1. **Basis step** ($n=1$): left side $=4(1)-3=1$. Right side $=1(2-1)=1$. Equal, so $P(1)$ is true.
2. **Inductive hypothesis**: assume $P(k)$ is true for an arbitrary integer $k\ge1$: $1+5+\dots+(4k-3)=k(2k-1)$.
3. **Show $P(k+1)$**: the next term is $4(k+1)-3=4k+1$. We must show $1+5+\dots+(4k-3)+(4k+1)=(k+1)(2k+1)$.
4. **Inductive step**: $1+5+\dots+(4k-3)+(4k+1)=k(2k-1)+(4k+1)$ (by the hypothesis)
5. $=2k^2-k+4k+1=2k^2+3k+1$ (expand)
6. $=(k+1)(2k+1)$ (factor, since $(k+1)(2k+1)=2k^2+3k+1$). This is $P(k+1)$. This completes the inductive step.
7. **Conclusion**: by mathematical induction, $P(n)$ is true for every positive integer $n$.

**Therefore $1+5+9+\dots+(4n-3)=n(2n-1)$ for all $n\ge1$.** ∎
:::
::: q S2. Geometric sum $\sum_{i=0}^n3^i=\frac{3^{n+1}-1}2$ {Practice}
Prove that $1+3+3^2+\dots+3^n=\dfrac{3^{n+1}-1}2$ for every nonnegative integer $n$.
---
**Method:** induction from $n=0$, because $n$ is nonnegative. Let $P(n)$: $\sum_{i=0}^n3^i=\frac{3^{n+1}-1}2$.

1. **Basis step** ($n=0$): left side $=3^0=1$. Right side $=\frac{3^1-1}2=\frac22=1$. Equal, so $P(0)$ is true.
2. **Inductive hypothesis**: assume $P(k)$ for an arbitrary integer $k\ge0$: $\sum_{i=0}^k3^i=\frac{3^{k+1}-1}2$.
3. **Show $P(k+1)$**: $\sum_{i=0}^{k+1}3^i=\frac{3^{k+2}-1}2$.
4. **Inductive step**: $\sum_{i=0}^{k+1}3^i=\sum_{i=0}^{k}3^i+3^{k+1}=\frac{3^{k+1}-1}2+3^{k+1}$ (take out the last term, then use the hypothesis)
5. $=\frac{3^{k+1}-1+2\cdot3^{k+1}}2$ (common denominator 2)
6. $=\frac{3\cdot3^{k+1}-1}2=\frac{3^{k+2}-1}2$ (since $3^{k+1}+2\cdot3^{k+1}=3\cdot3^{k+1}$). This is $P(k+1)$. This completes the inductive step.
7. **Conclusion**: by mathematical induction, $P(n)$ is true for every integer $n\ge0$.

**Therefore $1+3+\dots+3^n=\frac{3^{n+1}-1}2$ for all $n\ge0$.** ∎
:::
::: q S3. $\sum_{i=1}^ni(i+1)=\frac{n(n+1)(n+2)}3$ {Practice}
Prove that $1\cdot2+2\cdot3+\dots+n(n+1)=\dfrac{n(n+1)(n+2)}3$ for every positive integer $n$.
---
**Method:** induction from $n=1$. Let $P(n)$: $\sum_{i=1}^ni(i+1)=\frac{n(n+1)(n+2)}3$.

1. **Basis step** ($n=1$): left side $=1\cdot2=2$. Right side $=\frac{1\cdot2\cdot3}3=2$. Equal, so $P(1)$ is true.
2. **Inductive hypothesis**: assume $P(k)$ for an arbitrary integer $k\ge1$: $\sum_{i=1}^ki(i+1)=\frac{k(k+1)(k+2)}3$.
3. **Show $P(k+1)$**: $\sum_{i=1}^{k+1}i(i+1)=\frac{(k+1)(k+2)(k+3)}3$.
4. **Inductive step**: the term for $i=k+1$ is $(k+1)(k+2)$. So $\sum_{i=1}^{k+1}i(i+1)=\frac{k(k+1)(k+2)}3+(k+1)(k+2)$ (by the hypothesis)
5. $=\frac{k(k+1)(k+2)+3(k+1)(k+2)}3$ (common denominator 3)
6. $=\frac{(k+1)(k+2)(k+3)}3$ (take out the common factor $(k+1)(k+2)$). This is $P(k+1)$. This completes the inductive step.
7. **Conclusion**: by mathematical induction, $P(n)$ is true for every positive integer $n$.

**Therefore $\sum_{i=1}^ni(i+1)=\frac{n(n+1)(n+2)}3$ for all $n\ge1$.** ∎
:::
::: q S4. $\sum_{i=1}^n\frac1{i(i+1)}=\frac n{n+1}$ {Practice}
Prove that $\dfrac1{1\cdot2}+\dfrac1{2\cdot3}+\dots+\dfrac1{n(n+1)}=\dfrac n{n+1}$ for every positive integer $n$.
---
**Method:** induction from $n=1$. Let $P(n)$: $\sum_{i=1}^n\frac1{i(i+1)}=\frac n{n+1}$.

1. **Basis step** ($n=1$): left side $=\frac1{1\cdot2}=\frac12$. Right side $=\frac1{1+1}=\frac12$. Equal, so $P(1)$ is true.
2. **Inductive hypothesis**: assume $P(k)$ for an arbitrary integer $k\ge1$: $\sum_{i=1}^k\frac1{i(i+1)}=\frac k{k+1}$.
3. **Show $P(k+1)$**: $\sum_{i=1}^{k+1}\frac1{i(i+1)}=\frac{k+1}{k+2}$.
4. **Inductive step**: $\sum_{i=1}^{k+1}\frac1{i(i+1)}=\frac k{k+1}+\frac1{(k+1)(k+2)}$ (by the hypothesis, plus the term for $i=k+1$)
5. $=\frac{k(k+2)+1}{(k+1)(k+2)}$ (common denominator $(k+1)(k+2)$)
6. $=\frac{k^2+2k+1}{(k+1)(k+2)}=\frac{(k+1)^2}{(k+1)(k+2)}$ (expand, then $k^2+2k+1=(k+1)^2$)
7. $=\frac{k+1}{k+2}$ (cancel $k+1$, which is not zero). This is $P(k+1)$. This completes the inductive step.
8. **Conclusion**: by mathematical induction, $P(n)$ is true for every positive integer $n$.

**Therefore $\sum_{i=1}^n\frac1{i(i+1)}=\frac n{n+1}$ for all $n\ge1$.** ∎
:::

## Practice: induction for inequalities
::: q I1. $2^n>n^2$ for $n\ge5$ {Practice}
Prove that $2^n>n^2$ for every integer $n\ge5$.
---
**Method:** induction from $n=5$. First check the start: $n=4$ gives $16>16$, which is false, so the base must be 5. Let $P(n)$: $2^n>n^2$.

1. **Basis step** ($n=5$): $2^5=32$ and $5^2=25$. $32>25$, so $P(5)$ is true.
2. **Inductive hypothesis**: assume $P(k)$ for an arbitrary integer $k\ge5$: $2^k>k^2$.
3. **Show $P(k+1)$**: $2^{k+1}>(k+1)^2=k^2+2k+1$.
4. **Inductive step**: $2^{k+1}=2\cdot2^k>2k^2$ (by the hypothesis, multiplied by 2)
5. $2k^2=k^2+k\cdot k\ge k^2+5k$ (because $k\ge5$)
6. $k^2+5k=k^2+2k+3k>k^2+2k+1$ (because $3k\ge15>1$)
7. $k^2+2k+1=(k+1)^2$. Joining steps 4 to 7: $2^{k+1}>(k+1)^2$. This is $P(k+1)$. This completes the inductive step.
8. **Conclusion**: by mathematical induction, $P(n)$ is true for every integer $n\ge5$.

**Therefore $2^n>n^2$ for all $n\ge5$.** ∎
:::
::: q I2. $n!>3^n$ for $n\ge7$ {Practice}
Find the smallest $n$ where $n!>3^n$ starts to hold, and prove it holds from there on.
---
**Method:** test small values to find the base, then induction.

Test: $6!=720$ and $3^6=729$, so $720>729$ is false. $7!=5040$ and $3^7=2187$, so it holds. The base is $n=7$. Let $P(n)$: $n!>3^n$.

1. **Basis step** ($n=7$): $7!=5040>2187=3^7$. So $P(7)$ is true.
2. **Inductive hypothesis**: assume $P(k)$ for an arbitrary integer $k\ge7$: $k!>3^k$.
3. **Show $P(k+1)$**: $(k+1)!>3^{k+1}$.
4. **Inductive step**: $(k+1)!=(k+1)\cdot k!$ (definition of factorial)
5. $(k+1)\cdot k!>(k+1)\cdot3^k$ (by the hypothesis, multiplied by the positive number $k+1$)
6. $(k+1)\cdot3^k>3\cdot3^k$ (because $k+1\ge8>3$)
7. $3\cdot3^k=3^{k+1}$. So $(k+1)!>3^{k+1}$. This is $P(k+1)$. This completes the inductive step.
8. **Conclusion**: by mathematical induction, $P(n)$ is true for every integer $n\ge7$.

**Therefore $n!>3^n$ for all $n\ge7$, and 7 is the smallest such $n$** (it fails for $n=1,\dots,6$). ∎
:::
::: q I3. $n^2>2n+1$ for $n\ge3$ {Practice}
Prove that $n^2>2n+1$ for every integer $n\ge3$.
---
**Method:** induction from $n=3$. Check: $n=2$ gives $4>5$, false, so the base is 3. Let $P(n)$: $n^2>2n+1$.

1. **Basis step** ($n=3$): $3^2=9$ and $2(3)+1=7$. $9>7$, so $P(3)$ is true.
2. **Inductive hypothesis**: assume $P(k)$ for an arbitrary integer $k\ge3$: $k^2>2k+1$.
3. **Show $P(k+1)$**: $(k+1)^2>2(k+1)+1=2k+3$.
4. **Inductive step**: $(k+1)^2=k^2+2k+1$ (expand)
5. $k^2+2k+1>(2k+1)+2k+1=4k+2$ (by the hypothesis, replace $k^2$ by the smaller $2k+1$)
6. $4k+2\ge2k+3$ (because $2k\ge1$, true for $k\ge3$)
7. So $(k+1)^2>2k+3$. This is $P(k+1)$. This completes the inductive step.
8. **Conclusion**: by mathematical induction, $P(n)$ is true for every integer $n\ge3$.

**Therefore $n^2>2n+1$ for all $n\ge3$.** ∎
:::

## Practice: induction for divisibility
::: q D1. 3 divides $n^3+2n$ {Practice}
Prove that $3\mid n^3+2n$ for every positive integer $n$.
---
**Method:** induction from $n=1$. Write $(k+1)^3+2(k+1)$ as (old expression) + 3(integer). Let $P(n)$: $3\mid n^3+2n$.

1. **Basis step** ($n=1$): $1^3+2(1)=3=3\cdot1$. So $P(1)$ is true.
2. **Inductive hypothesis**: assume $P(k)$ for an arbitrary integer $k\ge1$: $k^3+2k=3m$ for some integer $m$.
3. **Show $P(k+1)$**: $3\mid(k+1)^3+2(k+1)$.
4. **Inductive step**: $(k+1)^3+2(k+1)=k^3+3k^2+3k+1+2k+2$ (expand)
5. $=(k^3+2k)+(3k^2+3k+3)$ (regroup to show the old expression)
6. $=3m+3(k^2+k+1)$ (by the hypothesis, and take out 3)
7. $=3(m+k^2+k+1)$. The bracket is an integer, so $3\mid(k+1)^3+2(k+1)$. This is $P(k+1)$. This completes the inductive step.
8. **Conclusion**: by mathematical induction, $P(n)$ is true for every positive integer $n$.

**Therefore 3 divides $n^3+2n$ for all $n\ge1$.** ∎
:::
::: q D2. 6 divides $n^3-n$ {Practice}
Prove that $6\mid n^3-n$ for every positive integer $n$. (The lecture proves 3 divides it. This asks for 6.)
---
**Method:** induction from $n=1$. The extra term is $3k(k+1)$, and $k(k+1)$ is always even. Let $P(n)$: $6\mid n^3-n$.

1. **Basis step** ($n=1$): $1^3-1=0=6\cdot0$. So $P(1)$ is true.
2. **Inductive hypothesis**: assume $P(k)$ for an arbitrary integer $k\ge1$: $k^3-k=6m$ for some integer $m$.
3. **Show $P(k+1)$**: $6\mid(k+1)^3-(k+1)$.
4. **Inductive step**: $(k+1)^3-(k+1)=k^3+3k^2+3k+1-k-1$ (expand)
5. $=(k^3-k)+3k^2+3k=(k^3-k)+3k(k+1)$ (regroup and factor)
6. $k(k+1)$ is a product of two consecutive integers, so one of them is even, and $k(k+1)=2t$ for some integer $t$. So $3k(k+1)=6t$.
7. $(k+1)^3-(k+1)=6m+6t=6(m+t)$ (by the hypothesis and step 6). So $6\mid(k+1)^3-(k+1)$. This is $P(k+1)$. This completes the inductive step.
8. **Conclusion**: by mathematical induction, $P(n)$ is true for every positive integer $n$.

**Therefore 6 divides $n^3-n$ for all $n\ge1$.** ∎
:::
::: q D3. 5 divides $6^n-1$ {Practice}
Prove that $5\mid6^n-1$ for every positive integer $n$.
---
**Method:** induction from $n=1$. For a power, write $6^{k+1}=6\cdot6^k$ and make $6^k-1$ appear. Let $P(n)$: $5\mid6^n-1$.

1. **Basis step** ($n=1$): $6^1-1=5=5\cdot1$. So $P(1)$ is true.
2. **Inductive hypothesis**: assume $P(k)$ for an arbitrary integer $k\ge1$: $6^k-1=5m$ for some integer $m$.
3. **Show $P(k+1)$**: $5\mid6^{k+1}-1$.
4. **Inductive step**: $6^{k+1}-1=6\cdot6^k-1$ (laws of exponents)
5. $=6\cdot6^k-6+5=6(6^k-1)+5$ (subtract and add 6)
6. $=6\cdot5m+5=5(6m+1)$ (by the hypothesis)
7. $6m+1$ is an integer, so $5\mid6^{k+1}-1$. This is $P(k+1)$. This completes the inductive step.
8. **Conclusion**: by mathematical induction, $P(n)$ is true for every positive integer $n$.

**Therefore 5 divides $6^n-1$ for all $n\ge1$.** ∎
:::
::: q D4. 9 divides $4^n+6n-1$ {Practice}
Prove that $9\mid4^n+6n-1$ for every positive integer $n$.
---
**Method:** induction from $n=1$. From the hypothesis write $4^k$ in terms of $m$ and $k$, then put it into the $k+1$ expression. Let $P(n)$: $9\mid4^n+6n-1$.

1. **Basis step** ($n=1$): $4^1+6(1)-1=9=9\cdot1$. So $P(1)$ is true.
2. **Inductive hypothesis**: assume $P(k)$ for an arbitrary integer $k\ge1$: $4^k+6k-1=9m$ for some integer $m$. So $4^k=9m-6k+1$.
3. **Show $P(k+1)$**: $9\mid4^{k+1}+6(k+1)-1$.
4. **Inductive step**: $4^{k+1}+6(k+1)-1=4\cdot4^k+6k+5$ (laws of exponents, expand)
5. $=4(9m-6k+1)+6k+5$ (by the hypothesis)
6. $=36m-24k+4+6k+5=36m-18k+9$ (expand and collect)
7. $=9(4m-2k+1)$. The bracket is an integer, so $9\mid4^{k+1}+6(k+1)-1$. This is $P(k+1)$. This completes the inductive step.
8. **Conclusion**: by mathematical induction, $P(n)$ is true for every positive integer $n$.

**Therefore 9 divides $4^n+6n-1$ for all $n\ge1$.** ∎
:::

## Practice: direct proofs
::: q P1. Odd plus odd is even {Practice}
Prove directly: if $m$ and $n$ are odd integers, then $m+n$ is even.
---
**Method:** direct proof. Assume the "if" part, use the definitions, reach the "then" part.

1. Assume $m$ and $n$ are odd. (the hypothesis)
2. $m=2a+1$ and $n=2b+1$ for some integers $a,b$. (definition of odd)
3. $m+n=2a+1+2b+1=2a+2b+2$ (add)
4. $=2(a+b+1)$ (take out 2)
5. $a+b+1$ is an integer, so $m+n$ has the form $2t$. (definition of even)

**Therefore the sum of two odd integers is even.** ∎
:::
::: q P2. Divisibility is transitive {Practice}
Let $a,b,c$ be integers with $a\ne0$ and $b\ne0$. Prove directly: if $a\mid b$ and $b\mid c$, then $a\mid c$.
---
**Method:** direct proof with the definition $a\mid b$ means $b=ak$ for some integer $k$.

1. Assume $a\mid b$ and $b\mid c$. (the hypothesis)
2. $b=ak$ for some integer $k$. (definition of $a\mid b$)
3. $c=bl$ for some integer $l$. (definition of $b\mid c$)
4. $c=(ak)l=a(kl)$ (put step 2 into step 3, associative law of multiplication)
5. $kl$ is an integer, so $a\mid c$. (definition of divides)

**Therefore if $a\mid b$ and $b\mid c$, then $a\mid c$.** ∎
:::
::: q P3. If $n$ is odd, then 8 divides $n^2-1$ {Practice}
Prove directly: if $n$ is an odd integer, then $8\mid n^2-1$.
---
**Method:** direct proof, then two cases to show $k(k+1)$ is even.

1. Assume $n$ is odd, so $n=2k+1$ for some integer $k$. (definition of odd)
2. $n^2-1=(2k+1)^2-1=4k^2+4k+1-1=4k^2+4k$ (expand)
3. $=4k(k+1)$ (take out $4k$)
4. Case $k$ even: $k=2t$, so $k(k+1)=2t(k+1)$, which is even.
5. Case $k$ odd: $k+1=2t$ for some integer $t$, so $k(k+1)=2kt$, which is even.
6. In both cases $k(k+1)=2s$ for some integer $s$. (the two cases cover every integer $k$)
7. $n^2-1=4\cdot2s=8s$ (put step 6 into step 3)

**Therefore $n^2-1$ is divisible by 8 for every odd integer $n$.** ∎ (Check: $3^2-1=8$, $5^2-1=24$, $7^2-1=48$.)
:::

## Practice: proof by contraposition
::: q C1. If $n^2$ is odd, then $n$ is odd {Practice}
Prove by contraposition: for an integer $n$, if $n^2$ is odd, then $n$ is odd.
---
**Method:** $p$: "$n^2$ is odd", $q$: "$n$ is odd". Prove $\neg q\to\neg p$: "if $n$ is even, then $n^2$ is even".

1. Assume $\neg q$: $n$ is even, so $n=2k$ for some integer $k$. (definition of even)
2. $n^2=(2k)^2=4k^2$ (square)
3. $=2(2k^2)$ (take out 2)
4. $2k^2$ is an integer, so $n^2$ is even. This is $\neg p$.
5. So $\neg q\to\neg p$ is true. A conditional is equivalent to its contrapositive (Table 7: $p\to q\equiv\neg q\to\neg p$), so $p\to q$ is true.

**Therefore if $n^2$ is odd, then $n$ is odd.** ∎
:::
::: q C2. If $7n+9$ is even, then $n$ is odd {Practice}
Prove by contraposition: for an integer $n$, if $7n+9$ is even, then $n$ is odd.
---
**Method:** $p$: "$7n+9$ is even", $q$: "$n$ is odd". Contrapositive $\neg q\to\neg p$: "if $n$ is even, then $7n+9$ is odd".

1. Assume $\neg q$: $n$ is even, so $n=2k$ for some integer $k$. (definition of even)
2. $7n+9=14k+9$ (substitute)
3. $=14k+8+1=2(7k+4)+1$ (write it as $2(\dots)+1$)
4. $7k+4$ is an integer, so $7n+9$ is odd. This is $\neg p$.
5. $\neg q\to\neg p$ is true, so $p\to q$ is true. (a conditional is equivalent to its contrapositive)

**Therefore if $7n+9$ is even, then $n$ is odd.** ∎
:::
::: q C3. If $xy$ is even, then $x$ or $y$ is even {Practice}
Prove by contraposition: for integers $x$ and $y$, if $xy$ is even, then $x$ is even or $y$ is even.
---
**Method:** $p$: "$xy$ is even", $q$: "$x$ is even or $y$ is even". By De Morgan, $\neg q$ is "$x$ is odd **and** $y$ is odd". Contrapositive: "if $x$ and $y$ are both odd, then $xy$ is odd".

1. Assume $\neg q$: $x$ is odd and $y$ is odd. (De Morgan: $\neg(a\lor b)\equiv\neg a\land\neg b$)
2. $x=2a+1$ and $y=2b+1$ for some integers $a,b$. (definition of odd)
3. $xy=(2a+1)(2b+1)=4ab+2a+2b+1$ (expand)
4. $=2(2ab+a+b)+1$ (take out 2 from the first three terms)
5. $2ab+a+b$ is an integer, so $xy$ is odd. This is $\neg p$.
6. $\neg q\to\neg p$ is true, so $p\to q$ is true.

**Therefore if $xy$ is even, then $x$ is even or $y$ is even.** ∎
:::

## Practice: proof by contradiction
::: q K1. $\sqrt2$ is irrational {Practice}
Prove by contradiction that $\sqrt2$ is irrational.
---
**Method:** assume the opposite ($\sqrt2$ is rational), write it as a fraction in lowest terms, and reach a contradiction. We use the fact "if $a^2$ is even then $a$ is even" (the contrapositive of "if $a$ is odd then $a^2$ is odd", Lecture 2, slide 21).

1. Suppose, for contradiction, that $\sqrt2$ is rational.
2. Then $\sqrt2=\frac ab$ for integers $a,b$ with $b\ne0$, and we can take the fraction in **lowest terms**: $a$ and $b$ have no common factor greater than 1. (definition of rational, then cancel common factors)
3. $2=\frac{a^2}{b^2}$, so $a^2=2b^2$. (square both sides, multiply by $b^2$)
4. So $a^2$ is even, and therefore $a$ is even: $a=2c$ for some integer $c$. (the fact above)
5. $(2c)^2=2b^2$, so $4c^2=2b^2$ and $b^2=2c^2$. (put $a=2c$ into step 3, divide by 2)
6. So $b^2$ is even, and therefore $b$ is even. (the same fact)
7. Now $a$ and $b$ are both even, so 2 is a common factor. This contradicts step 2 (lowest terms).

**Therefore the assumption is false, and $\sqrt2$ is irrational.** ∎
:::
::: q K2. There is no largest integer {Practice}
Prove by contradiction that there is no largest integer.
---
**Method:** assume a largest integer exists and build a bigger one.

1. Suppose, for contradiction, that there is a largest integer $N$. So $n\le N$ for every integer $n$. (the assumption)
2. Let $M=N+1$. $M$ is an integer, because the sum of two integers is an integer.
3. $M=N+1>N$ (because $1>0$)
4. So $M$ is an integer greater than $N$. This contradicts step 1, which says no integer is greater than $N$.

**Therefore the assumption is false, and there is no largest integer.** ∎
:::
::: q K3. Rational plus irrational is irrational {Practice}
Prove by contradiction: if $r$ is rational and $x$ is irrational, then $r+x$ is irrational.
---
**Method:** $p$: "$r$ is rational and $x$ is irrational", $q$: "$r+x$ is irrational". Assume $p$ and $\neg q$ (Lecture 2, slide 18).

1. Suppose, for contradiction, that $r$ is rational, $x$ is irrational, **and** $r+x$ is rational.
2. $r=\frac ab$ and $r+x=\frac cd$ for integers $a,b,c,d$ with $b\ne0$ and $d\ne0$. (definition of rational)
3. $x=(r+x)-r=\frac cd-\frac ab$ (subtract $r$)
4. $=\frac{bc-ad}{bd}$ (common denominator)
5. $bc-ad$ and $bd$ are integers, and $bd\ne0$ because $b\ne0$ and $d\ne0$. So $x$ is rational. (definition of rational)
6. This contradicts "$x$ is irrational" in step 1.

**Therefore the assumption is false, and $r+x$ is irrational.** ∎
:::

## Practice: equivalent statements (if and only if)
::: q E1. $n$ is even if and only if $7n+4$ is even {Practice}
Prove that for every integer $n$: $n$ is even if and only if $7n+4$ is even.
---
**Method:** an "iff" is two conditionals: $p\to q$ and $q\to p$ (Table 8: $p\leftrightarrow q\equiv(p\to q)\land(q\to p)$). Prove each one.

**Part 1 ($\to$, direct).** If $n$ is even, then $7n+4$ is even.

1. Assume $n$ is even: $n=2k$ for some integer $k$. (definition of even)
2. $7n+4=14k+4=2(7k+2)$ (substitute, take out 2)
3. $7k+2$ is an integer, so $7n+4$ is even.

**Part 2 ($\leftarrow$, contraposition).** If $7n+4$ is even, then $n$ is even. Contrapositive: if $n$ is odd, then $7n+4$ is odd.

4. Assume $n$ is odd: $n=2k+1$ for some integer $k$. (definition of odd)
5. $7n+4=14k+7+4=14k+11=2(7k+5)+1$ (substitute, write as $2(\dots)+1$)
6. $7k+5$ is an integer, so $7n+4$ is odd. The contrapositive is true, so Part 2 is true.

**Therefore both directions hold, and $n$ is even if and only if $7n+4$ is even.** ∎
:::
::: q E2. Three equivalent statements {Practice}
Show that these are equivalent for an integer $n$: $p_1$: $n$ is odd. $p_2$: $n+5$ is even. $p_3$: $n^2$ is odd.
---
**Method:** prove the circle $p_1\to p_2$, $p_2\to p_3$, $p_3\to p_1$ (Lecture 2, slides 20 and 21). Then each statement implies every other one.

1. **$p_1\to p_2$ (direct).** Assume $n$ is odd: $n=2k+1$. Then $n+5=2k+6=2(k+3)$, which is even.
2. **$p_2\to p_3$ (direct).** Assume $n+5$ is even: $n+5=2k$. Then $n=2k-5=2(k-3)+1$. Let $m=k-3$, so $n=2m+1$.
3. $n^2=(2m+1)^2=4m^2+4m+1=2(2m^2+2m)+1$, which is odd.
4. **$p_3\to p_1$ (contraposition).** Prove "if $n$ is not odd, then $n^2$ is not odd", that is "if $n$ is even, then $n^2$ is even".
5. Assume $n=2k$. Then $n^2=4k^2=2(2k^2)$, which is even. So the contrapositive holds, and $p_3\to p_1$ is true.

**Therefore $p_1\to p_2\to p_3\to p_1$, so $p_1$, $p_2$ and $p_3$ are equivalent.** ∎
:::

## Practice: counterexample, true or false with a reason
::: q T1. Is $n^2+n+41$ always prime? {Practice}
True or false, with a reason: for every positive integer $n$, $n^2+n+41$ is prime.
---
**Method:** a "for every" claim needs only one counterexample to be false (Lecture 2, slide 22). Small values all give primes ($n=1$ gives 43, $n=2$ gives 47, $n=3$ gives 53, and so on up to $n=39$), so you must look further. Try a value that makes every term share a factor.

1. Take $n=40$.
2. $n^2+n+41=1600+40+41=1681$ (compute)
3. $1681=41\cdot41=41^2$ (factor), so 1681 is not prime.

**Therefore the statement is false, and $n=40$ is a counterexample.** (Also $n=41$: $41^2+41+41=41\cdot43$.)
:::
::: q T2. Is the sum of two irrational numbers irrational? {Practice}
True or false, with a reason: the sum of two irrational numbers is always irrational.
---
**Method:** look for two irrational numbers whose irrational parts cancel.

1. Take $x=\sqrt2$, which is irrational (proof K1 above).
2. Take $y=-\sqrt2$. It is irrational: if $-\sqrt2=\frac ab$, then $\sqrt2=\frac{-a}b$ would be rational, which is false.
3. $x+y=\sqrt2+(-\sqrt2)=0=\frac01$, which is rational.

**Therefore the statement is false, with the counterexample $\sqrt2$ and $-\sqrt2$.**
:::
::: q T3. Is $x^2\ge x$ for every real $x$? {Practice}
True or false, with a reason: for every real number $x$, $x^2\ge x$.
---
**Method:** integers all work, so try a number between 0 and 1.

1. Take $x=\frac12$.
2. $x^2=\frac14$ (compute)
3. $\frac14\ge\frac12$ is false.

**Therefore the statement is false, and $x=\frac12$ is a counterexample.** (It is true for every integer, which is why the trap works. Read the domain: "real number".)
:::
::: q T4. Is $n^2+n$ always even? {Practice}
True or false, with a reason: for every integer $n$, $n^2+n$ is even.
---
**Method:** the claim is **true**, so a proof for all $n$ is needed, not examples. Use two cases.

1. $n^2+n=n(n+1)$ (take out $n$)
2. Case $n$ even: $n=2k$, so $n(n+1)=2k(n+1)=2\cdot[k(n+1)]$, which is even.
3. Case $n$ odd: $n=2k+1$, so $n+1=2k+2=2(k+1)$ and $n(n+1)=2\cdot[n(k+1)]$, which is even.
4. Every integer is even or odd, so the two cases cover all $n$.

**Therefore the statement is true: $n^2+n$ is even for every integer $n$.** ∎
:::

## Practice: equivalences and tautologies by the laws of logic
::: tip How these are written
Each line uses **one** law from the tables of Lecture 2 (slides 6 to 8) and names it on the right, like slides 9 and 10. A law may be used from right to left.
:::
::: q L1. $(p\land q)\to p$ is a tautology {Practice}
Show that $(p\land q)\to p$ is a tautology using the laws of logic, not a truth table.
---
1. $(p\land q)\to p\equiv\neg(p\land q)\lor p$ (Table 7: $p\to q\equiv\neg p\lor q$)
2. $\equiv(\neg p\lor\neg q)\lor p$ (De Morgan: $\neg(p\land q)\equiv\neg p\lor\neg q$)
3. $\equiv(\neg q\lor\neg p)\lor p$ (commutative law for $\lor$)
4. $\equiv\neg q\lor(\neg p\lor p)$ (associative law for $\lor$)
5. $\equiv\neg q\lor(p\lor\neg p)$ (commutative law for $\lor$)
6. $\equiv\neg q\lor T$ (negation law: $p\lor\neg p\equiv T$)
7. $\equiv T$ (domination law: $p\lor T\equiv T$)

**Therefore $(p\land q)\to p$ is a tautology.** ∎
:::
::: q L2. $\neg(p\lor\neg q)\lor(\neg p\land\neg q)\equiv\neg p$ {Practice}
Show the equivalence with the laws of logic.
---
1. $\neg(p\lor\neg q)\lor(\neg p\land\neg q)\equiv(\neg p\land\neg(\neg q))\lor(\neg p\land\neg q)$ (De Morgan: $\neg(p\lor q)\equiv\neg p\land\neg q$)
2. $\equiv(\neg p\land q)\lor(\neg p\land\neg q)$ (double negation law)
3. $\equiv\neg p\land(q\lor\neg q)$ (distributive law $p\land(q\lor r)\equiv(p\land q)\lor(p\land r)$, used from right to left)
4. $\equiv\neg p\land T$ (negation law: $q\lor\neg q\equiv T$)
5. $\equiv\neg p$ (identity law: $p\land T\equiv p$)

**Therefore $\neg(p\lor\neg q)\lor(\neg p\land\neg q)\equiv\neg p$.** ∎
:::
::: q L3. $(p\to q)\land(p\to\neg q)\equiv\neg p$ {Practice}
Show the equivalence with the laws of logic.
---
1. $(p\to q)\land(p\to\neg q)\equiv p\to(q\land\neg q)$ (Table 7: $(p\to q)\land(p\to r)\equiv p\to(q\land r)$, with $r=\neg q$)
2. $\equiv p\to F$ (negation law: $q\land\neg q\equiv F$)
3. $\equiv\neg p\lor F$ (Table 7: $p\to q\equiv\neg p\lor q$)
4. $\equiv\neg p$ (identity law: $p\lor F\equiv p$)

**Therefore $(p\to q)\land(p\to\neg q)\equiv\neg p$.** ∎ (In words: if $p$ gave both $q$ and not $q$, then $p$ must be false.)
:::
::: q L4. $p\to(q\to r)\equiv(p\land q)\to r$ {Practice}
Show the equivalence with the laws of logic.
---
1. $p\to(q\to r)\equiv\neg p\lor(q\to r)$ (Table 7: $p\to q\equiv\neg p\lor q$)
2. $\equiv\neg p\lor(\neg q\lor r)$ (Table 7 again, on $q\to r$)
3. $\equiv(\neg p\lor\neg q)\lor r$ (associative law for $\lor$)
4. $\equiv\neg(p\land q)\lor r$ (De Morgan: $\neg(p\land q)\equiv\neg p\lor\neg q$, from right to left)
5. $\equiv(p\land q)\to r$ (Table 7: $p\to q\equiv\neg p\lor q$, from right to left)

**Therefore $p\to(q\to r)\equiv(p\land q)\to r$.** ∎
:::
::: q L5. $[p\land(p\to q)]\to q$ is a tautology {Practice}
Show that $[p\land(p\to q)]\to q$ is a tautology using the laws of logic.
---
1. $[p\land(p\to q)]\to q\equiv[p\land(\neg p\lor q)]\to q$ (Table 7: $p\to q\equiv\neg p\lor q$)
2. $\equiv[(p\land\neg p)\lor(p\land q)]\to q$ (distributive law: $p\land(q\lor r)\equiv(p\land q)\lor(p\land r)$)
3. $\equiv[F\lor(p\land q)]\to q$ (negation law: $p\land\neg p\equiv F$)
4. $\equiv[(p\land q)\lor F]\to q$ (commutative law for $\lor$)
5. $\equiv(p\land q)\to q$ (identity law: $p\lor F\equiv p$)
6. $\equiv\neg(p\land q)\lor q$ (Table 7: $p\to q\equiv\neg p\lor q$)
7. $\equiv(\neg p\lor\neg q)\lor q$ (De Morgan: $\neg(p\land q)\equiv\neg p\lor\neg q$)
8. $\equiv\neg p\lor(\neg q\lor q)$ (associative law for $\lor$)
9. $\equiv\neg p\lor(q\lor\neg q)$ (commutative law for $\lor$)
10. $\equiv\neg p\lor T$ (negation law: $q\lor\neg q\equiv T$)
11. $\equiv T$ (domination law: $p\lor T\equiv T$)

**Therefore $[p\land(p\to q)]\to q$ is a tautology.** ∎
:::

## Practice: set identities
::: q SI1. $A-(A-B)=A\cap B$ {Practice}
Prove the identity (a) with the set identities and (b) with a membership table.
---
**(a) By the laws.** Use the definition $X-Y=X\cap\overline Y$.

1. $A-(A-B)=A\cap\overline{(A\cap\overline B)}$ (definition of difference, used twice)
2. $=A\cap(\overline A\cup\overline{\overline B})$ (De Morgan: $\overline{X\cap Y}=\overline X\cup\overline Y$)
3. $=A\cap(\overline A\cup B)$ (complementation law: $\overline{\overline B}=B$)
4. $=(A\cap\overline A)\cup(A\cap B)$ (distributive law)
5. $=\varnothing\cup(A\cap B)$ (complement law: $A\cap\overline A=\varnothing$)
6. $=(A\cap B)\cup\varnothing$ (commutative law)
7. $=A\cap B$ (identity law: $X\cup\varnothing=X$)

**(b) By a membership table.** Two sets give $2^2=4$ rows. 1 means the element is in the set.

| $A$ | $B$ | $A-B$ | $A-(A-B)$ | $A\cap B$ |
|---|---|---|---|---|
| 1 | 1 | 0 | **1** | **1** |
| 1 | 0 | 1 | **0** | **0** |
| 0 | 1 | 0 | **0** | **0** |
| 0 | 0 | 0 | **0** | **0** |

The two bold columns agree in every row.

**Therefore $A-(A-B)=A\cap B$.** ∎
:::
::: q SI2. $(A\cup B)\cap\overline A=B-A$ {Practice}
Prove the identity (a) with the set identities and (b) with a membership table.
---
**(a) By the laws.**

1. $(A\cup B)\cap\overline A=\overline A\cap(A\cup B)$ (commutative law)
2. $=(\overline A\cap A)\cup(\overline A\cap B)$ (distributive law)
3. $=(A\cap\overline A)\cup(\overline A\cap B)$ (commutative law)
4. $=\varnothing\cup(\overline A\cap B)$ (complement law: $A\cap\overline A=\varnothing$)
5. $=(\overline A\cap B)\cup\varnothing=\overline A\cap B$ (commutative law, then identity law)
6. $=B\cap\overline A$ (commutative law)
7. $=B-A$ (definition of difference)

**(b) By a membership table.**

| $A$ | $B$ | $A\cup B$ | $\overline A$ | $(A\cup B)\cap\overline A$ | $B-A$ |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 0 | **0** | **0** |
| 1 | 0 | 1 | 0 | **0** | **0** |
| 0 | 1 | 1 | 1 | **1** | **1** |
| 0 | 0 | 0 | 1 | **0** | **0** |

The two bold columns agree in every row.

**Therefore $(A\cup B)\cap\overline A=B-A$.** ∎
:::
::: q SI3. $\overline{A\cup(B\cap C)}=(\overline C\cup\overline B)\cap\overline A$ {Practice}
Prove the identity (a) with the set identities and (b) with a membership table.
---
**(a) By the laws.**

1. $\overline{A\cup(B\cap C)}=\overline A\cap\overline{(B\cap C)}$ (De Morgan: $\overline{X\cup Y}=\overline X\cap\overline Y$)
2. $=\overline A\cap(\overline B\cup\overline C)$ (De Morgan: $\overline{X\cap Y}=\overline X\cup\overline Y$)
3. $=(\overline B\cup\overline C)\cap\overline A$ (commutative law for $\cap$)
4. $=(\overline C\cup\overline B)\cap\overline A$ (commutative law for $\cup$)

**(b) By a membership table.** Three sets give $2^3=8$ rows.

| $A$ | $B$ | $C$ | $B\cap C$ | $A\cup(B\cap C)$ | $\overline{A\cup(B\cap C)}$ | $\overline A$ | $\overline B$ | $\overline C$ | $\overline C\cup\overline B$ | $(\overline C\cup\overline B)\cap\overline A$ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | **0** | 0 | 0 | 0 | 0 | **0** |
| 1 | 1 | 0 | 0 | 1 | **0** | 0 | 0 | 1 | 1 | **0** |
| 1 | 0 | 1 | 0 | 1 | **0** | 0 | 1 | 0 | 1 | **0** |
| 1 | 0 | 0 | 0 | 1 | **0** | 0 | 1 | 1 | 1 | **0** |
| 0 | 1 | 1 | 1 | 1 | **0** | 1 | 0 | 0 | 0 | **0** |
| 0 | 1 | 0 | 0 | 0 | **1** | 1 | 0 | 1 | 1 | **1** |
| 0 | 0 | 1 | 0 | 0 | **1** | 1 | 1 | 0 | 1 | **1** |
| 0 | 0 | 0 | 0 | 0 | **1** | 1 | 1 | 1 | 1 | **1** |

The two bold columns agree in every row.

**Therefore $\overline{A\cup(B\cap C)}=(\overline C\cup\overline B)\cap\overline A$.** ∎
:::

## Practice: properties of relations
::: q R1. $a\,R\,b$ if $a-b$ is even {Practice}
On the integers, $R=\{(a,b)\mid a-b\text{ is even}\}$. Is $R$ reflexive? Symmetric? Transitive? Prove each answer.
---
**Method:** to say **yes**, argue for all integers. To say **no**, give one pair with numbers.

1. **Reflexive: yes.** For every integer $a$, $a-a=0=2\cdot0$, which is even. So $(a,a)\in R$.
2. **Symmetric: yes.** Assume $(a,b)\in R$: $a-b=2k$ for some integer $k$. Then $b-a=-2k=2(-k)$, which is even. So $(b,a)\in R$.
3. **Transitive: yes.** Assume $(a,b)\in R$ and $(b,c)\in R$: $a-b=2k$ and $b-c=2l$. Add them: $a-c=(a-b)+(b-c)=2(k+l)$, which is even. So $(a,c)\in R$.

**Therefore $R$ is reflexive, symmetric and transitive.** ∎
:::
::: q R2. $a\,R\,b$ if $a$ divides $b$ {Practice}
On the positive integers, $R=\{(a,b)\mid a\mid b\}$. Is $R$ reflexive? Symmetric? Transitive? Prove each answer.
---
1. **Reflexive: yes.** For every positive integer $a$, $a=a\cdot1$, so $a\mid a$ and $(a,a)\in R$.
2. **Symmetric: no.** Counterexample: $(1,2)\in R$ because $2=1\cdot2$. But $(2,1)\notin R$, because $1=2k$ has no integer solution.
3. **Transitive: yes.** Assume $a\mid b$ and $b\mid c$: $b=ak$ and $c=bl$ for integers $k,l$. Then $c=a(kl)$, so $a\mid c$ (practice proof P2).

**Therefore $R$ is reflexive and transitive, but not symmetric.** ∎
:::
::: q R3. $a\,R\,b$ if $ab\ge0$ {Practice}
On the integers, $R=\{(a,b)\mid ab\ge0\}$. Is $R$ reflexive? Symmetric? Transitive? Prove each answer.
---
1. **Reflexive: yes.** For every integer $a$, $a\cdot a=a^2\ge0$. So $(a,a)\in R$.
2. **Symmetric: yes.** If $ab\ge0$ then $ba=ab\ge0$ (multiplication is commutative). So $(b,a)\in R$.
3. **Transitive: no.** Counterexample with 0 in the middle: $(1,0)\in R$ because $1\cdot0=0\ge0$, and $(0,-1)\in R$ because $0\cdot(-1)=0\ge0$. But $(1,-1)\notin R$, because $1\cdot(-1)=-1<0$.

**Therefore $R$ is reflexive and symmetric, but not transitive.** ∎ (Without 0, on the nonzero integers, it would be transitive: $a,b,c$ would all have the same sign.)
:::

## Practice: graph and tree facts
::: q G1. The number of odd-degree vertices is even {Practice}
Prove that every undirected graph has an even number of vertices of odd degree.
---
**Method:** start from the handshaking theorem $\sum_v\deg(v)=2|E|$ (Lecture 4) and split the vertices into even and odd degree.

1. $\sum_{v\in V}\deg(v)=2|E|$, which is even. (handshaking theorem)
2. Let $V_1$ be the vertices of even degree and $V_2$ the vertices of odd degree. Then $2|E|=\sum_{v\in V_1}\deg(v)+\sum_{v\in V_2}\deg(v)$. (every vertex is in exactly one group)
3. $\sum_{v\in V_1}\deg(v)$ is even. (a sum of even numbers is even)
4. $\sum_{v\in V_2}\deg(v)=2|E|-\sum_{v\in V_1}\deg(v)$ is even. (even minus even is even)
5. Every term in $\sum_{v\in V_2}\deg(v)$ is odd. A sum of odd numbers is even only when the number of terms is even.
6. So $|V_2|$ is even.

**Therefore the number of odd-degree vertices is even.** ∎ (Use: no graph has degrees 3, 3, 3, 2, 2, because it would have three odd-degree vertices.)
:::
::: q G2. A tree with $n$ vertices has $n-1$ edges {Practice}
Prove by induction on $n$ that every tree with $n$ vertices has $n-1$ edges.
---
**Method:** induction on the number of vertices. To go from $k+1$ vertices down to $k$, remove a leaf.

**Fact used:** a tree with at least 2 vertices has a leaf (a vertex of degree 1). Reason: take a longest simple path $v_0,v_1,\dots,v_t$ in the tree ($t\ge1$ because the tree is connected and has 2 or more vertices). If $v_t$ had a neighbour other than $v_{t-1}$, either it is on the path, which makes a circuit, or it is not, which makes a longer path. Both are impossible, so $\deg(v_t)=1$.

Let $P(n)$: every tree with $n$ vertices has $n-1$ edges.

1. **Basis step** ($n=1$): a tree with 1 vertex has no edges (an edge would be a loop, which is a circuit). $0=1-1$, so $P(1)$ is true.
2. **Inductive hypothesis**: assume $P(k)$ for an arbitrary integer $k\ge1$: every tree with $k$ vertices has $k-1$ edges.
3. **Show $P(k+1)$**: every tree $T$ with $k+1$ vertices has $k$ edges.
4. **Inductive step**: $T$ has $k+1\ge2$ vertices, so it has a leaf $v$. (the fact above)
5. Remove $v$ and its one edge. Call the result $T'$. $T'$ has $k$ vertices.
6. $T'$ is still connected (no path between two other vertices passes through $v$, because $v$ has degree 1), and it has no circuits (removing an edge cannot make a circuit). So $T'$ is a tree. (definition of tree)
7. $T'$ has $k-1$ edges. (by the hypothesis)
8. $T$ has one more edge than $T'$: $(k-1)+1=k$ edges. This is $P(k+1)$. This completes the inductive step.
9. **Conclusion**: by mathematical induction, $P(n)$ is true for every positive integer $n$.

**Therefore every tree with $n$ vertices has $n-1$ edges.** ∎
:::
::: q G3. Using the full $m$-ary tree formulas {Practice}
(a) Prove that a full $m$-ary tree with $i$ internal vertices has $n=mi+1$ vertices and $l=(m-1)i+1$ leaves. (b) A full 3-ary tree has 13 leaves. How many internal vertices and vertices does it have? (c) Prove that no full binary tree has an even number of vertices.
---
**(a)**

1. Every vertex except the root is the child of exactly one internal vertex. (definition of rooted tree)
2. Each of the $i$ internal vertices has exactly $m$ children. (definition of full $m$-ary)
3. So there are $mi$ children, that is $mi$ non-root vertices. Add the root: $n=mi+1$.
4. Every vertex is internal or a leaf, so $n=i+l$. (definitions)
5. $l=n-i=mi+1-i=(m-1)i+1$ (put step 3 into step 4)

**(b)**

6. $l=(m-1)i+1$ with $m=3$, $l=13$: $13=2i+1$, so $i=6$. (formula from step 5)
7. $n=mi+1=3\cdot6+1=19$. Check: $n=i+l=6+13=19$ ✓

**(c)**

8. A full binary tree has $m=2$, so $n=2i+1$. (step 3)
9. $2i+1$ is odd for every integer $i$. (definition of odd)

**Therefore $n=mi+1$ and $l=(m-1)i+1$; the 3-ary tree in (b) has 6 internal vertices and 19 vertices; and every full binary tree has an odd number of vertices.** ∎
:::

## Practice: what to check before you hand in a proof
| Type | Count | First line to write |
|---|---|---|
| Induction for sums | 4 | Let $P(n)$ ... Basis step ($n=b$) |
| Induction for inequalities | 3 | test small $n$ to find the base |
| Induction for divisibility | 4 | hypothesis as "$=dm$ for an integer $m$" |
| Direct | 3 | "Assume $p$." |
| Contraposition | 3 | write $\neg q\to\neg p$ in words |
| Contradiction | 3 | "Suppose, for contradiction, ..." |
| If and only if | 2 | two directions, or a circle |
| Counterexample, true or false | 4 | one value for false, a proof for true |
| Laws of logic | 5 | one law per line, named |
| Set identities | 3 | laws, then a membership table |
| Relations | 3 | yes: for all; no: one pair |
| Graphs and trees | 3 | name the theorem you start from |

=== method | exam | How to solve any question | A step-by-step method for every question type | All lectures, sheets, quizzes, midterms and the Fall 2025 final
::: tip How to use this page
1. Read the whole question and underline its key words.

2. Find its type below. Each box starts with **Spot it**: the words or shape that tell you the type.

3. Write the **Steps** in your answer, in the same order and with the same table or layout.

4. Read the **Traps** before you move on. They are the places where marks are lost.

Every tiny example was worked out and checked by a short program.
:::

## Logic

::: rule Proposition or not
**Spot it:** "Which of these sentences are propositions? Give the truth value of those that are."

**Steps:**

1. Ask: is it a declarative sentence (a statement, not a question or a command)?
2. Ask: is it either true or false, with nothing unknown in it (no free $x$ or $y$)?
3. Both yes: write "proposition" and its truth value, **T** or **F**.
4. Otherwise write "not a proposition" and the reason: a command, a question, it has a variable, or it is a paradox.

**Tiny example:** (a) "7 is an even number." Proposition, **F**. (b) "Close the window." Not a proposition: a command. (c) "$x-3=5$." Not a proposition: the truth depends on $x$. (d) "How old are you?" Not a proposition: a question. (e) "This sentence is false." Not a proposition: a paradox, it has no fixed truth value.

**Traps:** A false sentence is still a proposition. Give the truth value when it is asked. Always write the reason for "not".

**بالعربي:** لو جملة خبرية ليها إجابة صح أو غلط بس، تبقى proposition واكتب T أو F. لو أمر أو سؤال أو فيها متغير زي $x$ أو paradox، يبقى مش proposition واكتب السبب.
:::

::: rule Negate a simple sentence
**Spot it:** "Find the negation of", "negate", "write $\neg p$ in English".

**Steps:**

1. Find the simple statement $p$.
2. Write $\neg p$: put "not" on the main verb, or start with "It is not the case that".
3. If the sentence has "and" or "or", use De Morgan (box in the next part).
4. If it is "if $p$ then $q$", the negation is "$p$ and not $q$".

**Tiny example:** "Omar is taller than Ali." Negation: "Omar is **not** taller than Ali."

**Traps:** "Omar is shorter than Ali" is wrong: they could be the same height. Never swap to the opposite word.

**بالعربي:** حط "not" على الفعل الأساسي بس. ماتقلبش للعكس، يعني "مش أطول" غير "أقصر".
:::

::: rule Truth value of a compound statement
**Spot it:** "True or false?" with facts or numbers joined by and, or, if, iff, either or. Sheet 1 questions 3, 7 and 8.

**Steps:**

1. Give each simple statement a letter and find its value: T or F.
2. Replace each statement by its value.
3. Work from the inside out with the tables: $\land$ needs both T. $\lor$ needs at least one T. $\oplus$ needs exactly one T. $p\to q$ is F only for T → F. $p\leftrightarrow q$ is T when both values are the same.
4. Write the final value.

**Tiny example:** $p$: "$3+4=7$" (T). $q$: "$5<2$" (F).

$p\to q$ is T → F = **F**. $q\to p$ is F → T = **T**. $p\leftrightarrow q$ = **F**. $p\oplus q$ = **T**. $\neg p\lor q$ is F ∨ F = **F**.

**Traps:** A false hypothesis makes the implication true (vacuous truth): "If monkeys fly, then $1+1=3$" is T. Precedence: $\neg$ first, then $\land$, $\lor$, $\to$, $\leftrightarrow$.

**بالعربي:** حدد قيمة كل جملة صغيرة الأول، وبعدين عوّض. الـ implication بتبقى F في حالة واحدة بس: T → F.
:::

::: rule Translate English to logic, and back
**Spot it:** "Translate into propositional logic", "express the specification", "write in English", "let $p$ be ...".

**Steps:**

1. Give each simple statement a letter. Write it in the positive form ($r$: it rains, not "it does not rain").
2. Mark the joining words: and, but (= and), or, not, if then, only if, unless, iff.
3. Arrows from the lecture table: "if $p$ then $q$", "$q$ if $p$", "$p$ only if $q$", "$q$ whenever $p$", "$p$ is sufficient for $q$", "$q$ is necessary for $p$", "$q$ unless $\neg p$". All of them are $p\to q$.
4. "Necessary and sufficient", "if and only if", "iff": $\leftrightarrow$.
5. Add brackets to group the parts, as in $a\to(c\lor\neg f)$.
6. Back to English: read each symbol with the sentences in place: "if ..., then ...", "and", "or", "not".

**Tiny example:** $w$: I wake up early. $g$: I go to the gym. $r$: it rains.

(a) I go to the gym only if I wake up early: $g\to w$. (b) Waking up early is sufficient for going to the gym: $w\to g$. (c) I go to the gym unless it rains: $\neg r\to g$. (d) I wake up early but it rains: $w\land r$. (e) I go to the gym if and only if it does not rain: $g\leftrightarrow\neg r$.

Back to English: $\neg g\land r$ is "I do not go to the gym and it rains."

**Traps:** "$p$ only if $q$" is $p\to q$, never $q\to p$. The necessary part goes on the right of the arrow. "But" is $\land$. In "$q$ if $p$" the hypothesis is the part after "if".

**بالعربي:** سمّي كل جملة بحرف وهي positive. "only if" السهم يطلع منها لقدام، و"necessary" تتحط على يمين السهم، و"but" معناها and.
:::

::: rule Converse, inverse and contrapositive
**Spot it:** "State the converse, contrapositive and inverse of ...". Sheet 1 question 9.

**Steps:**

1. Rewrite the sentence as $p\to q$. Name $p$ (hypothesis) and $q$ (conclusion).
2. Converse: $q\to p$. Inverse: $\neg p\to\neg q$. Contrapositive: $\neg q\to\neg p$.
3. Write each as a full sentence "If ..., then ...".
4. If asked which one is equivalent: only the contrapositive is equivalent to $p\to q$. The converse and the inverse are equivalent to each other.

**Tiny example:** "I wear a coat whenever it is cold." Here $p$: it is cold, $q$: I wear a coat.

Converse: If I wear a coat, then it is cold. Inverse: If it is not cold, then I do not wear a coat. Contrapositive: If I do not wear a coat, then it is not cold.

**Traps:** Rewrite "whenever" and "only if" first, or $p$ and $q$ end up swapped. The answers are "if, then" sentences, never "if and only if".

**بالعربي:** حوّل الجملة لـ $p\to q$ الأول. converse اقلب، inverse انفي، contrapositive اقلب وانفي، وهو الوحيد اللي يساوي الأصل.
:::

::: rule How many rows in a truth table
**Spot it:** "How many rows does the truth table of ... have?"

**Steps:**

1. Count the **different** letters $n$. A letter that appears twice counts once. $\neg p$ adds nothing new.
2. Rows $=2^n$.

**Tiny example:** $(p\land\neg q)\to(r\lor p\lor\neg s)$ has the letters $p,q,r,s$, so $2^4=16$ rows.

**Traps:** Do not count symbols or repeated letters.

**بالعربي:** عدّ الحروف المختلفة بس، والصفوف $2^n$.
:::

::: rule Build a truth table
**Spot it:** "Construct a truth table for ...".

**Steps:**

1. Count the letters: $2^n$ rows.
2. Fill the letter columns in the lecture order. The first column is half T then half F. Each next column changes twice as fast. The last letter goes T, F, T, F.
3. Add one column for each part, from the inside out, using precedence.
4. The last column is the answer.

**Tiny example:** $(p\oplus q)\to\neg r$

| $p$ | $q$ | $r$ | $p\oplus q$ | $\neg r$ | $(p\oplus q)\to\neg r$ |
|---|---|---|---|---|---|
| T | T | T | F | F | T |
| T | T | F | F | T | T |
| T | F | T | T | F | F |
| T | F | F | T | T | T |
| F | T | T | T | F | F |
| F | T | F | T | T | T |
| F | F | T | F | F | T |
| F | F | F | F | T | T |

**Traps:** A missing row or a wrong order of rows. $p\lor q\to\neg r$ means $(p\lor q)\to\neg r$.

**بالعربي:** $2^n$ صف، أول عمود نصه T ونصه F، وكل جزء ليه عمود من جوه لبره، والعمود الأخير هو الإجابة.
:::

::: rule Consistent specifications, or satisfiable formula
**Spot it:** "Are these system specifications consistent?" or a choice question "Which formula is not satisfiable?". Sheet 1.2 question 3, Fall 2025 final question 1.

**Steps:**

1. Give each simple statement a letter.
2. Translate every specification.
3. Start from the single facts (like $\neg p$ or $q$): they fix values at once.
4. Push those values through the arrows and the ors to force more values.
5. If one assignment makes every specification T: **consistent**. Write that assignment. If every try gives an F somewhere: **not consistent**.
6. With no single facts, make a truth table and look for a row where all are T.

**Tiny example:** "If the server is up, the site works." "The site does not work." "The server is up or the backup runs." "The backup does not run."

$s\to w,\ \neg w,\ s\lor b,\ \neg b$. From $\neg w$: $w=$ F. Then $s\to w$ forces $s=$ F. From $\neg b$: $b=$ F. Now $s\lor b$ is F ∨ F = F. **Not consistent.**

Satisfiable: $(p\lor q)\land\neg p\land\neg q$ needs $p=$ F and $q=$ F, and then $p\lor q$ is F. **Not satisfiable.**

**Traps:** "Consistent" needs only one good assignment, and you must show it. "Not consistent" needs a reason that covers every case.

**بالعربي:** ابدأ بالجمل اللي بتحدد قيمة على طول، وكمّل منها. لو لقيت تعويض واحد يخلي الكل T يبقى consistent، لو مفيش يبقى لأ.
:::

::: rule Logic circuits
**Spot it:** A drawing of inverters, AND and OR gates. "Find the output" or "Build a circuit for ...". Sheet 1.2 questions 4 and 5.

**Steps (find the output):**

1. Write the output of each gate as an expression, from the inputs forward.
2. The last gate gives the whole expression.
3. For values, put in the 0 and 1 inputs, or make a table.

**Steps (build a circuit):**

1. Split the expression at its main connective.
2. One gate per connective: inverter for $\neg$, AND gate for $\land$, OR gate for $\lor$.
3. Feed each gate the outputs of its parts. The last gate is the main connective.

**Tiny example:** Build $\neg p\lor(q\land r)$. An inverter on $p$ gives $\neg p$. An AND gate on $q$ and $r$ gives $q\land r$. One OR gate joins $\neg p$ and $q\land r$. With $p=1,q=0,r=1$: $\neg p=0$, $q\land r=0$, output $0$.

**Traps:** 1 means T and 0 means F. The order of the gates follows the brackets.

**بالعربي:** كل gate اكتب عند خرجها الـ expression بتاعها لحد آخر واحدة. وفي البناء، كل connective ليه gate، والـ main connective هي آخر gate.
:::

::: rule Fault diagnosis from a knowledge base
**Spot it:** A system of switches, wires, lights, sensors or valves, with rules and observations. "Represent in propositional logic", "find the faulty components", "minimal set of faults". Practice sheet 2, midterms.

**Steps (consistency-based diagnosis, Lecture 1):**

1. Name the variables: power, switch positions, live wires, and the "ok" atoms of each component (the assumables).
2. Write each rule of the knowledge base as an implication.
3. Write the observations as T or F.
4. Assume every component is ok. Fire the rules forward: a true left side forces a true right side.
5. Find a rule whose left side is true but whose right side is observed false. This is the contradiction.
6. Make an assumable false to remove each contradiction. A **diagnosis** is a minimal set of assumables that must be false.
7. List each possible diagnosis and say which component to check first.

**Tiny example:** Rules: $P\to S$ (power gives a live socket). $S\land W\land ok_W\land ok_L\to Lit$ (switch on, switch ok, lamp ok, so the lamp is lit). $S\land ok_F\to Run$ (the fan runs). Observed: $P$, $W$, $\neg Lit$, $Run$.

$P$ gives $S=$ T, and the fan running agrees. In rule 2, $S$ and $W$ are T but the lamp is dark, so $ok_W\land ok_L$ must be F. Minimal diagnoses: {switch not ok} or {lamp not ok}. Check the lamp and the switch. The power and the socket are fine.

**Traps:** Do not blame a part that a working output already proves (here the fan proves the power). Give the smallest set. Write the rules in symbols, not only in words.

**بالعربي:** حوّل كل rule لـ implication، وافترض كل حاجة ok، ولف على الـ rules. الـ rule اللي شمالها T ويمينها اتشاف F هي المكسورة، والـ diagnosis أصغر مجموعة components لازم تكون مش ok.
:::

## Equivalences and normal forms

::: rule Tautology, contradiction or contingency
**Spot it:** "Show that ... is a tautology", "Is it a tautology, a contradiction or a contingency?".

**Steps:**

1. Make the truth table, or simplify with laws.
2. Last column all T: **tautology**. All F: **contradiction**. Mixed: **contingency** (name one T row and one F row).
3. With laws: simplify until you reach T or F.

**Tiny example:** $(p\land q)\to p$ is all T: tautology. $(p\to q)\land(p\land\neg q)$ is all F: contradiction. $p\to(p\land q)$ is T at $p=$ T, $q=$ T and F at $p=$ T, $q=$ F: contingency.

By laws: $[p\land(p\to q)]\to q$

1. $\equiv\neg[p\land(\neg p\lor q)]\lor q$ (remove the arrows)
2. $\equiv\neg[(p\land\neg p)\lor(p\land q)]\lor q$ (distributive)
3. $\equiv\neg[F\lor(p\land q)]\lor q\equiv\neg(p\land q)\lor q$ (negation, identity)
4. $\equiv\neg p\lor\neg q\lor q$ (De Morgan)
5. $\equiv\neg p\lor T\equiv T$ (negation, domination). Tautology.

**Traps:** A contingency needs both kinds of rows. Do not call a formula a tautology from one row.

**بالعربي:** اعمل truth table: كله T يبقى tautology، كله F يبقى contradiction، مخلوط يبقى contingency.
:::

::: rule Equivalent or not, with a truth table
**Spot it:** "Show that ... and ... are logically equivalent" or "not equivalent", "use a truth table".

**Steps:**

1. One table with both formulas as columns.
2. Same value in every row: equivalent. Write "the columns are identical, so ... $\equiv$ ...".
3. Not equivalent: one row where they differ is enough. Write that row and both values.

**Tiny example:** $p\to(q\lor r)$ and $(p\land\neg q)\to r$

| $p$ | $q$ | $r$ | $q\lor r$ | $p\to(q\lor r)$ | $p\land\neg q$ | $(p\land\neg q)\to r$ |
|---|---|---|---|---|---|---|
| T | T | T | T | T | F | T |
| T | T | F | T | T | F | T |
| T | F | T | T | T | T | T |
| T | F | F | F | F | T | F |
| F | T | T | T | T | F | T |
| F | T | F | T | T | F | T |
| F | F | T | T | T | F | T |
| F | F | F | F | T | F | T |

Columns 5 and 7 are identical, so they are equivalent.

Not equivalent: $(p\land q)\to r$ and $(p\to r)\land(q\to r)$. Row $p=$ T, $q=$ F, $r=$ F: the first is F → F = T, the second is F ∧ T = F.

**Traps:** For "not equivalent" one row is enough, but write it out. For "equivalent" you need all rows.

**بالعربي:** الاتنين في نفس الجدول. لو العمودين زي بعض في كل الصفوف يبقوا equivalent، ولو صف واحد بس مختلف يبقوا لأ.
:::

::: rule Prove an equivalence with the laws
**Spot it:** "Using logical equivalences (laws), show that ...", "simplify".

**Steps:**

1. Start from the more complicated side.
2. Remove the arrows: $p\to q\equiv\neg p\lor q$, $p\leftrightarrow q\equiv(p\to q)\land(q\to p)$.
3. Move $\neg$ inside with De Morgan. Remove $\neg\neg$.
4. Distribute, then use negation ($p\land\neg p\equiv F$, $p\lor\neg p\equiv T$), identity, domination and absorption.
5. One law per line. Name the law on the right.
6. Stop when you reach the other side.

**Tiny example:** Show $\neg(p\to q)\lor(p\land q)\equiv p$.

1. $\equiv\neg(\neg p\lor q)\lor(p\land q)$ (conditional law)
2. $\equiv(p\land\neg q)\lor(p\land q)$ (De Morgan, double negation)
3. $\equiv p\land(\neg q\lor q)$ (distributive)
4. $\equiv p\land T$ (negation law)
5. $\equiv p$ (identity law)

**Traps:** No truth table when the question says "using laws". Name each law. Do not jump two laws in one line.

**بالعربي:** شيل الأسهم، دخّل الـ not بـ De Morgan، وزّع، وبعدين اختصر. كل سطر قانون واحد واكتب اسمه.
:::

::: rule Negate with De Morgan
**Spot it:** "Use De Morgan's laws to find the negation of ...". Sheet 2 question 1.

**Steps:**

1. Write the sentence in symbols.
2. $\neg(p\land q)\equiv\neg p\lor\neg q$ and $\neg(p\lor q)\equiv\neg p\land\neg q$: negate each part and swap "and" with "or".
3. For an arrow: $\neg(p\to q)\equiv p\land\neg q$.
4. Write the answer back in English.

**Tiny example:** "Sara is tired and hungry." Negation: "Sara is not tired **or** not hungry." "We will swim or run." Negation: "We will not swim **and** we will not run." "If it rains, the match is cancelled." Negation: "It rains **and** the match is not cancelled."

**Traps:** Keeping "and" after negating is the most common mistake. The negation of an "if" is not another "if".

**بالعربي:** انفي كل جزء واقلب and لـ or والعكس. ونفي الـ if بيبقى "$p$ and not $q$".
:::

::: rule Remove the arrows (only not, and, or)
**Spot it:** "Rewrite without $\to$", "express $p\to q$ using OR, using AND". Sheet 2 question 2, Lecture 1 activity.

**Steps:**

1. Replace each $p\to q$ by $\neg p\lor q$, starting from the inner arrows.
2. Replace $p\leftrightarrow q$ by $(p\to q)\land(q\to p)$ or by $(p\land q)\lor(\neg p\land\neg q)$.
3. Push $\neg$ inside with De Morgan.
4. With AND only: $p\to q\equiv\neg(p\land\neg q)$.

**Tiny example:** $(p\to q)\to\neg r\equiv\neg(\neg p\lor q)\lor\neg r\equiv(p\land\neg q)\lor\neg r$.

**Traps:** The whole left side gets the $\neg$, not only its first letter.

**بالعربي:** كل $p\to q$ تبقى $\neg p\lor q$، ابدأ من جوه، وبعدين De Morgan.
:::

::: rule Disjunctive normal form (DNF)
**Spot it:** "Find the DNF of ...". DNF is an OR of ANDs.

**Steps (laws):**

1. Remove the arrows.
2. Move $\neg$ inside (De Morgan, double negation).
3. Distribute $\land$ over $\lor$ until you have $(\dots\land\dots)\lor(\dots\land\dots)$.

**Steps (truth table):**

1. Make the truth table.
2. Each T row gives one AND term: the letter if it is T, the negated letter if it is F.
3. Join all these terms with $\lor$.

**Tiny example:** $(p\lor q)\land\neg r\equiv(p\land\neg r)\lor(q\land\neg r)$. Table route: $p\oplus q$ is T in rows TF and FT, so its DNF is $(p\land\neg q)\lor(\neg p\land q)$.

The lecture also reads it off in words: $(p\lor q)\to\neg r$ is true when $r$ is false or both $p,q$ are false: $(\neg p\land\neg q)\lor\neg r$.

**Traps:** A single letter like $\neg r$ counts as one AND term. Do not leave an arrow inside.

**بالعربي:** DNF يعني OR بين ANDs. يا تشيل الأسهم وتوزّع، يا تاخد كل صف T من الجدول وتعمله AND.
:::

::: rule Conjunctive normal form (CNF)
**Spot it:** "Put ... into CNF". CNF is an AND of ORs.

**Steps (Lecture 2):**

1. Eliminate the implication signs.
2. Move negation inwards and remove double negation.
3. Distribute $\lor$ over $\land$ (and use associative laws) to get $(\dots\lor\dots)\land(\dots\lor\dots)$.

**Tiny example:** $\neg(p\to q)\lor r$

1. $\neg(\neg p\lor q)\lor r$
2. $(p\land\neg q)\lor r$
3. $(p\lor r)\land(\neg q\lor r)$

**Traps:** CNF and DNF are easy to swap: CNF = AND of ORs (logical proofs), DNF = OR of ANDs (circuit design).

**بالعربي:** CNF يعني AND بين ORs: شيل الأسهم، دخّل الـ not، ووزّع الـ OR على الـ AND.
:::

## Proofs and induction

::: rule Direct proof
**Spot it:** "Give a direct proof that if ... then ...".

**Steps:**

1. Assume the hypothesis $p$.
2. Write it with a definition: even $n=2k$, odd $n=2k+1$, rational $\frac ab$ with $b\ne0$, "$d$ divides $n$" means $n=dk$.
3. Do the algebra on the expression in $q$.
4. Show it has the needed form: $2(\text{integer})$ for even, $2(\text{integer})+1$ for odd.
5. Conclude "so $q$ is true" and end with ∎.

**Tiny example:** If $n$ is even, then $n^2+3n$ is even. Let $n=2k$. Then $n^2+3n=4k^2+6k=2(2k^2+3k)$, twice an integer, so it is even. ∎

**Traps:** Say what $k$ is ("for some integer $k$"). Checking a few numbers is not a proof.

**بالعربي:** افترض الأول، اكتبه بالتعريف ($2k$ أو $2k+1$)، واعمل جبر لحد ما يطلع بالشكل المطلوب.
:::

::: rule Proof by contraposition
**Spot it:** "Prove by contraposition", "prove the contrapositive". Quizzes, midterms, final question 4.

**Steps:**

1. Write: "We prove the contrapositive: if $\neg q$ then $\neg p$."
2. Assume $\neg q$ and write it with a definition.
3. Do the algebra.
4. Reach $\neg p$.
5. Write: "Since the contrapositive is true, the original statement is true." ∎

**Tiny example:** If $7n+4$ is odd, then $n$ is odd. Contrapositive: if $n$ is even, then $7n+4$ is even. Let $n=2k$: $7n+4=14k+4=2(7k+2)$, even. So the statement is true. ∎

**Traps:** Negate correctly: not odd is even, and "$x\ge1$ or $y\ge1$" becomes "$x<1$ and $y<1$". Do not prove the converse by mistake.

**بالعربي:** اكتب الـ contrapositive الأول، افترض $\neg q$ ووصل لـ $\neg p$، وآخر سطر قول إن الأصل صح.
:::

::: rule Proof by contradiction
**Spot it:** "Prove by contradiction", often with "irrational" or "odd and even". Fall 2026 midterm, final question 4.

**Steps:**

1. Write: "Suppose, for contradiction, that $p$ is true and $q$ is false."
2. Write both facts with definitions (for rational: $\frac pq$, integers, $q\ne0$).
3. Do the algebra until two facts clash: a number is both even and odd, or both rational and irrational.
4. Write: "This is a contradiction, so $q$ is true." ∎

**Tiny example:** If $x$ is irrational, then $3x+1$ is irrational. Suppose $x$ is irrational and $3x+1$ is rational: $3x+1=\frac pq$ with integers $p,q$ and $q\ne0$. Then $x=\frac{p-q}{3q}$, a ratio of integers with $3q\ne0$, so $x$ is rational. This contradicts "$x$ is irrational". So $3x+1$ is irrational. ∎

**Traps:** You must assume both $p$ and $\neg q$. Write the word "suppose". Say exactly what is contradicted.

**بالعربي:** افترض إن الكلام غلط ($p$ صح و $q$ غلط)، كمّل جبر لحد ما توصل لحاجة مستحيلة، يبقى الكلام صح.
:::

::: rule Prove one statement both ways
**Spot it:** "Prove ... using (a) a proof by contraposition (b) a proof by contradiction." Sheet 2, Fall 2025 final question 4 (II).

**Steps:**

1. (a) Contraposition: assume $\neg q$, reach $\neg p$, as in the box above.
2. (b) Contradiction: assume $p$ and $\neg q$. Reuse the same algebra from (a) to get $\neg p$. Now $p$ and $\neg p$ clash.
3. End each part with its own conclusion line.

**Tiny example:** If $5n+3$ is even, then $n$ is odd.

(a) Assume $n$ is even, $n=2k$: $5n+3=10k+3=2(5k+1)+1$, odd. The contrapositive is true, so the statement is true. ∎

(b) Suppose $5n+3$ is even and $n$ is even. The same line shows $5n+3$ is odd. It cannot be both. Contradiction, so $n$ is odd. ∎

**Traps:** Two parts mean two separate proofs, each with its first sentence ("We prove the contrapositive" / "Suppose, for contradiction").

**بالعربي:** نفس الجبر في الاتنين. الفرق في أول سطر: في contraposition بتفترض $\neg q$ بس، وفي contradiction بتفترض $p$ و $\neg q$ مع بعض.
:::

::: rule Prove "if and only if", or a list of equivalent statements
**Spot it:** "Prove that $p$ if and only if $q$", "show these statements are equivalent". Sheet 2 question 4, Lecture 2 example 2.

**Steps:**

1. Prove $p\to q$.
2. Prove $q\to p$ (often by contraposition: $\neg p\to\neg q$).
3. For three statements $p_1,p_2,p_3$: prove $p_1\to p_2$, $p_2\to p_3$, $p_3\to p_1$.

**Tiny example:** $n$ is even if and only if $n+7$ is odd.

(→) $n=2k$: $n+7=2(k+3)+1$, odd. (←) by contraposition: if $n$ is odd, $n=2k+1$, then $n+7=2k+8=2(k+4)$, even. Both directions hold. ∎

**Traps:** Only one direction gets half the marks.

**بالعربي:** "iff" يعني اتجاهين، اثبت الاتنين، والتاني غالبًا بالـ contrapositive.
:::

::: rule Disprove with a counterexample
**Spot it:** "Show that the statement is false", "disprove", "every", "for all".

**Steps:**

1. The claim says "for all" or "every".
2. Try small values: 0, 1, 2, negatives, special cases.
3. Find one value where it fails.
4. Write the value and compute it, to show the failure.
5. Conclude: "so the statement is false".

**Tiny example:** "For every positive integer $n$, $n^2-n+11$ is prime." $n=1$ to $10$ give primes (11, 13, 17, ...). But $n=11$ gives $121-11+11=121=11\cdot11$, not prime. So the statement is false.

**Traps:** Examples that work prove nothing for "for all". One counterexample is enough. Write it with numbers, not only words.

**بالعربي:** "لكل" بتتكسر بمثال واحد. جرّب أرقام صغيرة واكتب الحساب كامل.
:::

::: rule True or false, with a reason
**Spot it:** "True or false? Justify." Final question 3 (II), midterm question 1 (IV), Practice sheet 1.

**Steps:**

1. Decide with a small example first.
2. If false: give a counterexample with actual numbers or sets.
3. If true: give the definition or rule that makes it true, in one line.

**Tiny example:** "If $A\cup B=A$, then $B\subseteq A$." **True**: every element of $B$ is in $A\cup B=A$. "If $a_n=2a_{n-1}$ and $a_0=1$, then $a_3=6$." **False**: $a_1=2$, $a_2=4$, $a_3=8$.

**Traps:** A bare T or F loses the reason marks.

**بالعربي:** لو غلط هات مثال بالأرقام، لو صح اكتب القاعدة في سطر.
:::

::: rule Find the mistake in a proof
**Spot it:** "What is wrong with this proof?", "Is this solution correct?". Lecture 2 ($1=2$), Sheet 2 1.4 question 5.

**Steps:**

1. Check each line against the line before it.
2. Look for: division by something that can be 0; squaring both sides (it adds false roots, so test the answers in the original equation); using the converse; assuming what you want to prove; proving "for all" with one example.
3. Name the bad line and give the reason.

**Tiny example:** "$x^2=4x$. Divide both sides by $x$: $x=4$. So the only solution is $4$." The mistake: dividing by $x$ is not allowed when $x=0$. Correctly, $x^2-4x=x(x-4)=0$, so $x=0$ or $x=4$.

**Traps:** In the $1=2$ proof the error is step 5: $a=b$ makes $a-b=0$.

**بالعربي:** دوّر على قسمة على صفر أو تربيع الطرفين. حدد السطر الغلط وقول ليه.
:::

::: rule Induction for a sum
**Spot it:** "Use mathematical induction to prove $1+\dots=\dots$ for all $n\ge\dots$". Final question 3 (6 marks), every midterm.

**Steps (the lecture template):**

1. Let $P(n)$ be the statement. Note the first value $b$.
2. **Basis step**: put $n=b$. Compute the left and the right side. They are equal.
3. **Inductive step**: "Assume $P(k)$ is true for an arbitrary integer $k\ge b$." Write $P(k)$ in full.
4. Write what $P(k+1)$ says: this is the goal.
5. Left side of $P(k+1)$ = (the sum up to $k$) + (the term number $k+1$). Replace the sum by the hypothesis.
6. Factor until you reach the right side of $P(k+1)$.
7. "By mathematical induction, $P(n)$ is true for all $n\ge b$."

**Tiny example:** $3+7+11+\dots+(4n-1)=n(2n+1)$ for $n\ge1$.

1. Basis: $n=1$: left $3$, right $1\cdot3=3$ ✓
2. Assume $3+7+\dots+(4k-1)=k(2k+1)$.
3. Goal: $3+\dots+(4k-1)+(4k+3)=(k+1)(2k+3)$. The next term is $4(k+1)-1=4k+3$.
4. $k(2k+1)+4k+3=2k^2+5k+3=(k+1)(2k+3)$ ✓
5. By mathematical induction, it is true for all $n\ge1$.

**Traps:** Find the next term by putting $k+1$ into the general term. A sum that starts at $i=0$ needs the basis $n=0$. The last sentence carries marks.

**بالعربي:** Basis، بعدين افترض $P(k)$، وزوّد الحد اللي عليه الدور، وعوّض بالفرض، وحلّل لحد ما يطلع شكل $P(k+1)$. وماتنساش جملة الختام.
:::

::: rule Induction for an inequality
**Spot it:** "Prove $2^n<n!$", "$3^n\ge2n+1$" and so on, for $n\ge\dots$. Lecture 2, Quiz 1.

**Steps:**

1. Choose the basis $b$: the first $n$ where it is true. Check it.
2. Assume $P(k)$ for $k\ge b$.
3. Start from the left side of $P(k+1)$ and split it so that $P(k)$ appears.
4. Use the hypothesis, then a simple fact that holds for $k\ge b$ (like $k+1>3$ or $1\le2^k$), to reach the right side.
5. Conclude by induction.

**Tiny example:** $n!>3^n$ for $n\ge7$.

1. Basis: $7!=5040>3^7=2187$ ✓. ($n=6$ fails: $720<729$. So the start is 7.)
2. Assume $k!>3^k$ for some $k\ge7$.
3. $(k+1)!=(k+1)\,k!>(k+1)\,3^k>3\cdot3^k=3^{k+1}$, because $k+1>3$ ✓
4. By induction, $n!>3^n$ for all $n\ge7$.

**Traps:** Give the reason for every $<$ or $>$. Mark where you use the hypothesis.

**بالعربي:** نفس الخطوات، بس في الـ step فكّ الطرف الشمال علشان يظهر $P(k)$، وبعدين استخدم حقيقة بسيطة زي $k+1>3$.
:::

::: rule Induction for divisibility
**Spot it:** "Prove that $d$ divides ... for every $n\ge\dots$". Lecture 2, Sheet 2.

**Steps:**

1. Basis: the value at $n=b$ is a multiple of $d$.
2. Assume $d$ divides $E(k)$.
3. Expand $E(k+1)$ and write it as $E(k)$ (or a multiple of it) plus $d\times(\text{integer})$.
4. Both parts are divisible by $d$, so $E(k+1)$ is. Conclude.

**Tiny example:** 4 divides $5^n-1$ for $n\ge0$.

1. Basis: $5^0-1=0=4\cdot0$ ✓
2. Assume 4 divides $5^k-1$.
3. $5^{k+1}-1=5\cdot5^k-1=5(5^k-1)+4$ ✓ Both parts are multiples of 4.
4. By induction, 4 divides $5^n-1$ for all $n\ge0$.

**Traps:** 0 is divisible by every $d$. Say clearly which part uses the hypothesis.

**بالعربي:** فكّ $E(k+1)$ لحد ما يبقى $E(k)$ زائد مضاعف لـ $d$.
:::

## Sets

::: rule List a set: roster, set-builder, intervals
**Spot it:** "List the members of $\{x\mid\dots\}$", "which intervals contain 0, 1, 2 ...". Sheet 3 questions 1 and 2.

**Steps:**

1. Read the kind of number: $\mathbb N=\{0,1,2,\dots\}$, $\mathbb Z$, $\mathbb Z^+$, $\mathbb R$.
2. Test the condition and list each element once, in braces.
3. No element: write $\emptyset$.
4. Intervals: a square bracket includes the end point, a round bracket excludes it.

**Tiny example:** $\{x\in\mathbb Z\mid x^2<10\}=\{-3,-2,-1,0,1,2,3\}$. $\{x\in\mathbb R\mid x^2=-1\}=\emptyset$. Is 3 in $(1,3]$? Yes. Is 3 in $[0,3)$? No.

**Traps:** Negative integers count in $\mathbb Z$. $\mathbb N$ starts at 0.

**بالعربي:** شوف نوع الأرقام، جرّب الشرط، واكتب كل عنصر مرة واحدة. القوس المربع بياخد الطرف والمدوّر لأ.
:::

::: rule Element or subset
**Spot it:** "True or false: $x\in A$, $S\subseteq A$, $\emptyset\in A$", "find $\lvert A\rvert$". Sheet 3 question 3, quizzes.

**Steps:**

1. List the elements of $A$ at the top level: split at the outer commas.
2. $x\in A$: is $x$ exactly one of those elements?
3. $S\subseteq A$: is every element of $S$ in that list?
4. $\emptyset\subseteq A$ for every set. $\emptyset\in A$ only if $\emptyset$ is listed.
5. $\lvert A\rvert$ is the number of top-level elements.

**Tiny example:** $A=\{1,\{2\},\{1,3\}\}$, so $\lvert A\rvert=3$. $2\in A$? No. $\{2\}\in A$? Yes. $\{2\}\subseteq A$? No, because $2\notin A$. $\{1\}\subseteq A$? Yes. $\{\{2\}\}\subseteq A$? Yes. $\emptyset\subseteq A$? Yes. $\emptyset\in A$? No.

**Traps:** $\in$ looks at one element, $\subseteq$ looks at every element. $\emptyset\ne\{\emptyset\}$, and $\lvert\{\emptyset\}\rvert=1$.

**بالعربي:** $\in$ يعني الحاجة دي موجودة زي ما هي جوه، و$\subseteq$ يعني كل عناصرها موجودة. عدّ العناصر عند الفواصل الخارجية بس.
:::

::: rule Power set and its size
**Spot it:** "Find $\mathcal P(A)$", "how many subsets". Sheet 3 question 4, quizzes.

**Steps:**

1. Count the top-level elements $n$.
2. List the subsets by size: $\emptyset$, the single ones, the pairs, ..., the whole set.
3. Check the count: $2^n$.

**Tiny example:** $A=\{x,\{y\}\}$ has $n=2$. $\mathcal P(A)=\{\emptyset,\{x\},\{\{y\}\},\{x,\{y\}\}\}$, which has $4=2^2$ elements.

**Traps:** $\emptyset$ and $A$ itself are always in $\mathcal P(A)$. Keep the inner braces: the subset holding $\{y\}$ is $\{\{y\}\}$.

**بالعربي:** رتّب الـ subsets حسب الحجم من $\emptyset$ لحد المجموعة كلها، والعدد لازم يطلع $2^n$.
:::

::: rule Cartesian product
**Spot it:** "Find $A\times B$", "$\lvert A\times B\rvert$", "$A\times B\times C$".

**Steps:**

1. Take each $a\in A$ in order. For each one, list $(a,b)$ for every $b\in B$.
2. Count: $\lvert A\times B\rvert=\lvert A\rvert\cdot\lvert B\rvert$. For three sets, ordered triples and $\lvert A\rvert\lvert B\rvert\lvert C\rvert$.
3. $B\times A$ is different unless the sets are equal or one is empty.

**Tiny example:** $A=\{1,2\}$, $B=\{x,y,z\}$: $A\times B=\{(1,x),(1,y),(1,z),(2,x),(2,y),(2,z)\}$, 6 pairs. $\lvert A\times B\times A\rvert=2\cdot3\cdot2=12$.

**Traps:** A pair is ordered: $(1,x)\ne(x,1)$. But $\lvert A\times B\rvert=\lvert B\times A\rvert$ always.

**بالعربي:** كل عنصر من الأولى مع كل عنصر من التانية، والترتيب مهم، والعدد حاصل الضرب.
:::

::: rule Set operations
**Spot it:** "Find $A\cup B$, $A\cap B$, $A-B$, $\overline A$, $A\oplus B$". Lecture 3 review, Sheet 3 question 5.

**Steps:**

1. $A\cup B$: in $A$ or in $B$. $A\cap B$: in both. $A-B$: in $A$, not in $B$.
2. $\overline A=U-A$: everything in $U$ that is not in $A$.
3. $A\oplus B=(A-B)\cup(B-A)$: in exactly one of them.
4. Write each answer in braces, in order.

**Tiny example:** $U=\{1,\dots,10\}$, $A=\{2,4,6,8\}$, $B=\{1,2,3,4\}$.

$A\cup B=\{1,2,3,4,6,8\}$, $A\cap B=\{2,4\}$, $A-B=\{6,8\}$, $B-A=\{1,3\}$, $\overline A=\{1,3,5,7,9,10\}$, $A\oplus B=\{1,3,6,8\}$.

**Traps:** The complement needs $U$. $A-B\ne B-A$.

**بالعربي:** union أي حاجة فيهم، intersection المشترك، difference اللي في الأولى بس، و$\oplus$ اللي في واحدة بس.
:::

::: rule Shade a Venn diagram
**Spot it:** "Draw a Venn diagram for ...", "shade the region".

**Steps:**

1. Each region is one row of a membership table: in $A$? in $B$? in $C$?
2. For each region decide if it belongs to the expression.
3. Shade those regions. Write the expression under the drawing.

**Tiny example:** $(A\cap B)\cup\overline C$ with three circles. Shade the centre ($A,B,C$ all), and every region outside $C$: $A$ only, $B$ only, $A\cap B$ outside $C$, and the outside of all three. Leave white: $C$ only, $A\cap C$ outside $B$, $B\cap C$ outside $A$.

**Traps:** Do not forget the region outside all circles when a complement is in the expression.

**بالعربي:** كل منطقة اسأل: جوه $A$؟ جوه $B$؟ جوه $C$؟ وحدد هي تبع الـ expression ولا لأ، وظلّل.
:::

::: rule Count with inclusion and exclusion
**Spot it:** "How many are in $A$ or $B$?", "how many in neither?".

**Steps:**

1. $\lvert A\cup B\rvert=\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert$.
2. Neither $=\lvert U\rvert-\lvert A\cup B\rvert$.

**Tiny example:** 40 students, 25 take math, 18 take CS, 9 take both. Math or CS: $25+18-9=34$. Neither: $40-34=6$.

**Traps:** Without the minus, the 9 are counted twice.

**بالعربي:** اجمع الاتنين واطرح المشترك علشان ماتعدّهوش مرتين.
:::

::: rule Prove or disprove a set identity
**Spot it:** "Prove or disprove: $A\cap(B-A)=A$", "show that ... $=$ ...". Lecture 3 practice, quizzes.

**Steps (prove with laws):**

1. Replace each difference: $A-B=A\cap\overline B$.
2. Use De Morgan, distributive, complement, identity and domination laws. One law per line, named.
3. End at the other side.

**Steps (disprove):**

1. Pick tiny sets, like $A=B=C=\{1\}$, or one empty set.
2. Compute both sides. Show they differ. Write "so the identity is false".

**Tiny example:** Prove $A-(A\cap B)=A-B$:

$A-(A\cap B)=A\cap\overline{A\cap B}=A\cap(\overline A\cup\overline B)=(A\cap\overline A)\cup(A\cap\overline B)=\emptyset\cup(A\cap\overline B)=A-B$.

Disprove $A-(B-C)=(A-B)-C$: take $A=B=C=\{1\}$. Left: $\{1\}-\emptyset=\{1\}$. Right: $\emptyset-\{1\}=\emptyset$. Different, so it is false.

**Traps:** A counterexample must be written with actual sets. You may also prove an identity with a membership table, or by showing each side is a subset of the other.

**بالعربي:** للإثبات: حوّل الـ difference لـ $\cap\overline B$ واستخدم القوانين. للنفي: مجموعات صغيرة زي $\{1\}$ واحسب الطرفين.
:::

::: rule Membership table
**Spot it:** "Use a membership table to show that ...".

**Steps:**

1. Columns for $A,B,C$ with 1 (in the set) and 0 (not in it), in the order 111 down to 000.
2. One column for each part of each side, inside out.
3. If the two final columns are identical, the identity holds. Write it.

**Tiny example:** $A-(B\cup C)=(A-B)\cap(A-C)$

| $A$ | $B$ | $C$ | $B\cup C$ | $A-(B\cup C)$ | $A-B$ | $A-C$ | $(A-B)\cap(A-C)$ |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 | 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Columns 5 and 8 are identical, so the identity holds.

**Traps:** Use 1 and 0 here, not T and F. Do not skip rows.

**بالعربي:** زي الـ truth table بس بـ 1 و 0، ولو العمودين الأخرانيين زي بعض يبقى صح.
:::

::: rule Generalized union and intersection
**Spot it:** $\bigcup_{i=1}^{n}A_i$ and $\bigcap_{i=1}^{n}A_i$ with a rule for $A_i$.

**Steps:**

1. Write the first few sets.
2. Union: everything in at least one set. Intersection: only what is in every set.

**Tiny example:** $A_i=\{1,2,\dots,i\}$ for $i=1,\dots,4$. $\bigcup_{i=1}^{4}A_i=\{1,2,3,4\}=A_4$ and $\bigcap_{i=1}^{4}A_i=\{1\}=A_1$.

**Traps:** When the sets grow, the union is the biggest and the intersection is the smallest.

**بالعربي:** اكتب أول كام مجموعة، الـ union كل اللي ظهر، والـ intersection اللي موجود في الكل.
:::

## Sequences and sums

::: rule Terms of a recurrence relation
**Spot it:** "$a_n=\dots a_{n-1}\dots$ with $a_0=\dots$. Find $a_2$, $a_3$." Lecture 3, Practice sheet 1, midterm T/F.

**Steps:**

1. Write the initial conditions.
2. Compute one term per line, showing the substitution.
3. For Fibonacci: $f_0=0$, $f_1=1$, $f_n=f_{n-1}+f_{n-2}$.

**Tiny example:** $a_n=3a_{n-1}-a_{n-2}$, $a_0=1$, $a_1=2$.

$a_2=3(2)-1=5$, $a_3=3(5)-2=13$, $a_4=3(13)-5=34$.

**Traps:** For $a_2$, $a_{n-2}$ is $a_0$. Check whether the sequence starts at $a_0$ or $a_1$.

**بالعربي:** عوّض حد حد واكتب التعويض، وخد بالك $a_{n-2}$ لما $n=2$ تبقى $a_0$.
:::

::: rule Does a sequence satisfy the recurrence?
**Spot it:** "The recurrence ... is satisfied by the sequence starting ...", "is $a_n=\dots$ a solution?".

**Steps (given terms):**

1. Put the given first terms in as initial conditions.
2. Compute the next terms from the recurrence.
3. Compare with the given terms: all equal, true. One differs, false.

**Steps (given a formula):**

1. Put the formula into the right side for $a_{n-1}$ and $a_{n-2}$.
2. Simplify. If you get the formula for $a_n$, it is a solution.

**Tiny example:** $a_n=2a_{n-1}+a_{n-2}-1$ and the terms $-2,1,-1,-2$: $a_2=2(1)+(-2)-1=-1$ ✓, $a_3=2(-1)+1-1=-2$ ✓. True.

Is $a_n=2^n+1$ a solution of $a_n=3a_{n-1}-2a_{n-2}$? $3(2^{n-1}+1)-2(2^{n-2}+1)=3\cdot2^{n-1}+3-2^{n-1}-2=2\cdot2^{n-1}+1=2^n+1$ ✓. Yes.

**Traps:** Check every given term, not only the first one.

**بالعربي:** احسب الحدود من الـ recurrence وقارنها، أو عوّض بالـ formula في الطرف اليمين وبسّط.
:::

::: rule Evaluate a summation
**Spot it:** "Find $\sum_{k=m}^{n}\dots$".

**Steps:**

1. Split a sum of terms into separate sums. Take constants out.
2. Use the table: $\sum_{k=1}^nk=\frac{n(n+1)}2$, $\sum k^2=\frac{n(n+1)(2n+1)}6$, $\sum k^3=\frac{n^2(n+1)^2}4$, $\sum_{k=0}^nar^k=\frac{ar^{n+1}-a}{r-1}$.
3. A constant term adds (number of terms) × constant. Number of terms $=n-m+1$.
4. If the lower limit is not 1, subtract the missing start: $\sum_{k=m}^n=\sum_{k=1}^n-\sum_{k=1}^{m-1}$.

**Tiny example:** $\sum_{k=1}^{10}(2k+1)=2\cdot\frac{10\cdot11}2+10=120$. $\sum_{k=0}^{4}3\cdot2^k=\frac{3\cdot2^5-3}{2-1}=93$. $\sum_{k=4}^{10}k=55-6=49$. $\sum_{k=1}^{5}k^2=\frac{5\cdot6\cdot11}6=55$.

**Traps:** $\sum_{k=1}^{10}1=10$, not 1. The geometric formula starts at $k=0$.

**بالعربي:** قسّم الـ sum وطلّع الثوابت واستخدم الجدول، ولو البداية مش من 1 اطرح الجزء الناقص.
:::

## Relations

::: rule Which pairs are in a relation
**Spot it:** "Which relations contain the pair ...?", "list the ordered pairs in $R$", "draw or tabulate $R$".

**Steps:**

1. For each pair $(a,b)$, put $a$ and $b$ into the rule of $R$.
2. True: the pair is in $R$. False: it is not.
3. To list $R$ on a small set, test every pair of $A\times A$ (rows $a$, columns $b$).

**Tiny example:** $R=\{(a,b)\mid a+b\text{ is even}\}$ on $\mathbb Z$: $(1,3)$ yes, $(2,5)$ no, $(0,0)$ yes, $(-1,1)$ yes. On $A=\{1,2,3,4\}$, $\{(a,b)\mid b=2a\}=\{(1,2),(2,4)\}$.

**Traps:** Order matters: $(a,b)$ puts $a$ first in the rule.

**بالعربي:** عوّض كل زوج في الشرط، أول رقم مكان $a$ والتاني مكان $b$.
:::

::: rule Reflexive, symmetric, antisymmetric, transitive
**Spot it:** "Is the relation reflexive? symmetric? ..." Sheet 3 questions 6 and 7, final question 3 (II).

**Steps:**

1. **Reflexive**: every $(a,a)$ for all $a\in A$ is in $R$.
2. **Symmetric**: for each $(a,b)$ in $R$, $(b,a)$ is in $R$ too.
3. **Antisymmetric**: no pair $(a,b)$ and $(b,a)$ together with $a\ne b$.
4. **Transitive**: whenever $(a,b)$ and $(b,c)$ are in $R$, $(a,c)$ is in $R$.
5. "Yes" needs a general reason. "No" needs one pair that breaks the rule, written out.

**Tiny example:** $R=\{(1,1),(2,2),(3,3),(1,2),(2,1),(2,3)\}$ on $\{1,2,3\}$.

Reflexive: **yes**, all three $(a,a)$. Symmetric: **no**, $(2,3)\in R$ but $(3,2)\notin R$. Antisymmetric: **no**, $(1,2)$ and $(2,1)$. Transitive: **no**, $(1,2),(2,3)\in R$ but $(1,3)\notin R$.

**Traps:** Reflexive needs every element of $A$, not only those that appear. The empty relation on a non-empty set is symmetric and transitive (nothing breaks them) but not reflexive.

**بالعربي:** لكل خاصية اكتب يا قاعدة عامة لو آه، يا زوج واحد بيكسرها لو لأ.
:::

::: rule Count the relations
**Spot it:** "How many relations are there on a set with $n$ elements?", "from $A$ to $B$?".

**Steps:**

1. A relation is a subset of $A\times A$ (or $A\times B$).
2. $A\times A$ has $n^2$ pairs, so there are $2^{n^2}$ relations on $A$.
3. From $A$ to $B$: $2^{\lvert A\rvert\lvert B\rvert}$.

**Tiny example:** On $\{a,b,c\}$: $2^{9}=512$. From a 2-element set to a 3-element set: $2^{6}=64$.

**Traps:** It is $2^{n^2}$, not $2^n$ or $n^2$.

**بالعربي:** الـ relation هي subset من $A\times A$، فعددها $2$ أس عدد الأزواج.
:::

::: rule Combine two relations
**Spot it:** "Find $R_1\cup R_2$, $R_1\cap R_2$, $R_1-R_2$, $R_2-R_1$".

**Steps:**

1. Treat each relation as a set of pairs.
2. Apply the set operation pair by pair.

**Tiny example:** $R_1=\{(1,1),(1,2),(2,3)\}$, $R_2=\{(1,2),(2,1),(3,3)\}$.

$R_1\cup R_2=\{(1,1),(1,2),(2,1),(2,3),(3,3)\}$, $R_1\cap R_2=\{(1,2)\}$, $R_1-R_2=\{(1,1),(2,3)\}$, $R_2-R_1=\{(2,1),(3,3)\}$.

**Traps:** $(1,2)$ and $(2,1)$ are different pairs.

**بالعربي:** هي نفس عمليات الـ sets بس العناصر أزواج مرتبة.
:::

## Graphs

::: rule Name the type of graph
**Spot it:** "Determine whether the graph is directed, has multiple edges or loops, and name its type", "which graph models this network?". Sheet 4 question 1.

**Steps:**

1. Directed or undirected edges?
2. Multiple edges between the same pair?
3. Loops?
4. Read the type from Table 1:

| Type | Edges | Multiple edges | Loops |
|---|---|---|---|
| Simple graph | undirected | no | no |
| Multigraph | undirected | yes | no |
| Pseudograph | undirected | yes | yes |
| Simple directed graph | directed | no | no |
| Directed multigraph | directed | yes | yes |
| Mixed graph | both | yes | yes |

**Tiny example:** Undirected, two edges between $a$ and $b$, no loop: **multigraph**. Add a loop at $c$: **pseudograph**. Arrows, no loops, no repeated arrows: **simple directed graph**.

**Traps:** One loop is enough to stop a graph being a multigraph. Links that work in both directions are undirected; one-way links are directed.

**بالعربي:** اسأل 3 أسئلة: directed؟ multiple edges؟ loops؟ وبعدين اقرأ النوع من الجدول.
:::

::: rule Degrees and neighbourhoods
**Spot it:** "Find the number of vertices, edges, the degree of each vertex", "$N(v)$", "isolated, pendant". Sheet 4 question 2.

**Steps:**

1. Count the vertices and the edges.
2. $\deg(v)$ = number of edge ends at $v$. A loop adds **2**.
3. $N(v)$ = the vertices joined to $v$ (with $v$ itself if it has a loop).
4. Degree 0 is isolated. Degree 1 is pendant.
5. Check: the sum of the degrees is $2\lvert E\rvert$.

**Tiny example:** Edges $ab, ac, bc, cd$ and a loop at $d$: 4 vertices, 5 edges. $\deg(a)=2$, $\deg(b)=2$, $\deg(c)=3$, $\deg(d)=3$. Sum $10=2\cdot5$ ✓. $N(c)=\{a,b,d\}$, $N(d)=\{c,d\}$.

**Traps:** A loop adds 2 to the degree but is one edge. Always do the sum check: it catches slips (it found two in the Sheet 4 model answer).

**بالعربي:** عدّ أطراف الـ edges عند كل vertex، والـ loop بـ 2، واتأكد إن المجموع $2\lvert E\rvert$.
:::

::: rule In-degree and out-degree
**Spot it:** A directed graph: "find $\deg^-(v)$ and $\deg^+(v)$". Sheet 4 question 4.

**Steps:**

1. $\deg^-(v)$ (in-degree): arrows that end at $v$.
2. $\deg^+(v)$ (out-degree): arrows that start at $v$.
3. A loop adds 1 to each.
4. Check: $\sum\deg^-=\sum\deg^+=\lvert E\rvert$.

**Tiny example:** Arrows $a\to b$, $b\to c$, $c\to a$, $a\to c$, and a loop at $b$: 5 edges. In: $a=1$, $b=2$, $c=2$. Out: $a=2$, $b=2$, $c=1$. Both sums are 5 ✓.

**Traps:** Here the sums equal $\lvert E\rvert$, not $2\lvert E\rvert$.

**بالعربي:** in اللي داخل، out اللي خارج، والـ loop بواحد لكل واحدة، والمجموع يساوي عدد الـ edges.
:::

::: rule Handshaking: can such a graph exist?
**Spot it:** "Can a simple graph have 15 vertices each of degree 5?", "a graph with degrees ...", "how many edges or vertices?". Sheet 4 question 3, suggested T/F.

**Steps:**

1. Add the degrees.
2. The sum must be even, because it equals $2\lvert E\rvert$. Odd sum: no such graph.
3. Even sum: $\lvert E\rvert=\frac{\text{sum}}2$.
4. For a simple graph also check: no degree is bigger than $n-1$.

**Tiny example:** Degrees $4,3,3,2,1$: sum $13$, odd, so **no** graph. Six vertices of degree 3: sum $18$, so $9$ edges (for example $K_{3,3}$). A graph with 10 edges where every vertex has degree 4: $4n=20$, so $n=5$.

**Traps:** An even sum is needed but is not always enough for a simple graph: $3,3,1,1$ has sum 8, but two vertices of degree 3 in a 4-vertex graph touch every other vertex, so no vertex can have degree 1.

**بالعربي:** اجمع الـ degrees: لو فردي مفيش graph، لو زوجي عدد الـ edges نص المجموع.
:::

::: rule Special graphs: complete, cycle, wheel, cube, complete bipartite
**Spot it:** $K_n$, $C_n$, $W_n$, $Q_n$, $K_{m,n}$: "how many vertices, edges, degrees? bipartite?". Suggested questions, midterm T/F.

**Steps:** Read from this table.

| Graph | Vertices | Edges | Degrees | Bipartite? |
|---|---|---|---|---|
| $K_n$ | $n$ | $\frac{n(n-1)}2$ | all $n-1$ | only for $n\le2$ |
| $C_n$ ($n\ge3$) | $n$ | $n$ | all 2 | when $n$ is even |
| $W_n$ | $n+1$ | $2n$ | hub $n$, rim 3 | never (triangles) |
| $Q_n$ | $2^n$ | $n2^{n-1}$ | all $n$ | always |
| $K_{m,n}$ | $m+n$ | $mn$ | $n$ on one side, $m$ on the other | always |

**Tiny example:** $K_6$: 6 vertices, 15 edges. $C_7$: 7 and 7, not bipartite. $W_5$: 6 vertices, 10 edges. $Q_3$: 8 vertices, 12 edges. $K_{2,4}$: 6 vertices, 8 edges.

**Traps:** $W_n$ has $n+1$ vertices, not $n$. $Q_n$ joins bit strings that differ in exactly one bit.

**بالعربي:** احفظ الجدول: $K_n$ كل اتنين متوصلين، $W_n$ هي $C_n$ زائد hub، و$Q_n$ الـ bits اللي بتختلف في bit واحدة.
:::

::: rule Bipartite or not
**Spot it:** "Is the graph bipartite? Justify." Sheet 4 question 5, every midterm.

**Steps:**

1. Colour one vertex red.
2. Colour all its neighbours blue, their neighbours red, and so on.
3. If an edge joins two vertices of the same colour, it is **not** bipartite. Name the odd cycle (a triangle is the usual one).
4. Otherwise it is bipartite. Write $V_1=\{\dots\}$ (red) and $V_2=\{\dots\}$ (blue).

**Tiny example:** Edges $ab, ad, bc, cd, ce, ef$: $V_1=\{a,c,f\}$, $V_2=\{b,d,e\}$. Every edge joins the two sets: **bipartite**. Edges $ab, bc, ca, cd, de$: the triangle $a,b,c$ is an odd cycle: **not bipartite**.

**Traps:** "Not bipartite" needs the odd cycle written out. Every tree is bipartite (no cycles at all).

**بالعربي:** لوّن بلونين بالتبادل، لو اتنين جنب بعض طلعوا نفس اللون يبقى فيه odd cycle ومش bipartite. لو نجح اكتب المجموعتين.
:::

::: rule Union of two graphs
**Spot it:** "Find the union of the pair of simple graphs". Sheet 4 question 6.

**Steps:**

1. Vertices: $V_1\cup V_2$.
2. Edges: $E_1\cup E_2$. An edge that is in both graphs is drawn once.

**Tiny example:** $G_1$: edges $ab, bc$. $G_2$: edges $bc, cd$. $G_1\cup G_2$: vertices $a,b,c,d$ and edges $ab, bc, cd$.

**Traps:** Do not draw a shared edge twice: the union of simple graphs is simple.

**بالعربي:** خد كل الـ vertices وكل الـ edges من الاتنين، والمشترك مرة واحدة.
:::

::: rule Adjacency list
**Spot it:** "Use an adjacency list to represent the graph". Sheet 4 question 7, midterms, final question 4.

**Steps:**

1. One row for each vertex, in order.
2. Undirected: write every neighbour. Directed: "initial vertex: terminal vertices", only the arrows that start there.
3. A loop puts the vertex in its own row.
4. Check: for a simple undirected graph the rows hold $2\lvert E\rvert$ names in total. For a directed graph they hold $\lvert E\rvert$.

**Tiny example:** Edges $ab, ac, bc, cd$: a: b, c · b: a, c · c: a, b, d · d: c.

**Traps:** In the undirected case every edge appears in two rows. An adjacency list is better for a sparse graph.

**بالعربي:** لكل vertex اكتب جيرانه. في الـ directed اكتب بس اللي السهم رايح له.
:::

::: rule Adjacency matrix
**Spot it:** "Represent the graph with an adjacency matrix", with a vertex order. Sheet 4, midterms, final.

**Steps:**

1. Write the vertex order on the rows and columns.
2. Entry $(i,j)$ = number of edges between $v_i$ and $v_j$. Directed: number of arrows from row $i$ to column $j$.
3. A loop puts **1** on the diagonal.
4. Undirected graphs give a symmetric matrix.

**Tiny example:** Order $a,b,c$. Two edges $ab$, one edge $bc$, a loop at $c$:

$$\begin{bmatrix}0&2&0\\2&0&1\\0&1&1\end{bmatrix}$$

**Traps:** A multiple edge gives a number bigger than 1. With loops, a row sum is not the degree. Keep the order the question gives.

**بالعربي:** الخانة $(i,j)$ عدد الـ edges بين الاتنين، والـ loop بـ 1 على الـ diagonal، وفي الـ directed من الصف للعمود.
:::

::: rule Incidence matrix
**Spot it:** "Represent the graph with an incidence matrix". Midterms (3 marks).

**Steps:**

1. Name the edges first: $e_1,e_2,\dots$, and write the list.
2. Rows are vertices, columns are edges.
3. Entry 1 if the edge touches the vertex, 0 if not.
4. Check: each column has two 1s, and a loop column has one 1.

**Tiny example:** $e_1=ab$, $e_2=bc$, $e_3$ = loop at $c$, $e_4=ac$:

$$\begin{array}{c|cccc}&e_1&e_2&e_3&e_4\\\hline a&1&0&0&1\\b&1&1&0&0\\c&0&1&1&1\end{array}$$

**Traps:** No edge names, no marks. Two parallel edges get two columns.

**بالعربي:** سمّي الـ edges الأول، الصفوف vertices والأعمدة edges، وكل عمود فيه 1 مرتين إلا الـ loop مرة.
:::

::: rule From a matrix to a drawing
**Spot it:** "Draw the graph with the adjacency matrix ...". Sheet 4 questions 8 and 9.

**Steps:**

1. Symmetric matrix: undirected. Not symmetric: directed.
2. Undirected: read only the upper half and the diagonal. Entry $k$ means $k$ edges; a diagonal entry is a loop.
3. Directed: each entry $(i,j)=k$ means $k$ arrows from row $i$ to column $j$.
4. Draw and label every vertex.

**Tiny example:** Order $a,b,c$: $\begin{bmatrix}0&1&1\\1&0&2\\1&2&1\end{bmatrix}$ is symmetric, so undirected: edge $ab$, edge $ac$, two edges $bc$, a loop at $c$.

**Traps:** Reading both halves of an undirected matrix doubles every edge.

**بالعربي:** لو symmetric يبقى undirected واقرأ النص الفوقاني بس، لو لأ يبقى directed من الصف للعمود.
:::

::: rule Isomorphic or not
**Spot it:** "Are the graphs isomorphic? Justify." Lecture 4 practice, every midterm (5 to 6 marks).

**Steps:**

1. Count vertices. Count edges.
2. Write both degree sequences.
3. Compare structure: triangles, cycles, and whether the vertices of equal degree are adjacent.
4. If anything differs: **not isomorphic**. Name the difference.
5. If all match: write a mapping $f$ that sends each vertex to one of the same degree.
6. Check **every** edge: $\{a,b\}$ an edge in $G$ means $\{f(a),f(b)\}$ is an edge in $H$. Then write "isomorphic".

**Tiny example:** $G$: edges $ab, bc, cd, da, ac$. $H$: edges $wx, xy, yz, zw, xz$. Both: 4 vertices, 5 edges, degrees $3,3,2,2$. Map $a\to x$, $c\to z$, $b\to w$, $d\to y$. Edges: $ab\to xw$ ✓, $bc\to wz$ ✓, $cd\to zy$ ✓, $da\to yx$ ✓, $ac\to xz$ ✓. **Isomorphic.**

**Traps:** Equal degree sequences do not prove isomorphism (a Fall 2025 model answer stopped there and was wrong). Always check every edge of your mapping.

**بالعربي:** عدّ vertices و edges و degrees، ولو كله زي بعض اعمل mapping وراجع كل edge. فرق واحد يكفي إنهم مش isomorphic.
:::

## Paths and trees

::: rule Path, simple path, circuit, length
**Spot it:** "Does each list of vertices form a path? Is it simple? A circuit? What is its length?". Lecture 5, Sheet 5 question 1.

**Steps:**

1. Check each consecutive pair is an edge. One missing edge: **not a path**.
2. Length = number of edges = number of vertices listed minus 1.
3. Starts and ends at the same vertex: **circuit**.
4. No edge used twice: **simple**.

**Tiny example:** Edges $ab, bc, cd, da, bd$. $a,b,d,c$: simple path of length 3. $a,b,c,d,a$: simple circuit of length 4. $a,c,d$: not a path (no edge $ac$). $a,b,d,a,b$: a path of length 4, not simple ($ab$ twice).

**Traps:** "Simple" here means no repeated edge. Count edges, not vertices.

**بالعربي:** كل اتنين ورا بعض لازم بينهم edge. الطول عدد الـ edges، ولو رجع لنفس النقطة يبقى circuit، ولو مفيش edge اتكرر يبقى simple.
:::

::: rule Connected, strongly connected, weakly connected
**Spot it:** "Is the graph connected?", "strongly or weakly connected?". Sheet 5 questions 2 and 3, final question 4.

**Steps:**

1. Undirected: connected if there is a path between every pair. Otherwise name two vertices with no path.
2. Directed, **strongly**: from every vertex you can reach every other one, following the arrows.
3. Directed, **weakly**: connected when you ignore the arrow directions.
4. To show "not strongly": find a vertex with no way out (or no way in), or name a pair $a,b$ with no directed path from $a$ to $b$.

**Tiny example:** Arrows $a\to b$, $b\to c$, $c\to a$, $c\to d$. From $d$ there is no arrow out, so there is no path from $d$ to $a$: **not strongly connected**. Without directions it is one piece: **weakly connected**.

**Traps:** Strongly connected implies weakly connected. Always name the pair that fails.

**بالعربي:** strongly يعني تقدر تروح من أي vertex لأي vertex مع الأسهم. weakly يعني متصل لو شلت الأسهم. دوّر على vertex مفيش منها خروج.
:::

::: rule Count paths of length r with the adjacency matrix
**Spot it:** "How many paths of length $r$ from $a$ to $d$?". Lecture 5.

**Steps:**

1. Write $A$ in the vertex order.
2. Compute $A^r$ (row times column).
3. The answer is the $(i,j)$ entry of $A^r$.
4. If asked, list the paths to check.

**Tiny example:** Triangle $a,b,c$: $A=\begin{bmatrix}0&1&1\\1&0&1\\1&1&0\end{bmatrix}$, $A^2=\begin{bmatrix}2&1&1\\1&2&1\\1&1&2\end{bmatrix}$. Paths of length 2 from $a$ to $b$: entry $(1,2)=1$, the path $a,c,b$. $A^3$ has $(1,1)$ entry 2: the circuits $a,b,c,a$ and $a,c,b,a$.

**Traps:** A path of length $r$ has $r$ edges. Vertices may repeat in these counts.

**بالعربي:** ارفع الـ matrix لأس $r$، والخانة $(i,j)$ هي عدد الـ paths بطول $r$.
:::

::: rule Is it a tree?
**Spot it:** "Which of these graphs are trees?". Lecture 5, Sheet 5.

**Steps:**

1. A tree is connected and has no simple circuit.
2. Fast check: $n$ vertices need exactly $n-1$ edges, and the graph must be one piece.
3. Not a tree: name the circuit, or say it is not connected.

**Tiny example:** 6 vertices, edges $ab, bc, ca, de, ef$: 5 edges, but $a,b,c,a$ is a circuit and $d$ is cut off from $a$. **Not a tree.** Edges $ab, bc, cd, de, ef$: 5 edges, one piece: **a tree**.

**Traps:** $n-1$ edges alone is not enough: check that it is connected too.

**بالعربي:** الـ tree متصلة ومن غير circuit، وعدد الـ edges $n-1$.
:::

::: rule Rooted tree words
**Spot it:** "Find the parent, children, siblings, ancestors, descendants, internal vertices, leaves, subtree". Lecture 5, Sheet 5.

**Steps:**

1. The root is at the top. Every edge points down, away from the root.
2. Parent: the vertex just above. Children: just below. Siblings: same parent.
3. Ancestors: every vertex on the path up to the root. Descendants: everything below.
4. Internal: has at least one child (the root too, if it has children). Leaf: no children.
5. Subtree at $v$: $v$ and all its descendants with their edges.
6. Binary tree: the first child is the left child, the second the right child.
7. A new root gives a new rooted tree: redraw from that vertex.

**Tiny example:** Root $r$ with children $s,t$. $s$ has children $u,v$. $t$ has child $w$. $w$ has children $x,y$.

Parent of $w$: $t$. Children of $s$: $u,v$. Siblings of $u$: $v$. Ancestors of $y$: $w,t,r$. Descendants of $t$: $w,x,y$. Internal: $r,s,t,w$. Leaves: $u,v,x,y$. Subtree at $t$: $t,w,x,y$ with edges $tw, wx, wy$.

**Traps:** A vertex is not its own ancestor. The root is internal unless the tree has one vertex.

**بالعربي:** الـ root فوق، parent اللي فوقيك على طول، ancestors كل اللي فوقيك لحد الـ root، والـ leaf ملهاش children.
:::

::: rule Level, height, full m-ary, balanced
**Spot it:** "Find the level of each vertex and the height", "is it a full $m$-ary tree?", "is it balanced?". Lecture 5, Sheet 5.

**Steps:**

1. Level of $v$ = length of the path from the root. The root is level 0.
2. Height = the largest level.
3. Full $m$-ary: **every** internal vertex has exactly $m$ children. Binary: $m=2$.
4. Balanced: all leaves are at level $h$ or $h-1$.

**Tiny example:** The tree in the box above: level 0: $r$. Level 1: $s,t$. Level 2: $u,v,w$. Level 3: $x,y$. Height 3. Not full binary: $t$ has one child. Leaves are at levels 2 and 3 $=h-1$ and $h$: **balanced**.

**Traps:** One internal vertex with a different number of children breaks "full". Leaves at three different levels are never balanced.

**بالعربي:** الـ level بعد الـ vertex عن الـ root، والـ height أكبر level. full يعني كل internal ليه $m$ children بالظبط، وbalanced يعني الـ leaves في آخر levelين بس.
:::

::: rule Full m-ary tree formulas
**Spot it:** "A full $m$-ary tree with ... leaves (or vertices, or internal vertices). How many ...?". Suggested questions.

**Steps:**

1. Write what you know: $m$ and one of $n$, $i$, $l$.
2. Use $n=mi+1$ and $n=i+l$ (and so $l=(m-1)i+1$).
3. From $n$: $i=\frac{n-1}m$, $l=\frac{(m-1)n+1}m$. From $l$: $n=\frac{ml-1}{m-1}$, $i=\frac{l-1}{m-1}$.
4. The answers must be whole numbers.

**Tiny example:** Full 3-ary, $n=13$: $i=\frac{12}3=4$, $l=13-4=9$. Full binary, $l=20$: $i=19$, $n=39$. Full 5-ary, $i=8$: $n=41$, $l=33$.

**Traps:** Every tree has $n-1$ edges. The formulas hold only for full trees.

**بالعربي:** $n=mi+1$ و $n=i+l$، ومن الاتنين تطلع أي حاجة ناقصة.
:::

## Spanning trees and shortest paths

::: rule Find a spanning tree, or count them
**Spot it:** "Find a spanning tree", "find all spanning trees", "how many spanning trees does $K_n$ have?". Lecture 6, Sheet 6 question 1.

**Steps (find one):**

1. Check the graph is connected.
2. Find a simple circuit and remove one of its edges.
3. Repeat until no circuit is left. Keep every vertex.
4. Check: $n-1$ edges.

**Steps (count all, small graph):**

1. Number of edges to remove $=\lvert E\rvert-(n-1)$.
2. Go through every choice of edges to remove. Throw out the choices that leave a circuit (or cut off a vertex).
3. For $K_n$ use Cayley: $n^{n-2}$.

**Tiny example:** Square $ab, bc, cd, da$ with diagonal $ac$: 4 vertices, 5 edges, remove 2. There are 10 ways to choose 2 edges. Two of them leave a triangle ($ab,bc,ac$ or $ac,cd,da$). So **8** spanning trees. $K_4$ has $4^2=16$, $K_5$ has $5^3=125$.

**Traps:** A bridge edge (the only edge to a vertex) is in every spanning tree.

**بالعربي:** شيل edge من كل circuit لحد ما يفضل $n-1$ edges. وللعدّ جرّب كل الاختيارات واستبعد اللي فاضل فيها circuit.
:::

::: rule Kruskal's algorithm
**Spot it:** "Find the minimum spanning tree using Kruskal's algorithm". Final question 1 (II), quizzes, Lecture 6.

**Steps:**

1. Sort **all** edges by weight, smallest first.
2. Go down the list. Take an edge if it makes no cycle; skip it if it does.
3. Stop when you have $n-1$ edges.
4. Write the table as in the lecture: edge, selected or not, reason, weight.
5. Write the MST edges and the **total weight**. Draw the tree.

**Tiny example:** Edges $AB\,2$, $AC\,5$, $BC\,1$, $BD\,4$, $CD\,6$, $CE\,7$, $DE\,2$ ($n=5$, so 4 edges).

| Sorting | Selected | Reason | Weight |
|---|---|---|---|
| (B,C,1) | YES | no cycle | 1 |
| (A,B,2) | YES | no cycle | 2 |
| (D,E,2) | YES | no cycle | 2 |
| (B,D,4) | YES | no cycle, 4 edges: done | 4 |
| (A,C,5) | NO | cycle A, B, C | - |
| (C,D,6) | NO | cycle C, B, D | - |
| (C,E,7) | NO | cycle C, B, D, E | - |

MST $=\{BC, AB, DE, BD\}$, total $1+2+2+4=9$.

**Traps:** Rejected edges need the reason "cycle". Equal weights may go in either order. Do not forget the total weight. Kruskal is better for sparse graphs.

**بالعربي:** رتّب كل الـ edges، خد الأصغر اللي مش بيعمل cycle، ووقف عند $n-1$، واكتب الجدول والـ total.
:::

::: rule Prim's algorithm
**Spot it:** "Find the MST using Prim's algorithm (start at ...)". Final question 1 (II), quizzes.

**Steps:**

1. Start with the given vertex (or any vertex).
2. List the candidate edges: edges with one end in the tree and one end outside.
3. Pick the cheapest. Add it and its new vertex.
4. Repeat until all vertices are in. Drop candidates whose two ends are both in the tree.
5. Table: iteration, tree vertices, candidate edges, edge picked. End with the total weight.

**Tiny example:** Same graph, start at $A$.

| Iteration | Tree vertices | Candidate edges | Edge picked |
|---|---|---|---|
| 0 | {A} | (A,B,2) (A,C,5) | (A,B,2) |
| 1 | {A,B} | (A,C,5) (B,C,1) (B,D,4) | (B,C,1) |
| 2 | {A,B,C} | (B,D,4) (C,D,6) (C,E,7) | (B,D,4) |
| 3 | {A,B,C,D} | (C,E,7) (D,E,2) | (D,E,2) |
| 4 | {A,B,C,D,E} | none | done, 4 edges |

Total $2+1+4+2=9$, the same as Kruskal.

**Traps:** Prim grows one tree; never pick an edge that is not touching the tree. Prim is better for dense graphs.

**بالعربي:** ابدأ من vertex، وكل مرة خد أرخص edge طالع من الشجرة لبره، لحد ما كل الـ vertices تدخل.
:::

::: rule Dijkstra's algorithm
**Spot it:** "Determine the shortest path from $A$ to all other vertices using Dijkstra's algorithm". Final question 1 (II), quizzes, Sheet 6.

**Steps (Lecture 6):**

1. Distance 0 for the source, $\infty$ for the others. All unvisited.
2. Take the unvisited vertex with the smallest distance as the current vertex. Mark it visited (✓).
3. For each unvisited neighbour: new distance = current distance + edge weight. Keep it if it is smaller. Note the previous vertex.
4. Repeat 2 and 3 until all are visited.
5. Table: one row for each vertex, one column for each step.
6. Write each final distance **and** its path.

**Tiny example:** Same graph, source $A$.

| Vertex | Initial | From A | Via B | Via C | Via D |
|---|---|---|---|---|---|
| A | **0 ✓** | 0 | 0 | 0 | 0 |
| B | ∞ | **2 ✓** | 2 | 2 | 2 |
| C | ∞ | 5 | **3 ✓** | 3 | 3 |
| D | ∞ | ∞ | 6 | **6 ✓** | 6 |
| E | ∞ | ∞ | ∞ | 10 | **8 ✓** |

Paths: B $=2$ (A→B), C $=3$ (A→B→C), D $=6$ (A→B→D), E $=8$ (A→B→D→E). Visiting order: A, B, C, D, E.

**Traps:** A visited vertex never changes. Dijkstra works only with non-negative weights. A distance without its path loses marks; check the path really adds up to the distance.

**بالعربي:** المصدر 0 والباقي ∞. كل مرة خد أقرب vertex مش متزار، حدّث جيرانه، وعلّمه visited. وفي الآخر اكتب المسافة والـ path.
:::

::: rule Bellman-Ford algorithm
**Spot it:** "Shortest paths with negative weights", "detect a negative cycle". Lecture 6.

**Steps:**

1. Distance 0 for the source, $\infty$ for the others.
2. Fix an order of the edges. Relax **all** edges, $V-1$ times: for edge $(u,v)$ with weight $w$, if $d(u)+w<d(v)$, set $d(v)=d(u)+w$.
3. Write the distances after each round.
4. One more round: if any distance still drops, there is a **negative cycle**.

**Tiny example:** Directed: $S\to A\ 4$, $S\to B\ 5$, $A\to C\ 3$, $B\to A\ -2$, $B\to C\ 4$. Relax in this order.

| Round | S | A | B | C |
|---|---|---|---|---|
| start | 0 | ∞ | ∞ | ∞ |
| 1 | 0 | 3 | 5 | 7 |
| 2 | 0 | 3 | 5 | 6 |
| 3 | 0 | 3 | 5 | 6 |
| check | 0 | 3 | 5 | 6 |

No change in the check round: no negative cycle. $A=3$ (S→B→A), $C=6$ (S→B→A→C). Dijkstra would fix $A=4$ too early and give $C=7$: wrong.

**Traps:** Relax every edge in every round, not only the edges of the newest vertex. Time is $O(VE)$, slower than Dijkstra.

**بالعربي:** relax كل الـ edges $V-1$ مرة، ولو في لفة زيادة حاجة لسه بتقل يبقى فيه negative cycle.
:::

## Machines

::: rule Finite-state machine: output for an input string
**Spot it:** "Find the output generated from the input string ...". Final question 2 (8 marks), Sheet 7, quizzes.

**Steps:**

1. Write the state table first (from the diagram if needed).
2. Start in $s_0$.
3. For each input symbol: look at the row of the current state. The next state is $f$ and the output is $g$.
4. Write one line per symbol: step, current state, input, next state, output.
5. Read the outputs in order: that is the output string.

**Tiny example:**

| State | $f$: 0 | $f$: 1 | $g$: 0 | $g$: 1 |
|---|---|---|---|---|
| $s_0$ | $s_1$ | $s_0$ | 1 | 0 |
| $s_1$ | $s_1$ | $s_2$ | 0 | 1 |
| $s_2$ | $s_0$ | $s_1$ | 1 | 1 |

Input 0110:

| Step | Current state | Input | Next state | Output |
|---|---|---|---|---|
| 1 | $s_0$ | 0 | $s_1$ | 1 |
| 2 | $s_1$ | 1 | $s_2$ | 1 |
| 3 | $s_2$ | 1 | $s_1$ | 1 |
| 4 | $s_1$ | 0 | $s_1$ | 0 |

Output string: **1110**.

**Traps:** The output belongs to the transition, so take it from the row of the **current** state. The output string has as many symbols as the input.

**بالعربي:** ابدأ من $s_0$، ولكل رمز بص على صف الـ state الحالية: $f$ تديك الجاية و$g$ تديك الـ output. اكتب سطر لكل رمز.
:::

::: rule State table from a diagram, and a diagram from a table
**Spot it:** "Write the state table for the machine with this state diagram", "draw the state diagram for this table". Final question 2, Sheet 7 questions 1 and 3.

**Steps (diagram to table):**

1. One row per state: $s_0,s_1,\dots$
2. For each arrow $s_i\xrightarrow{x/y}s_j$: in row $s_i$, write $s_j$ under $f$: $x$ and $y$ under $g$: $x$.
3. Check: every row has an arrow for input 0 and one for input 1.

**Steps (table to diagram):**

1. Draw one circle per state. Mark the start state with an arrow.
2. Each row gives two arrows: input 0 to $f(0)$ labelled $0/g(0)$, input 1 to $f(1)$ labelled $1/g(1)$.
3. An arrow back to the same state is a loop.

**Tiny example:** Diagram arrows: $s_0\xrightarrow{0/1}s_1$, $s_0\xrightarrow{1/0}s_0$, $s_1\xrightarrow{0/0}s_0$, $s_1\xrightarrow{1/1}s_1$.

| State | $f$: 0 | $f$: 1 | $g$: 0 | $g$: 1 |
|---|---|---|---|---|
| $s_0$ | $s_1$ | $s_0$ | 1 | 0 |
| $s_1$ | $s_0$ | $s_1$ | 0 | 1 |

Input 1001 then gives the states $s_0,s_0,s_1,s_0,s_0$ and the output **0100**.

**Traps:** Arrow labels are input/output (the slides also write "input,output"). Do not swap $f$ and $g$ columns.

**بالعربي:** كل سهم $x/y$ من $s_i$ لـ $s_j$: في صف $s_i$ اكتب $s_j$ تحت $f(x)$ و$y$ تحت $g(x)$. والعكس للرسم.
:::

::: rule Build a machine with output (pattern detector)
**Spot it:** "Construct a finite-state machine that outputs 1 when ...".

**Steps:**

1. Decide what the machine must remember. Give one state to each case (for example: "last input was 0", "last input was 1").
2. For each state and each input, decide the next state and the output.
3. Write the state table, then draw the diagram with $x/y$ labels.
4. Test it on a short string.

**Tiny example:** Output 1 when the last two inputs were 11. $s_0$: the last input was not 1 (or nothing read yet). $s_1$: the last input was 1.

| State | $f$: 0 | $f$: 1 | $g$: 0 | $g$: 1 |
|---|---|---|---|---|
| $s_0$ | $s_0$ | $s_1$ | 0 | 0 |
| $s_1$ | $s_0$ | $s_1$ | 0 | 1 |

Test 01101: states $s_0,s_0,s_1,s_1,s_0,s_1$, output **00100** ✓.

**Traps:** Every state needs a move for every input symbol. Test before you hand it in.

**بالعربي:** حدد الماكينة محتاجة تفتكر إيه، واعمل state لكل حالة، واملا الجدول، وجرّبها على string قصيرة.
:::

::: rule Build a recogniser (accepting states)
**Spot it:** "Construct a finite-state automaton that recognises ...", password checker, "is the string accepted?". Lecture 7 password example.

**Steps:**

1. A recogniser has no output. It has a start state and accepting states (double circles).
2. Give one state to each fact the machine must remember.
3. Draw the moves for every input symbol.
4. A string is accepted if the run **ends** in an accepting state.
5. Test one string that should pass and one that should fail.

**Tiny example:** Accept bit strings with an even number of 1s. States $E$ (even so far, start, accepting) and $O$ (odd so far). A 1 swaps $E$ and $O$. A 0 stays. Run 1011: $E,O,O,E,O$: ends in $O$, **rejected**. Run 1001: $E,O,O,O,E$: **accepted**.

**Traps:** Passing through an accepting state in the middle does not count; only the last state counts.

**بالعربي:** الـ recogniser ملوش output، الـ string تتقبل لو آخر state accepting بس.
:::

::: rule What does this machine do?
**Spot it:** "What does the machine detect?", "describe what it computes". Sheet 7, quizzes, suggested questions.

**Steps:**

1. Run it on a few short strings.
2. Note when it outputs 1, or what the output looks like next to the input.
3. Say the rule in one sentence and check it on one more string.

**Tiny example:** $s_0$: $f=s_0,s_1$, $g=0,0$. $s_1$: $f=s_0,s_1$, $g=1,1$. Input 1101 gives output **0110**: the output is the input moved one place to the right, with a 0 first. It is a **unit delay**: each output is the previous input.

**Traps:** Give the rule, not only the output string.

**بالعربي:** شغّلها على كذا string صغيرة، وشوف إمتى بتطلع 1، واكتب القاعدة في جملة.
:::

::: rule Turing machine: final tape
**Spot it:** "What is the final tape when the Turing machine ... is run on the tape ...?", or a choice question on what a 5-tuple means. Final question 2 (II), Sheet 7 question 4.

**Steps:**

1. Each 5-tuple is (state, symbol read, next state, symbol written, move L or R).
2. Start in $s_0$ with the head on the first non-blank cell (unless told otherwise).
3. Find the tuple for (current state, symbol under the head). Write the new symbol, change the state, move the head.
4. Rewrite the whole tape on a new line after each step, with the head marked.
5. When no tuple matches (state, symbol), the machine **halts**. Write the final tape.

**Tiny example:** Rules $(s_0,0,s_0,1,R)$, $(s_0,1,s_1,1,R)$, $(s_1,0,s_1,0,R)$, $(s_1,1,s_0,0,R)$, $(s_0,B,s_2,B,L)$, $(s_1,B,s_2,1,L)$. Tape 0110.

| Step | State | Tape (head in brackets) | Rule used |
|---|---|---|---|
| 0 | $s_0$ | B [0] 1 1 0 B | $(s_0,0,s_0,1,R)$ |
| 1 | $s_0$ | B 1 [1] 1 0 B | $(s_0,1,s_1,1,R)$ |
| 2 | $s_1$ | B 1 1 [1] 0 B | $(s_1,1,s_0,0,R)$ |
| 3 | $s_0$ | B 1 1 0 [0] B | $(s_0,0,s_0,1,R)$ |
| 4 | $s_0$ | B 1 1 0 1 [B] | $(s_0,B,s_2,B,L)$ |
| 5 | $s_2$ | B 1 1 0 [1] B | none: halt |

Final tape: **… B 1 1 0 1 B …**

A 5-tuple like $(s_0,1,s_1,0,R)$ means: in $s_0$ reading 1, go to $s_1$, write 0, move right.

**Traps:** Write first, then move. The head can move left onto a blank before the input. Halting is "no rule fits", not "reached the end of the input".

**بالعربي:** لكل خطوة: اقرأ، دوّر على الـ tuple، اكتب، غيّر الـ state، اتحرك. ولو مفيش tuple يبقى halt. اكتب الشريط كله كل خطوة.
:::

::: rule Turing machine that adds two numbers (unary)
**Spot it:** "Adding two numbers using a Turing machine", "1101 = 2 + 1". Lecture 7.

**Steps:**

1. Unary: the number $m$ is $m$ ones. The two numbers are separated by a 0.
2. Move right over the first block of 1s.
3. Change the separator 0 into a 1.
4. Move right to the blank after the second block, step left, and erase one 1.
5. What is left is $m+n$ ones.

**Tiny example:** Rules $(s_0,1,s_0,1,R)$, $(s_0,0,s_1,1,R)$, $(s_1,1,s_1,1,R)$, $(s_1,B,s_2,B,L)$, $(s_2,1,s_3,B,L)$. Tape for $3+2$: 111 0 11. After the separator becomes 1: 111111. The last 1 is erased: **11111** = 5.

**Traps:** The lecture trace for $2+1$ stops at 1111 (four 1s) and asks "Limitations?". The machine must erase one 1 to give the right answer. In a Turing machine a carry is kept in the states, not on the tape.

**بالعربي:** حوّل الـ 0 اللي في النص لـ 1، وبعدين امسح 1 من الآخر، يفضل عدد الواحدات هو المجموع.
:::

::: rule Short theory questions on machines and languages
**Spot it:** "FSA or TM?", "Can an FSA add two numbers?", "syntax or semantics?", "what is a formal language?". Lecture 7.

**Steps:** Answer with the matching fact.

1. A **formal language** is a set of strings made from the symbols of an alphabet.
2. **Syntax** is the structure (word order, brackets). **Semantics** is the meaning. FSMs and TMs check syntax.
3. An **FSM** has a finite set of states, no memory beyond its current state, and only reads its input.
4. A **Turing machine** has states, an infinite tape, and a head that reads, writes and moves left or right.

**Tiny example:** "Can a finite-state automaton add two unary numbers?" No. It cannot remember both numbers and cannot write on its input. A Turing machine can, because it rewrites the separator 0 as a 1.

**Traps:** "$x=4\div0$" has correct syntax but no meaning (semantics). An FSA can recognise a string; it cannot transform one string into another.

**بالعربي:** الـ FSM ذاكرتها الـ state بس وبتقرأ بس، الـ TM بتقرأ وتكتب على شريط لا نهائي، فهي أقوى.
:::

=== suggest | exam | Suggested questions for the final | Written in the style of the past final, with answers | Not from the lecturer
**Practice questions I wrote** to match the Fall 2025 final. Nobody can know the real exam.

::: q S1. MST and Dijkstra
Vertices A to E. Edges: AB 6, AC 1, AD 5, BC 2, BE 3, CD 4, CE 8, DE 7. Kruskal, Prim from A, Dijkstra from A.
!graph w | A 0 1.2; B 2 0; C 2 1.2; D 2 2.4; E 4 1.2 | A-B 6; A-C 1; A-D 5; B-C 2; B-E 3; C-D 4; C-E 8; D-E 7 |
---
1. Kruskal: AC 1, BC 2, BE 3, CD 4. AD 5 is not needed. Weight **10**
2. Prim: AC 1, CB 2, BE 3, CD 4 = 10
3. Dijkstra: C 1, B 3 (via C), D 5 (direct, or via C also 5), E 6 (A→C→B→E)
:::
::: q S2. Finite-state machine
$s_0$: $s_1,s_0$ / 0, 0 · $s_1$: $s_1,s_2$ / 0, 0 · $s_2$: $s_1,s_0$ / 1, 0. Draw it. Output for 0100110? What does it detect?
!graph state | s0 0 0; s1 2 0; s2 4 0 | s0-s0 1/0; s0-s1 0/0; s1-s1 0/0; s1-s2 1/0; s2-s1 0/1; s2-s0 1/0; >s0 |
---
States: $s_0,s_1,s_2,s_1,s_1,s_2,s_0,s_1$. Output: **0010000**
It outputs 1 when the last three inputs were **010**.
:::
::: q S3. Turing machine
$(s_0,1,s_0,0,R)$, $(s_0,0,s_0,1,R)$, $(s_0,B,s_1,B,L)$. Tape 1011. Final tape? What does it do?
---
1. 1→0, 0→1, 1→0, 1→0, then B: go to $s_1$ and move left. No rule for $s_1$: halt.
2. Tape **0100**: it flips every bit (one's complement).
:::
::: q S4. Induction
Prove $1\cdot2+2\cdot3+\dots+n(n+1)=\dfrac{n(n+1)(n+2)}3$ for $n\ge1$.
---
1. $n=1$: $2=\frac{1\cdot2\cdot3}3=2$ ✓
2. Step: $\frac{k(k+1)(k+2)}3+(k+1)(k+2)=\frac{(k+1)(k+2)(k+3)}3$ ✓ ∎
:::
::: q S5. True or false, with a reason
(a) A graph with degrees 3, 3, 2, 1 exists. (b) $C_7$ is bipartite. (c) If $R$ is symmetric and transitive then it is reflexive. (d) A connected graph with 9 vertices and 8 edges is a tree. (e) $\varnothing\in\{\varnothing\}$
---
(a) **False**: the sum 9 is odd. (b) **False**: odd cycle. (c) **False**: the empty relation. (d) **True**: connected with $n-1$ edges. (e) **True**.
:::
::: q S6. Proof two ways
If $n^2-4n$ is odd then $n$ is odd.
---
1. Contraposition: $n=2k$ gives $n^2-4n=4k^2-8k=2(2k^2-4k)$: even ✓
2. Contradiction: suppose $n^2-4n$ is odd and $n$ is even. The same line says it is even. Impossible. ∎
:::
::: q S7. Counting and trees
(a) How many vertices has a full 4-ary tree with 25 leaves? (b) Edges of $K_{3,5}$, $W_6$, $Q_4$? (c) How many relations on $\{a,b,c\}$ are there?
---
(a) $l=3i+1$, so $i=8$ and $n=33$. (b) 15, 12, 32. (c) $2^9=512$.
:::

=== rules | rules | Revision sheet | Rules, steps, drawings and traps | All seven lectures
## Rules
::: rule Logic
$$p\to q\equiv\neg p\lor q\equiv\neg q\to\neg p\qquad\neg(p\to q)\equiv p\land\neg q$$
$$\neg(p\land q)\equiv\neg p\lor\neg q\qquad\neg(p\lor q)\equiv\neg p\land\neg q\qquad p\leftrightarrow q\equiv(p\to q)\land(q\to p)$$
DNF = OR of ANDs. CNF = AND of ORs. $n$ letters: $2^n$ rows.
:::
::: rule Sets
$$|\mathcal P(A)|=2^{|A|}\quad|A\times B|=|A||B|\quad|A\cup B|=|A|+|B|-|A\cap B|\quad\text{relations on }A:2^{n^2}$$
$$A-B=A\cap\overline B\qquad A\oplus B=(A-B)\cup(B-A)\qquad\overline{A\cup B}=\overline A\cap\overline B$$
:::
::: rule Sums
$$\sum k=\tfrac{n(n+1)}2\qquad\sum k^2=\tfrac{n(n+1)(2n+1)}6\qquad\sum k^3=\tfrac{n^2(n+1)^2}4\qquad\sum_{0}^{n}ar^k=\tfrac{ar^{n+1}-a}{r-1}$$
:::
::: rule Graphs
$$\sum\deg(v)=2|E|\qquad\sum\deg^-(v)=\sum\deg^+(v)=|E|$$
$K_n$: $\frac{n(n-1)}2$ edges · $C_n$: $n$ · $W_n$: $2n$ · $Q_n$: $n2^{n-1}$ · $K_{m,n}$: $mn$ · bipartite = no odd cycle · paths of length $r$: $A^r$
:::
::: rule Trees
$$\text{edges}=n-1\qquad n=mi+1\qquad n=i+l\qquad l=(m-1)i+1\qquad K_n:\ n^{n-2}\text{ spanning trees}$$
:::
::: rule Algorithms
**Kruskal**: sort edges, take the cheapest without a cycle, until $n-1$.
**Prim**: grow one tree with the cheapest edge that leaves it.
**Dijkstra**: nearest unvisited vertex next, relax its neighbours. No negative weights.
**Bellman-Ford**: relax all edges $V-1$ times, one more round finds negative cycles.
:::
::: rule Machines
FSM row: state, $f(0),f(1),g(0),g(1)$. Arrow label: input/output.
Turing tuple: (state, read, next, write, move). Halt when no rule fits.
:::

## Steps for each question
::: idea Induction: 6 marks, five lines
1. Let $P(n)$ be the statement. 2. **Basis**: put the first $n$, both sides equal. 3. **Assume** $P(k)$ is true. 4. **Show** $P(k+1)$: start from one side, use the assumption, factor. 5. "By induction $P(n)$ is true for all $n\ge\dots$"
:::
::: idea Contradiction and contraposition
**Contradiction**: assume the statement is false → use definitions ($2k$, $2k+1$, $\frac ab$) → reach something impossible → so it is true.
**Contraposition**: write (not $q$) → (not $p$) → assume not $q$ → reach not $p$.
:::
::: idea Isomorphic or not
Count vertices → edges → degree sequence → triangles and neighbours of equal degrees. All equal: write the mapping and check every edge. One differs: not isomorphic, name it.
:::
::: idea Kruskal and Prim
**Kruskal** table: edge, weight, accept or reject, reason. Sort all edges first, stop at $n-1$ accepted.
**Prim** table: tree vertices, edges that leave it, cheapest one. End with the **total weight**.
:::
::: idea Dijkstra
Table: one row for each step, one column for each vertex. Start 0, others ∞ → pick the nearest unvisited → relax its neighbours → mark it → repeat. End with **distance and path**.
:::
::: idea Machine and Turing: 10 marks
**FSM**: draw the state table → trace: input, state, next state, output, one symbol at a time.
**Turing**: read → find the tuple (state, symbol) → write → change state → move → stop when no tuple fits. Rewrite the whole tape in each line.
:::
::: idea Relation on a set
Reflexive: every $(a,a)$. Symmetric: each pair with its reverse. Antisymmetric: no two-way pair with $a\ne b$. Transitive: $(a,b),(b,c)$ need $(a,c)$. For **no**, write one counterexample.
:::
## Draw from memory
!fig special | Complete, cycle, wheel, cube and complete bipartite graphs.
!graph state | s0 0 0; s1 2 0; s2 4 0 | s0-s1 0/0; s1-s0 0/0; s0-s0 1/1; s1-s2 1/1; s2-s1 0/0; s2-s1 1/0; >s0 | A machine with output. Arrow label: input / output.
!fig tape | One step: read, write, change state, move.
## Marks people lose
::: watch Check before you hand it in
Induction without the last sentence · no word "assume" in a contradiction · Kruskal without the rejected edges · Dijkstra without the paths · a spanning tree without its total weight · an incidence matrix without edge names · a counterexample that is only described, not written
:::
