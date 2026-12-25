=== lec1 | lectures | Lecture 1 | Propositional logic and its applications | Lecture 1, 55 slides. Rosen 1.1 and 1.2
## Propositions
A **proposition** is a declarative sentence that is either **true** or **false**, not both.

| Proposition | Not a proposition |
|---|---|
| "Paris is the capital of France" (T) | "What time is it?" (a question) |
| "$0+0=2$" (F) | "Answer this question" (a command) |
| "$2+3=5$" (T) | "$x+2=11$" (depends on $x$) |

"This statement is false" is a **paradox**: if it is true it must be false, and if false it must be true. No truth value, so not a proposition.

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

::: idea Why is F → anything true?
"If I win the lottery, I will buy a car." If I never win, I did not break the promise. The implication can only fail when the premise happens and the conclusion does not. This is **vacuous truth**.
:::

::: rule Many ways to say p → q
"if $p$, then $q$" · "$p$ implies $q$" · "$q$ if $p$" · "$q$ when $p$" · "$q$ whenever $p$" · "$q$ follows from $p$" · "$p$ is **sufficient** for $q$" · "$q$ is **necessary** for $p$" · "**$p$ only if $q$**" · "$q$ unless $\neg p$"
:::
::: watch "Only if" is not "if"
"$p$ only if $q$" means $p\to q$. "$p$ if $q$" means $q\to p$. This was a true/false question in the Fall 2026 midterm.
:::
::: tip Necessary and sufficient
**S**ufficient goes on the left of the arrow (the start). **N**ecessary goes on the right (the needed result).
:::

## Converse, inverse, contrapositive
From $p\to q$:

| Name | Form | Equivalent to $p\to q$? |
|---|---|---|
| Converse | $q\to p$ | no |
| Inverse | $\neg p\to\neg q$ | no (it equals the converse) |
| **Contrapositive** | $\neg q\to\neg p$ | **yes** |

::: ex If a student studies hard, then they will pass {Lecture 1}
Write the converse, inverse and contrapositive.
---
1. Converse: if a student passes, then they studied hard.
2. Inverse: if a student does not study hard, then they will not pass.
3. Contrapositive: if a student does not pass, then they did not study hard.
:::

::: rule Two rewrites to memorise
$$p\to q\;\equiv\;\neg p\lor q\;\equiv\;\neg(p\land\neg q)\qquad p\leftrightarrow q\;\equiv\;(p\to q)\land(q\to p)$$
:::

## Truth tables
- $n$ variables give $2^n$ rows.
- Two propositions are **equivalent** if their columns match in every row.
- Precedence: $\neg$, then $\land$, then $\lor$, then $\to$, then $\leftrightarrow$. So $p\lor q\to\neg r$ means $(p\lor q)\to\neg r$.

::: ex Truth table of $p\lor q\to\neg r$ {Lecture 1}
Build it.
---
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

## Application 1: translate English to logic
1. Find the atomic propositions and give each a letter.
2. Find the connectives.

::: ex Translate {Lecture 1}
(a) "If I go to Harry's or to the country, I will not go shopping." (b) "You can access the Internet from campus only if you are a computer science major or you are not a freshman." (c) "The automated reply cannot be sent when the file system is full."
---
1. (a) $p$: Harry's, $q$: country, $r$: shopping. $(p\lor q)\to\neg r$
2. (b) $a$: access, $c$: CS major, $f$: freshman. "Only if": $a\to(c\lor\neg f)$
3. (c) $p$: reply can be sent, $q$: file system is full. $q\to\neg p$
:::

## Application 2: consistent specifications
Specifications are **consistent** if some assignment of truth values makes **all** of them true.

::: ex Are these consistent? {Lecture 1}
"The message is stored in the buffer or it is retransmitted." "The message is not stored in the buffer." "If the message is stored in the buffer, then it is retransmitted."
---
1. $p$: stored, $q$: retransmitted. The list is $p\lor q,\ \neg p,\ p\to q$.
2. $\neg p$ forces $p=F$. Then $p\lor q$ forces $q=T$. Then $p\to q$ is F → T = T.
3. All true with $p=F,q=T$: **consistent**.
4. If we add "the message is not retransmitted" ($\neg q$), nothing works: **inconsistent**.
:::

## Application 3: logic circuits
!fig gates | NOT, AND and OR gates, and the circuit for (p ∧ ¬q) ∨ ¬r.
0 is false, 1 is true. To build a circuit from a formula, build the inside brackets first.

## Application 4: diagnosing faults
- **Knowledge base (KB)**: the rules of the system as implications.
- **Observations**: what we see now.
- **Assumables**: "component X is ok".
- If the KB, the observations and "everything is ok" contradict each other, at least one component is broken.
- A **diagnosis** is a minimal set of broken components that explains the observations.

::: rule How to solve a fault question (Fall 2025 midterm, 6 marks)
1. Name the variables. 2. Write every rule as an implication. 3. List the observations as T or F. 4. Go rule by rule: if the left side is T, the right side must be T. 5. Where a rule gives T but you observe F, one part of its left side must be false: that is the fault. 6. Say what to check first.
:::
The lecture's circuit has two dark lights with both switches up. The method gives seven possible diagnoses: the breaker alone, or one of the pairs (S1, S2), (S1, L2), (S2, S3), (S2, L2), (L1, S3), (L1, L2). The breaker is the only **single** fault that explains everything, so check it first.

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

=== lec2 | lectures | Lecture 2 | Equivalences, normal forms, proofs and induction | Lecture 2, 29 slides. Rosen 1.3, 1.7 and 5.1
## Three kinds of formula
- **Tautology**: always true, like $p\lor\neg p$.
- **Contradiction**: always false, like $p\land\neg p$.
- **Contingency**: sometimes true, sometimes false, like $p$.
- **Satisfiable**: true for at least one assignment. Only a contradiction is not satisfiable.
- $p\equiv q$ (**logically equivalent**) means $p\leftrightarrow q$ is a tautology.

::: rule Laws of logic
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
::: rule Laws with arrows
$$p\to q\equiv\neg p\lor q\qquad p\to q\equiv\neg q\to\neg p\qquad\neg(p\to q)\equiv p\land\neg q$$
$$p\lor q\equiv\neg p\to q\qquad p\land q\equiv\neg(p\to\neg q)$$
$$(p\to q)\land(p\to r)\equiv p\to(q\land r)\qquad(p\to r)\land(q\to r)\equiv(p\lor q)\to r$$
$$(p\to q)\lor(p\to r)\equiv p\to(q\lor r)\qquad(p\to r)\lor(q\to r)\equiv(p\land q)\to r$$
$$p\leftrightarrow q\equiv(p\land q)\lor(\neg p\land\neg q)\qquad\neg(p\leftrightarrow q)\equiv p\leftrightarrow\neg q$$
:::

::: ex Prove an equivalence with laws {Lecture 2}
Show $\neg(p\lor(\neg p\land q))\equiv\neg p\land\neg q$.
---
1. $\neg p\land\neg(\neg p\land q)$ (De Morgan)
2. $\neg p\land(\neg(\neg p)\lor\neg q)$ (De Morgan)
3. $\neg p\land(p\lor\neg q)$ (double negation)
4. $(\neg p\land p)\lor(\neg p\land\neg q)$ (distributive)
5. $F\lor(\neg p\land\neg q)$ (negation)
6. $\neg p\land\neg q$ (identity) ∎
:::
::: ex Prove a tautology with laws {Lecture 2}
Show $(p\land q)\to(p\lor q)$ is a tautology.
---
1. $\neg(p\land q)\lor(p\lor q)$ (arrow to OR)
2. $(\neg p\lor\neg q)\lor(p\lor q)$ (De Morgan)
3. $(\neg p\lor p)\lor(\neg q\lor q)$ (associative, commutative)
4. $T\lor T\equiv T$ ∎
:::

## Normal forms
| | DNF | CNF |
|---|---|---|
| Shape | **OR of ANDs** | **AND of ORs** |
| Example | $(p\land q)\lor(\neg r)$ | $(p\lor r)\land(\neg q\lor r)$ |
| Used in | circuit design | logic proofs, AI theorem proving |
| Get it by | distributing AND | distributing OR |

::: ex DNF and CNF {Lecture 2}
(a) DNF of $(p\lor q)\to\neg r$. (b) CNF of $\neg(p\to q)\lor(r\to p)$.
---
1. (a) $\neg(p\lor q)\lor\neg r\equiv(\neg p\land\neg q)\lor\neg r$
2. (b) Remove arrows: $\neg(\neg p\lor q)\lor(\neg r\lor p)$
3. Push negation in: $(p\land\neg q)\lor(\neg r\lor p)$
4. Distribute OR: $(p\lor\neg r\lor p)\land(\neg q\lor\neg r\lor p)$
5. Clean up: $(p\lor\neg r)\land(\neg q\lor\neg r\lor p)$
:::

## Proof methods
| Method | To prove $p\to q$ | Start by writing |
|---|---|---|
| Direct | go from $p$ to $q$ | "Assume $p$." |
| **Contraposition** | prove $\neg q\to\neg p$ | "Assume $\neg q$." |
| **Contradiction** | assume $p$ and $\neg q$, reach an impossibility | "Suppose, for contradiction, that $p$ and $\neg q$." |
| Counterexample | to **disprove** "for all" | one value where it fails |
| **Induction** | for all $n\ge n_0$ | basis, hypothesis, step |

::: rule Translate the words first
even: $n=2k$ · odd: $n=2k+1$ · divisible by $d$: $n=dk$ · rational: $\frac pq$ with integers $p,q$ and $q\ne0$ · irrational: not rational. ($k$ is an integer.)
:::

::: ex Contradiction {Lecture 2}
Prove: if $3n+2$ is odd, then $n$ is odd.
---
1. Suppose $3n+2$ is odd **and** $n$ is even.
2. $n=2k$, so $3n+2=6k+2=2(3k+1)$: even.
3. This contradicts "$3n+2$ is odd". So $n$ is odd. ∎
:::
::: ex Several statements are equivalent {Lecture 2}
Show these are equivalent for an integer $n$: $p_1$: $n$ is even. $p_2$: $n-1$ is odd. $p_3$: $n^2$ is even.
---
1. Prove a circle: $p_1\to p_2\to p_3\to p_1$.
2. $p_1\to p_2$: $n=2k$, so $n-1=2(k-1)+1$: odd.
3. $p_2\to p_3$: $n-1=2k+1$, so $n=2k+2$ and $n^2=2(2k^2+4k+2)$: even.
4. $p_3\to p_1$ by contraposition: $n$ odd gives $n^2$ odd. ∎
:::
::: ex Counterexample {Lecture 2}
Disprove: every positive integer is the sum of the squares of two integers.
---
1. Try 3. Squares not above 3: 0 and 1.
2. $0+0,\ 0+1,\ 1+1$ never give 3. So **3 is a counterexample**.
:::
::: ex Find the mistake in "1 = 2" {Lecture 2}
$a=b$, so $a^2=ab$, so $a^2-b^2=ab-b^2$, so $(a-b)(a+b)=b(a-b)$, so $a+b=b$, so $2b=b$, so $2=1$.
---
1. The step that divides by $a-b$ is illegal: $a=b$, so $a-b=0$.
:::

## Mathematical induction
!fig domino | Knock down the first one, and show that each one knocks down the next.
::: rule The template (write exactly this in the exam)
1. **Let** $P(n)$ be the statement "...".
2. **Basis step**: show $P(n_0)$ is true: left side = ..., right side = ..., equal.
3. **Inductive hypothesis**: assume $P(k)$ is true for some $k\ge n_0$.
4. **Inductive step**: show $P(k+1)$. Start from the left side, take out the last term, **use the hypothesis**, then do algebra until you reach the right side with $k+1$.
5. **Conclusion**: by mathematical induction, $P(n)$ is true for all $n\ge n_0$.
:::
::: ex A sum {Lecture 2}
Prove $1+2+\dots+n=\dfrac{n(n+1)}2$.
---
1. Basis: $n=1$: $1=\frac{1\cdot2}2$ ✓
2. Hypothesis: $1+\dots+k=\frac{k(k+1)}2$
3. Step: $\frac{k(k+1)}2+(k+1)=\frac{k(k+1)+2(k+1)}2=\frac{(k+1)(k+2)}2$ ✓ ∎
:::
::: ex Inequalities {Lecture 2}
(a) $n<2^n$ for all $n\ge1$. (b) $2^n<n!$ for all $n\ge4$.
---
1. (a) Basis: $1<2$ ✓. Step: $k+1<2^k+1\le2^k+2^k=2^{k+1}$ ✓
2. (b) Basis: $2^4=16<24=4!$ ✓
3. Step: $2^{k+1}=2\cdot2^k<2\cdot k!<(k+1)\,k!=(k+1)!$ because $2<k+1$ ✓ ∎
:::
::: ex Divisibility {Lecture 2}
Prove $3$ divides $n^3-n$ for every positive integer $n$.
---
1. Basis: $1^3-1=0$, divisible by 3 ✓
2. Hypothesis: 3 divides $k^3-k$.
3. Step: $(k+1)^3-(k+1)=(k^3-k)+3(k^2+k)$
4. First part by the hypothesis, second part is a multiple of 3 ✓ ∎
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
- A **set** is an **unordered** collection of objects. Repeats do not count: $\{1,3,5\}=\{3,5,1,5\}$.
- $a\in A$: $a$ is an element. $a\notin A$: it is not.
- **Roster**: $\{a,b,c\}$. **Set-builder**: $\{x\mid x\text{ is odd and }x<10\}$.
- $\mathbb N=\{0,1,2,\dots\}$, $\mathbb Z$ integers, $\mathbb Z^+$ positive integers, $\mathbb Q$ rationals, $\mathbb R$ reals, $\mathbb C$ complex.
- Intervals: $[a,b]$ includes both ends, $(a,b)$ includes neither.
- **Universal set** $U$: everything under discussion. **Empty set** $\varnothing=\{\}$.

::: watch ∅ is not {∅}
$\varnothing$ has 0 elements. $\{\varnothing\}$ is a box with one thing in it: the empty set. So $|\varnothing|=0$ and $|\{\varnothing\}|=1$.
:::

## Subsets, cardinality, power sets
| Idea | Meaning |
|---|---|
| $A\subseteq B$ | every element of $A$ is in $B$ |
| $A\subset B$ | proper: $A\subseteq B$ and $A\ne B$ |
| $A=B$ | $A\subseteq B$ and $B\subseteq A$ |
| $\varnothing\subseteq S$ | true for **every** set $S$ |

::: rule Counting
$|A|$ = number of distinct elements · $|\mathcal P(A)|=2^{|A|}$ · $|A\times B|=|A|\cdot|B|$ · $|A\cup B|=|A|+|B|-|A\cap B|$ · relations from $A$ to $B$: $2^{|A||B|}$ · relations on $A$ with $n$ elements: $2^{n^2}$
:::
**Power set**: the set of all subsets. $\mathcal P(\{a,b\})=\{\varnothing,\{a\},\{b\},\{a,b\}\}$.
**Cartesian product**: all ordered pairs. $\{a,b\}\times\{1,2\}=\{(a,1),(a,2),(b,1),(b,2)\}$. Order matters, so usually $A\times B\ne B\times A$.

## Set operations
!fig venn | Union, intersection, difference, complement and symmetric difference.
| Operation | Definition | Logic partner |
|---|---|---|
| $A\cup B$ | in $A$ **or** in $B$ | $\lor$ |
| $A\cap B$ | in $A$ **and** in $B$ | $\land$ |
| $\overline A$ | in $U$, **not** in $A$ | $\neg$ |
| $A-B=A\cap\overline B$ | in $A$ but not in $B$ | $p\land\neg q$ |
| $A\oplus B=(A-B)\cup(B-A)$ | in exactly one | $\oplus$ |

Two sets are **disjoint** if $A\cap B=\varnothing$.

::: ex All operations at once {Lecture 3}
$U=\{0,\dots,10\}$, $A=\{1,2,3,4,5\}$, $B=\{4,5,6,7,8\}$. Find $A\cup B,\ A\cap B,\ \overline A,\ \overline B,\ A-B,\ B-A,\ A\oplus B$.
---
1. $A\cup B=\{1,\dots,8\}$, $A\cap B=\{4,5\}$
2. $\overline A=\{0,6,7,8,9,10\}$, $\overline B=\{0,1,2,3,9,10\}$
3. $A-B=\{1,2,3\}$, $B-A=\{6,7,8\}$
4. $A\oplus B=\{1,2,3,6,7,8\}$
:::

::: rule Set identities (same as the laws of logic)
Identity $A\cup\varnothing=A,\ A\cap U=A$ · Domination $A\cup U=U,\ A\cap\varnothing=\varnothing$ · Idempotent $A\cup A=A,\ A\cap A=A$ · Complementation $\overline{\overline A}=A$ · Distributive $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$ and $A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$ · **De Morgan** $\overline{A\cup B}=\overline A\cap\overline B,\ \overline{A\cap B}=\overline A\cup\overline B$ · Absorption $A\cup(A\cap B)=A,\ A\cap(A\cup B)=A$ · Complement $A\cup\overline A=U,\ A\cap\overline A=\varnothing$
:::
**Three ways to prove an identity**: show each side is a subset of the other, use set-builder with logic laws, or make a **membership table** (like a truth table, 1 = in the set, 0 = not in it).

::: ex Membership table {Lecture 3}
Show $A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$.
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

The two bold columns are the same, so the identity holds.
:::
**Generalised**: for $A_i=\{i,i+1,i+2,\dots\}$: $\bigcup_{i=1}^nA_i=\{1,2,3,\dots\}$ and $\bigcap_{i=1}^nA_i=\{n,n+1,\dots\}=A_n$.

## Sequences and recurrences
A **sequence** is an ordered list, $a_n$ is one term. A **recurrence relation** gives $a_n$ from earlier terms, and **initial conditions** give the start.

::: ex Compute terms {Lecture 3}
(a) $a_n=a_{n-1}+3,\ a_0=2$. (b) $a_n=a_{n-1}-a_{n-2},\ a_0=3,a_1=5$. (c) Fibonacci $f_n=f_{n-1}+f_{n-2},\ f_0=0,f_1=1$.
---
1. (a) $a_1=5,\ a_2=8,\ a_3=11$
2. (b) $a_2=5-3=2,\ a_3=2-5=-3$
3. (c) $f_2=1,\ f_3=2,\ f_4=3,\ f_5=5,\ f_6=8$
:::
::: rule Useful sums
$$\sum_{k=0}^n ar^k=\frac{ar^{n+1}-a}{r-1}\ (r\ne1)\qquad\sum_{k=1}^nk=\frac{n(n+1)}2$$
$$\sum_{k=1}^nk^2=\frac{n(n+1)(2n+1)}6\qquad\sum_{k=1}^nk^3=\frac{n^2(n+1)^2}4$$
:::
A **string** is a finite sequence of characters. The empty string is $\lambda$. "abcde" has length 5.

## Relations
A **binary relation** from $A$ to $B$ is any subset of $A\times B$. A relation **on** $A$ is a subset of $A\times A$. Functions are special relations: each input has exactly one output.

Example on $\{1,2,3,4\}$ with "$a$ divides $b$": $(1,1),(1,2),(1,3),(1,4)$, $(2,2),(2,4),(3,3),(4,4)$.

::: rule Two properties to test
**Reflexive**: $(a,a)\in R$ for **every** $a\in A$. One missing pair and it fails.
**Symmetric**: whenever $(a,b)\in R$, also $(b,a)\in R$.
(**Transitive**, used in the exams: $(a,b)$ and $(b,c)$ in $R$ give $(a,c)\in R$.)
:::
| Relation on the integers | Reflexive | Symmetric |
|---|---|---|
| $a\le b$ | yes | no ($3\le4$ but $4\not\le3$) |
| $a>b$ | no | no |
| $a=b$ | yes | yes |
| $a=b$ or $a=-b$ | yes | yes |
| $a=b+1$ | no | no |
| $a+b\le3$ | no ($4+4>3$) | yes |

The **empty relation** on a non-empty set is symmetric and transitive (nothing breaks the rule), but **not reflexive**.

Relations are sets, so you can combine them with $\cup,\cap,-$. For $R_1=\{(1,1),(2,2),(3,3)\}$ and $R_2=\{(1,1),(1,2),(1,3),(1,4)\}$: $R_1\cap R_2=\{(1,1)\}$, $R_1-R_2=\{(2,2),(3,3)\}$, $R_2-R_1=\{(1,2),(1,3),(1,4)\}$.

::: ex End-of-lecture practice {Lecture 3}
1) Prove or disprove: (a) $A\cap(B-A)=A$. (b) $A\cup(B-A)=A\cup B$. (c) $A-B=B-A$. (d) $A\cup B=A\cap B$. 2) Does a sequence starting $-2,1,-1,-2$ satisfy $a_n=2a_{n-1}+a_{n-2}-1$?
---
1. (a) False. $B-A$ has nothing from $A$, so the intersection is $\varnothing$.
2. (b) **True**. $A\cup(B\cap\overline A)=(A\cup B)\cap(A\cup\overline A)=(A\cup B)\cap U=A\cup B$.
3. (c) False: $A=\{1\},B=\{2\}$ gives $\{1\}\ne\{2\}$. (d) False: the same sets give $\{1,2\}\ne\varnothing$.
4. 2) $a_2=2(1)+(-2)-1=-1$ ✓ and $a_3=2(-1)+1-1=-2$ ✓: **yes**.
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

!graph | a 0 0; b 2 0; c 0 1.3; d 2 1.3 | a-b; a-c; a-d; b-d; c-d | A simple graph with 4 vertices and 5 edges.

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

## Degree
- **Adjacent** vertices share an edge. The edge is **incident** with both.
- $N(v)$ is the neighbourhood of $v$.
- $\deg(v)$ = number of edge ends at $v$. **A loop counts twice.**
- Degree 0: isolated. Degree 1: pendant.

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

**Sparse** graph: far fewer edges than the maximum $\frac{n(n-1)}2$ (undirected) or $n(n-1)$ (directed).

## Bipartite graphs
$V$ splits into two sets, and every edge goes **between** them, never inside.
::: rule Two-colour test
Colour a vertex red, its neighbours blue, their neighbours red, and so on. If two neighbours get the same colour: **not bipartite**. A graph is bipartite exactly when it has **no odd cycle** (a triangle kills it at once). Every tree is bipartite.
:::

## New graphs from old
**Subgraph**: keep some vertices and edges. **Union** $G_1\cup G_2$: all vertices and all edges of both.

## Representing a graph
!graph | a 0 0; b 2 0; c 2 1.5; d 0 1.5 | a-b; a-b; a-b; a-d; a-d; b-d; b-c; c-d; c-d; c-c | The lecture's pseudograph with loops and multiple edges.
**Adjacency list**: for each vertex write its neighbours. Best for sparse graphs.
**Adjacency matrix**: entry $(i,j)$ = number of edges from $v_i$ to $v_j$. For the graph above, order $a,b,c,d$:
$$\begin{bmatrix}0&3&0&2\\3&0&1&1\\0&1&1&2\\2&1&2&0\end{bmatrix}$$
**Incidence matrix**: one row per vertex, one **column per edge**, 1 if the edge touches the vertex.
::: rule Quick checks
- Undirected: the adjacency matrix is **symmetric**. Simple: its diagonal is 0.
- A loop is **1** on the diagonal.
- Directed: row = from, column = to. Row sum = out-degree, column sum = in-degree.
- Incidence matrix: every column has two 1s, or one 1 for a loop. **Label the edges on the drawing first.**
:::

## Isomorphism
Two graphs are **isomorphic** if you can rename the vertices of one to get exactly the other: a one-to-one, onto function $f$ where $a,b$ are adjacent exactly when $f(a),f(b)$ are.
::: rule How to answer the isomorphism question
1. Same number of vertices? 2. Same number of edges? 3. Same **degree sequence**? 4. Same number of triangles and short cycles? 5. Do the special vertices (odd one out in degree) have the same kind of neighbours?
Any "no": **not isomorphic**, and say which one. All "yes": write a mapping $f$ and **check every edge**.
:::
::: watch Same degrees is not enough
Matching degree sequences do not prove isomorphism. You need the mapping. See the Fall 2025 midterm on the past exams page, where this matters.
:::
::: ex Build the mapping {Lecture 4}
$G$: a 4-cycle $u_1u_2u_4u_3$. $H$ is drawn with $v_1v_4,\ v_1v_3,\ v_2v_3,\ v_2v_4$. Show they are isomorphic.
---
1. Both have 4 vertices, 4 edges, all degrees 2.
2. $f(u_1)=v_1,\ f(u_2)=v_4,\ f(u_3)=v_3,\ f(u_4)=v_2$
3. Edges: $u_1u_2\to v_1v_4$ ✓, $u_1u_3\to v_1v_3$ ✓, $u_2u_4\to v_4v_2$ ✓, $u_3u_4\to v_3v_2$ ✓
:::
**Uses**: checking that a chip layout matches its schematic, comparing chemical molecules, spotting copied programs.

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

!graph | a 0 0; b 1.6 0; c 3.2 0; d 0 1.3; e 1.6 1.3; f 3.2 1.3 | a-b; a-d; a-e; b-e; b-c; b-f; c-d; c-f; d-e; e-f | The lecture's graph.
| List | Verdict |
|---|---|
| a, d, c, f, e | simple path, length 4 |
| d, e, c, a | not a path: no edge e–c |
| b, c, f, e, b | circuit, length 4 |
| a, b, e, d, a, b | path of length 5, **not simple** (edge a–b twice) |

## Connectedness
- **Undirected**: connected if there is a path between **every** pair.
- **Directed, strongly connected**: for every pair, a path **both ways**.
- **Directed, weakly connected**: connected once you ignore the arrows.
- Strong implies weak, not the other way.

::: tip Fast test for "strongly connected"
Look for a vertex with in-degree 0 or out-degree 0. If there is one, the graph is **not** strongly connected. Otherwise try to find one closed walk through all vertices.
:::

## Counting paths with the matrix
::: rule Number of paths of length r
The number of paths of length $r$ from $v_i$ to $v_j$ is the $(i,j)$ entry of $A^r$.
:::
::: ex Paths of length 2 {Lecture 5}
$G$ has edges ab, ac, bd, cd. How many paths of length 2 from $a$ to $d$?
---
1. $A=\begin{bmatrix}0&1&1&0\\1&0&0&1\\1&0&0&1\\0&1&1&0\end{bmatrix}$, $\quad A^2=\begin{bmatrix}2&0&0&2\\0&2&2&0\\0&2&2&0\\2&0&0&2\end{bmatrix}$
2. Entry (1, 4) is **2**: the paths a, b, d and a, c, d.
:::

## Trees
A **tree** is a **connected** undirected graph with **no simple circuits**. Equivalent: there is exactly one simple path between any two vertices.
**Rooted tree**: pick one vertex as the **root** and direct every edge away from it. A different root gives a different rooted tree.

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

- **$m$-ary tree**: every internal vertex has **at most** $m$ children. **Full**: **exactly** $m$. Binary: $m=2$, with a left child and a right child.
- **Ordered** tree: the children have an order, left to right.
- **Balanced** tree of height $h$: all leaves are at level $h$ or $h-1$.

::: rule Tree formulas
A tree with $n$ vertices has $n-1$ edges.
Full $m$-ary tree with $n$ vertices, $i$ internal, $l$ leaves:
$$n=mi+1\qquad l=(m-1)i+1\qquad n=i+l$$
$$i=\frac{n-1}m=\frac{l-1}{m-1}\qquad l=\frac{(m-1)n+1}m\qquad n=\frac{ml-1}{m-1}$$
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
A **spanning tree** of a connected graph $G$ is a subgraph that is a **tree** and contains **every vertex** of $G$. It has exactly $n-1$ edges.
- A graph is connected if and only if it has a spanning tree.
- Add any edge to it: exactly one cycle appears. Remove any edge: it falls apart.
- To find one: keep deleting an edge of a cycle until no cycle is left.
- $K_n$ with labelled vertices has $n^{n-2}$ spanning trees (Cayley).

A **minimum spanning tree (MST)** is the spanning tree with the smallest total weight. Uses: cable networks, clustering, approximation algorithms.

!graph w | A 2 0; B 1.4 1.2; C 2.2 2; D 3.6 2.2; E 1.8 3.4 | A-B 4; A-D 3; A-E 6 l; B-C 5; B-D 2; B-E 4; C-D 1; C-E 8; D-E 7 | The lecture's example.

## Kruskal: cheapest edge anywhere
::: rule Kruskal
1. **Sort** all edges from smallest to largest.
2. Take the next edge if it makes **no cycle**, else skip it.
3. Stop when you have **$n-1$ edges**.
:::
::: ex Kruskal on the lecture graph {Lecture 6}
Edges: AB 4, AD 3, AE 6, BC 5, BD 2, BE 4, CD 1, CE 8, DE 7.
---
| Sorted edge | Take? | Reason | Weight |
|---|---|---|---|
| CD 1 | yes | no cycle | 1 |
| BD 2 | yes | no cycle | 2 |
| AD 3 | yes | no cycle | 3 |
| AB 4 | no | cycle A–B–D | |
| BE 4 | yes | no cycle | 4 |
| BC 5, AE 6, DE 7, CE 8 | no | tree is complete (4 edges) | |

MST = {CD, BD, AD, BE}, total $1+2+3+4=\mathbf{10}$
:::

## Prim: grow one tree
::: rule Prim
1. Start at any vertex (the exam names it).
2. List all edges from the **tree** to a vertex **outside**. Take the **cheapest**.
3. Repeat until all vertices are in.
:::
::: ex Prim from A on the same graph {Lecture 6}
Fill the table.
---
| Iteration | Tree vertices | Candidate edges | Picked |
|---|---|---|---|
| 0 | {A} | AD 3, AB 4, AE 6 | **AD 3** |
| 1 | {A, D} | AB 4, AE 6, DE 7, **DC 1**, BD 2 | **DC 1** |
| 2 | {A, D, C} | AB 4, AE 6, BD 2, BC 5, CE 8, DE 7 | **BD 2** |
| 3 | {A, D, C, B} | AE 6, BE 4, CE 8, DE 7 | **BE 4** |
| 4 | {A, D, C, B, E} | done, 4 edges | total **10** |
:::
| | Kruskal | Prim |
|---|---|---|
| Thinks about | edges: "cheapest edge anywhere without a cycle" | vertices: "cheapest way to grow my tree" |
| Better for | **sparse** graphs | **dense** graphs |
| In between steps | may be several pieces | always one tree |

Both are **greedy** and both reach the same minimum weight.

## Shortest paths
Find the path with the smallest **sum of weights**. Types: single-source (from A to everyone), single-destination, all-pairs.

::: watch MST is not shortest paths
An MST minimises the **total** of the tree. Dijkstra minimises each path **from the source**. The two trees can be different.
:::

## Dijkstra
::: rule Dijkstra
1. Distance 0 for the source, ∞ for the rest. All unvisited.
2. From the current vertex, for each **unvisited** neighbour: new = current + edge. Keep it **if smaller**.
3. Mark the current vertex **visited** (final).
4. Go to the unvisited vertex with the **smallest** distance. Repeat.

Works only with **non-negative** weights. Cost $O(V^2)$, or $O(E\log V)$ with a heap.
:::
!graph w | A 2 0; B 1 1.1; C 3 1.6; D 1 2.7; E 2.4 3.6 | A-B 4; A-C 2; B-C 1; B-D 5; C-D 3; C-E 2; D-E 2 | Dijkstra's example from the lecture.
::: ex Dijkstra from A {Lecture 6}
Edges: AB 4, AC 2, BC 1, BD 5, CD 3, CE 2, DE 2.
---
| Vertex | Start | after A | after C | after B | after E |
|---|---|---|---|---|---|
| A | **0 ✓** | 0 | 0 | 0 | 0 |
| B | ∞ | 4 | **3 ✓** | 3 | 3 |
| C | ∞ | **2 ✓** | 2 | 2 | 2 |
| D | ∞ | ∞ | 5 | 5 | **5 ✓** |
| E | ∞ | ∞ | 4 | **4 ✓** | 4 |

Paths: B: A→C→B = 3. C: A→C = 2. D: A→C→D = 5. E: A→C→E = 4. Visiting order: A, C, B, E, D.
:::

## Bellman-Ford
Handles **negative** weights and **detects negative cycles**. Cost $O(VE)$.
1. Distance 0 for the source, ∞ for the rest.
2. Repeat $V-1$ times: for **every** edge $(u,v)$ of weight $w$, if $d[u]+w<d[v]$ then $d[v]=d[u]+w$.
3. One more round: if anything still improves, there is a **negative cycle**.

**Uses**: GPS (Dijkstra, and A* which adds a heuristic), routers (OSPF uses Dijkstra).

**Greedy against learning** (the lecture's challenge topic): a greedy algorithm takes the best step **now** and never looks back. Reinforcement learning learns from rewards which step is best **in the long run** (Q-learning keeps a table of values, deep Q-learning uses a neural network for it).

::: ex End-of-lecture practice {Lecture 6}
Graph 1: AB 4, AC 2, BC 1, CD 5, CE 3, DE 2. Graph 2: AB 3, AC 6, AD 2, BD 7, CD 5. For each: the MST and the shortest distances from A.
---
1. Graph 1: Kruskal takes BC 1, AC 2, DE 2, CE 3: weight **8**.
2. Dijkstra: C 2, B 3 (via C), E 5 (via C), D 7 (A→C→D or A→C→E→D).
3. Graph 2: Kruskal takes AD 2, AB 3, CD 5: weight **10**.
4. Dijkstra: D 2, B 3, C **6** (direct, because via D it is 7).
5. Look: C joins the MST through D, but its shortest path is the direct edge.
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
## Formal languages
A **formal language** is a set of strings over an alphabet: all valid C++ programs, all valid e-mail addresses, all strings with equal numbers of a's and b's. Used in compilers, input validation, search and spell checking.
- **Syntax**: the rules of structure. `if x > 5) return` breaks syntax.
- **Semantics**: the meaning. $x=4\div0$ has good syntax and no meaning.

## Finite-state machine with output
It has a finite set of **states**, a **start state**, inputs, a **transition function** $f$ (next state) and an **output function** $g$.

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
::: ex Run 01110 {Lecture 7, exercise 1(a) and 3(a)}
Use the machine above.
---
| Step | State | Input | Next | Output |
|---|---|---|---|---|
| 1 | $s_0$ | 0 | $s_1$ | 0 |
| 2 | $s_1$ | 1 | $s_2$ | 1 |
| 3 | $s_2$ | 1 | $s_1$ | 0 |
| 4 | $s_1$ | 1 | $s_2$ | 1 |
| 5 | $s_2$ | 0 | $s_1$ | 0 |

Output: **01010**
:::
::: ex Diagram to table {Lecture 7, exercise 2(a)}
Arrows: $s_0\xrightarrow{0,1}s_1$, $s_0\xrightarrow{1,0}s_2$, $s_1\xrightarrow{0,1}s_0$, $s_1\xrightarrow{1,0}s_3$, $s_2\xrightarrow{0,0}s_3$, $s_2\xrightarrow{1,0}s_0$, $s_3\xrightarrow{0,1}s_1$, $s_3\xrightarrow{1,1}s_2$. Write the table and run 10001.
---
| State | $f$: 0 | $f$: 1 | $g$: 0 | $g$: 1 |
|---|---|---|---|---|
| $s_0$ | $s_1$ | $s_2$ | 1 | 0 |
| $s_1$ | $s_0$ | $s_3$ | 1 | 0 |
| $s_2$ | $s_3$ | $s_0$ | 0 | 0 |
| $s_3$ | $s_1$ | $s_2$ | 1 | 1 |

Run: $s_0\to s_2\to s_3\to s_1\to s_0\to s_2$. Output: **00110**
:::
::: ex Practice: exercise 2(b) {Lecture 7}
Arrows: $s_0\xrightarrow{0,0}s_1$, $s_0\xrightarrow{1,1}s_2$, $s_1\xrightarrow{0,0}s_2$, $s_1\xrightarrow{1,0}s_1$, $s_2\xrightarrow{0,1}s_2$, $s_2\xrightarrow{1,0}s_0$. Table, and output for 10001?
---
| State | $f$: 0 | $f$: 1 | $g$: 0 | $g$: 1 |
|---|---|---|---|---|
| $s_0$ | $s_1$ | $s_2$ | 0 | 1 |
| $s_1$ | $s_2$ | $s_1$ | 0 | 0 |
| $s_2$ | $s_2$ | $s_0$ | 1 | 0 |

Run: $s_0\to s_2\to s_2\to s_2\to s_2\to s_0$. Output: **11110**
:::
**Where they are used**: network protocols (waiting, connected, transfer, closing), signal decoders, compilers splitting code into tokens, mobile **handover** between towers.

## Finite automaton without output: a recogniser
It has **accepting states** (double circle). A string is **accepted** if the machine ends in one.

!graph state acc=4 | 1 0 0.8; 2 1.9 0.8; 3 3.8 0; 4 5.7 0.8 | 1-1 digit; 1-2 letter; 2-2 letter; 2-3 digit; 3-3 a/1; 3-4 3rd+; 2-4 digit, 3rd+; 4-4 any; >1 | Password checker: starts with a letter, has a digit, at least 3 characters. (State 3: "seen a digit".)
| Input | Path | Result |
|---|---|---|
| a1b | 1 → 2 → 3 → 4 | valid |
| ab | 1 → 2 → 2 | invalid: no digit, too short |
| 1ab | stays in 1 at the first character | invalid: does not start with a letter |

## Turing machines
**Parts**: a control unit with states, an **infinite tape** of cells, and a **read/write head** that moves left or right.
::: rule The five-tuple
$$(\text{state},\ \text{symbol read},\ \text{next state},\ \text{symbol written},\ \text{direction})$$
$(s_0,1,s_1,0,R)$: in $s_0$ reading 1, go to $s_1$, write 0, move right. **The machine halts when no rule fits** the current state and symbol. It starts in $s_0$ on the leftmost non-blank cell.
:::
!fig tape | One step: read, write, change state, move.
::: ex Run a Turing machine {Lecture 7}
Rules: $(s_0,0,s_0,0,R)$, $(s_0,1,s_1,1,R)$, $(s_0,B,s_3,B,R)$, $(s_1,0,s_0,0,R)$, $(s_1,1,s_2,0,L)$, $(s_1,B,s_3,B,R)$, $(s_2,1,s_3,0,R)$. Tape: 0 1 0 1 1 0.
---
| Step | State | Reads | Writes | Next | Move | Tape after |
|---|---|---|---|---|---|---|
| 1 | $s_0$ | 0 | 0 | $s_0$ | R | 0 1 0 1 1 0 |
| 2 | $s_0$ | 1 | 1 | $s_1$ | R | 0 1 0 1 1 0 |
| 3 | $s_1$ | 0 | 0 | $s_0$ | R | 0 1 0 1 1 0 |
| 4 | $s_0$ | 1 | 1 | $s_1$ | R | 0 1 0 1 1 0 |
| 5 | $s_1$ | 1 | 0 | $s_2$ | L | 0 1 0 1 **0** 0 |
| 6 | $s_2$ | 1 | 0 | $s_3$ | R | 0 1 0 **0** 0 0 |

No rule for $s_3$: halt. Final tape: **0 1 0 0 0 0**. It finds the first pair 11 and changes it to 00.
:::
::: ex Four tapes {Lecture 7, exercise 1}
Rules: $(s_0,0,s_1,1,R)$, $(s_0,1,s_1,0,R)$, $(s_0,B,s_1,0,R)$, $(s_1,0,s_2,1,L)$, $(s_1,1,s_1,0,R)$, $(s_1,B,s_2,0,L)$. Tapes: (a) 0011, (b) 101, (c) 11B01, (d) all blank.
---
1. (a) $s_0$ reads 0: writes 1, R. $s_1$ reads 0: writes 1, L. $s_2$ halts. Tape **1111**
2. (b) $s_0$ reads 1: writes 0, R. $s_1$ reads 0: writes 1, L. Halt. Tape **011**
3. (c) $s_0$ reads 1: 0, R. $s_1$ reads 1: 0, R. $s_1$ reads B: 0, L. Halt. Tape **00001**
4. (d) $s_0$ reads B: 0, R. $s_1$ reads B: 0, L. Halt. Tape **00**
:::

## Adding two numbers with a Turing machine
**Unary** ($2=11$, $1=1$, separator 0): input 1101. $s_0$ walks right over 1s, changes the 0 into a 1, then $s_1$ walks to the blank and accepts. The tape 1111 needs one 1 removed to mean 3, which is the limitation the lecture asks about.
**Binary**: the carry is remembered in the **state**, not on the tape.

## FSM against Turing machine
| | FSM | Turing machine |
|---|---|---|
| Memory | only the current state | unlimited tape |
| Input | read once, left to right | read **and write**, both directions |
| Can add two numbers of any length? | no | yes |
| Can recognise $a^nb^n$? | no | yes |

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
(a) proposition, **T** · (b) proposition, **F** (it is Tallahassee) · (c) proposition, **T** · (d) proposition, **F** · (e) not a proposition (needs $x$) · (f) not a proposition (a command)
:::
::: q 2. Negate each sentence
(a) Linda is younger than Sanjay. (b) Mei makes more money than Isabella. (c) Moshe is taller than Monica. (d) Abby is richer than Ricardo.
---
Put "not" in front of the fact: (a) Linda is **not** younger than Sanjay. (b) Mei does **not** make more money than Isabella. (c) Moshe is **not** taller than Monica. (d) Abby is **not** richer than Ricardo.
Careful: "Linda is older" is wrong, they could be the same age.
:::
::: q 3. Three smartphones
A: 256 MB RAM, 32 GB ROM, 8 MP. B: 288, 64, 4. C: 128, 32, 5. True or false? (a) B has the most RAM. (b) C has more ROM or a higher resolution camera than B. (c) B has more RAM, more ROM and a higher resolution camera than A. (d) If B has more RAM and more ROM than C, then it also has a higher resolution camera. (e) A has more RAM than B if and only if B has more RAM than A.
---
(a) **T** · (b) $F\lor T=$ **T** · (c) $T\land T\land F=$ **F** · (d) $(T\land T)\to F=$ **F** · (e) $F\leftrightarrow T=$ **F**
:::
::: q 4 and 5. From symbols to English
$p$: I bought a ticket this week, $q$: I won the jackpot. Say $\neg p$, $p\lor q$, $p\to q$, $p\land q$, $p\leftrightarrow q$, $\neg p\to\neg q$, $\neg p\land\neg q$, $\neg p\lor(p\land q)$.
---
1. I did not buy a ticket this week.
2. I bought a ticket this week **or** I won the jackpot.
3. **If** I bought a ticket this week, **then** I won the jackpot.
4. I bought a ticket this week **and** I won the jackpot.
5. I bought a ticket this week **if and only if** I won the jackpot.
6. If I did not buy a ticket this week, then I did not win the jackpot.
7. I did not buy a ticket this week and I did not win the jackpot.
8. I did not buy a ticket this week, or I bought one and won.

Question 5 is the same drill with "the election is decided" and "the votes have been counted". For example $\neg q\lor(\neg p\land q)$: the votes have not been counted, or the election is not decided and the votes have been counted.
:::
::: q 6. From English to symbols
$p$: it is below freezing, $q$: it is snowing. (a) below freezing and snowing (b) below freezing but not snowing (c) not below freezing and not snowing (d) snowing or below freezing or both (e) if below freezing then also snowing (f) either below freezing or snowing, but not snowing if below freezing (g) below freezing is necessary and sufficient for snow
---
(a) $p\land q$ · (b) $p\land\neg q$ · (c) $\neg p\land\neg q$ · (d) $p\lor q$ · (e) $p\to q$ · (f) $(p\lor q)\land(p\to\neg q)$ · (g) $p\leftrightarrow q$
"But" means **and**.
:::
::: q 7 and 8. True or false arrows
7: (a) $2+2=4\leftrightarrow1+1=2$ (b) $1+1=2\leftrightarrow2+3=4$ (c) $1+1=3\leftrightarrow$ monkeys fly (d) $0>1\leftrightarrow2>1$. 8: (a) $1+1=2\to2+2=5$ (b) $1+1=3\to2+2=4$ (c) $1+1=3\to2+2=5$ (d) monkeys fly $\to1+1=3$
---
7: (a) T↔T = **T** · (b) T↔F = **F** · (c) F↔F = **T** · (d) F↔T = **F**
8: (a) T→F = **F** · (b) F→T = **T** · (c) F→F = **T** · (d) F→F = **T**
:::
::: q 9. Converse, contrapositive, inverse
(a) If it snows today, I will ski tomorrow. (b) I come to class whenever there is going to be a quiz. (c) A positive integer is a prime only if it has no divisors other than 1 and itself.
---
First write each as $p\to q$. "**$q$ whenever $p$**" is $p\to q$. "**$p$ only if $q$**" is $p\to q$.
1. (a) Converse: if I ski tomorrow, then it snowed today. Contrapositive: if I do not ski tomorrow, then it did not snow today. Inverse: if it does not snow today, I will not ski tomorrow.
2. (b) $p$ = quiz, $q$ = I come. Converse: if I come to class, there is a quiz. Contrapositive: if I do not come, there is no quiz. Inverse: if there is no quiz, I do not come.
3. (c) Converse: if a positive integer has no divisors other than 1 and itself, then it is prime. Contrapositive: if it has other divisors, then it is not prime. Inverse: if it is not prime, then it has other divisors.
:::
::: watch Slip in the model answer
For 9(c) the model answer uses "if and only if". Converse, inverse and contrapositive are plain "if, then" statements.
:::
::: q 10. How many rows?
(a) $p\to\neg p$ (b) $(p\lor\neg r)\land(q\lor\neg s)$ (c) $q\lor p\lor\neg s\lor\neg r\lor\neg t\lor u$ (d) $(p\land r\land t)\leftrightarrow(q\land t)$
---
Count **different** letters: (a) $2^1=2$ · (b) $2^4=16$ · (c) $2^6=64$ · (d) $2^4=16$
:::
::: q 11. Truth tables
(a) $(p\lor q)\to(p\oplus q)$ (b) $(p\oplus q)\to(p\land q)$ (c) $(p\lor q)\oplus(p\land q)$ (d) $(p\leftrightarrow q)\oplus(\neg p\leftrightarrow q)$ (e) $(p\leftrightarrow q)\oplus(\neg p\leftrightarrow\neg r)$ (f) $(p\oplus q)\to(p\oplus\neg q)$
---
| $p$ | $q$ | (a) | (b) | (c) | (d) | (f) |
|---|---|---|---|---|---|---|
| T | T | F | T | F | T | T |
| T | F | T | F | T | T | F |
| F | T | T | F | T | T | F |
| F | F | T | T | F | T | T |

(e) has three letters. $\neg p\leftrightarrow\neg r$ is the same as $p\leftrightarrow r$, so the result is **T exactly when $q$ and $r$ differ**: rows TTT F, TTF T, TFT T, TFF F, FTT F, FTF T, FFT T, FFF F.
(e) and (f) are not solved in the model answer.
:::
## 1.2 Applications
::: q 1. Translate long "only if" sentences
(a) You can graduate ($g$) only if you completed your major requirements ($r$), do not owe money ($m$) and have no overdue book ($b$). (b) You can upgrade ($u$) only if you have a 32-bit processor at 1 GHz with 1 GB RAM and 16 GB disk, or a 64-bit processor at 2 GHz with 2 GB RAM and 32 GB disk.
---
(a) $g\to(r\land\neg m\land\neg b)$
(b) $u\to\big((b_{32}\land g_1\land r_1\land h_{16})\lor(b_{64}\land g_2\land r_2\land h_{32})\big)$
:::
::: q 2. System specifications
$p$: valid password, $q$: access granted, $r$: subscription paid. (a) Paid, but no valid password. (b) Access is granted whenever the user has paid and enters a valid password. (c) Access is denied if the user has not paid.
---
(a) $r\land\neg p$ · (b) $(r\land p)\to q$ · (c) $\neg r\to\neg q$
:::
::: q 3. Are the router specifications consistent?
The router sends packets to the edge only if it supports the new address space. For that support, the latest software must be installed. The router can send packets if the latest software is installed. The router does not support the new address space.
---
1. $s$ sends, $n$ supports, $l$ latest software: $s\to n,\ n\to l,\ l\to s,\ \neg n$
2. $\neg n$ gives $n=F$. Then $s\to n$ gives $s=F$. Then $l\to s$ gives $l=F$.
3. Check $n\to l$: F→F = T. All four are true: **consistent**.
:::
::: q 4 and 5. Logic circuits
4: Find the output of (a) $p$ AND ($q$ OR NOT $r$), then NOT. (b) (NOT $p$ AND NOT $q$) OR ($p$ AND $r$). 5: Build a circuit for $(p\land\neg r)\lor(\neg q\land r)$.
---
| $p$ | $q$ | $r$ | (a) $\neg(p\land(q\lor\neg r))$ | (b) $(\neg p\land\neg q)\lor(p\land r)$ |
|---|---|---|---|---|
| T | T | T | F | T |
| T | T | F | F | F |
| T | F | T | T | T |
| T | F | F | F | F |
| F | T | T | T | F |
| F | T | F | T | F |
| F | F | T | T | T |
| F | F | F | T | T |

5: two inverters (on $r$ and on $q$), two AND gates ($p$ with $\neg r$, and $\neg q$ with $r$), then one OR gate that joins them.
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

::: q Problem 1 in full: the model for the exam
Rules: breaker on → wire W3 has power. S1 up and S2 up → W1 has power. W1 power and S3 up → bulb B1 has power. B1 power and B1 ok → B1 lit. W3 power and B2 ok → B2 lit. Observed: breaker on, all switches up, both bulbs dark.
---
1. Variables: CB, S1, S2, S3 (up), W1, W3 (power), P1 (B1 has power), L1, L2 (lit), O1, O2 (bulb ok)
2. $CB\to W3$, $(S1\land S2)\to W1$, $(W1\land S3)\to P1$, $(P1\land O1)\to L1$, $(W3\land O2)\to L2$
3. $CB=T$ gives $W3=T$. $S1=S2=T$ gives $W1=T$. $W1\land S3$ gives $P1=T$.
4. $L1=F$ but $P1=T$, so the left side of rule 4 must be false: $O1=F$.
5. $L2=F$ but $W3=T$, so $O2=F$.
6. **Both bulbs are faulty.** Check at least the two bulbs.
:::
::: q Problem 3 in full: home security (also the Fall 2025 midterm)
(1) Any motion → alarm on. (2) Both doors closed → alarm off. (3) Door 1 open and any motion → camera on. (4) Alarm off → camera off. Observed: no motion, D1 open, D2 closed, alarm on, camera off. Represent, analyse, and say if several failures are possible.
---
1. $(M_1\lor M_2)\to A$ · $(\neg D_1\land\neg D_2)\to\neg A$ · $(D_1\land(M_1\lor M_2))\to C$ · $\neg A\to\neg C$ (same as $C\to A$)
2. Rule 1: left side F, so nothing should switch the alarm on. Rule 2: D1 is open, so it does not force the alarm off. Rule 3: no motion, so camera off is right. Rule 4: alarm on, no demand.
3. No rule is strictly violated, but **nothing explains why the alarm is on**.
4. Yes, several failures fit: a motion detector missed a movement, the control logic is faulty, the door sensor is wired to the alarm, or an earlier event was not reset.
:::
::: q Problem 5 in full: irrigation
Dry soil at sensor $i$, permitted hours and a working controller → valve $i$ opens. Observed: M1 dry, M2 and M3 not dry, permitted hours, all valves closed.
---
1. $(M_1\land T\land C)\to V_1$ (same for 2 and 3), $(\neg M_i\land C)\to\neg V_i$
2. $M_1=T,\ T=T,\ V_1=F$, so $C$ must be **F**: the controller is not working.
3. V2 and V3 are correctly closed.
4. Check: controller → connection to V1 → valve V1 → sensor M1.
:::

=== sheet2 | sheets | Sheet 2 | Equivalences, proofs and induction, solved | Sheet 2 (Fall 2026)
## 1.3 Equivalences
::: q 1. Negate with De Morgan
(a) Jan is rich and happy. (b) Carlos will bicycle or run tomorrow. (c) Mei walks or takes the bus. (d) Ibrahim is smart and hard working.
---
(a) Jan is not rich **or** not happy. (b) Carlos will not bicycle **and** will not run. (c) Mei does not walk **and** does not take the bus. (d) Ibrahim is not smart **or** not hard working.
:::
::: q 2. Remove the arrows
(a) $p\to\neg q$ (b) $(p\to q)\to r$ (c) $(\neg q\to p)\to(p\to\neg q)$
---
1. (a) $\neg p\lor\neg q$
2. (b) $\neg(\neg p\lor q)\lor r=(p\land\neg q)\lor r$
3. (c) Left: $q\lor p$. Right: $\neg p\lor\neg q$. So $\neg(q\lor p)\lor\neg p\lor\neg q=(\neg q\land\neg p)\lor\neg p\lor\neg q=\neg p\lor\neg q$ (absorption)
:::
::: q 3. Show each is a tautology
(a) $[\neg p\land(p\lor q)]\to q$ (b) $p\to(p\lor q)$ (c) $\neg p\to(p\to q)$ (d) $(p\land q)\to(p\to q)$ (e) $\neg(p\to q)\to p$ (f) $\neg(p\to q)\to\neg q$
---
Truth table for (a):

| $p$ | $q$ | $\neg p$ | $p\lor q$ | $\neg p\land(p\lor q)$ | whole |
|---|---|---|---|---|---|
| T | T | F | T | F | T |
| T | F | F | T | F | T |
| F | T | T | T | T | T |
| F | F | T | F | F | T |

The last column is all T. Do the same for the others. Fast check by laws: (b) $\neg p\lor p\lor q=T$. (c) $p\lor\neg p\lor q=T$. (e) and (f): $\neg(p\to q)=p\land\neg q$, which gives both $p$ and $\neg q$.
:::
::: q 4 and 5. Equivalent or not
4: Show $\neg(p\leftrightarrow q)\equiv p\leftrightarrow\neg q$. 5: Show $(p\to q)\to r$ and $p\to(q\to r)$ are **not** equivalent.
---
4:
1. $\neg[(p\land q)\lor(\neg p\land\neg q)]\equiv(\neg p\lor\neg q)\land(p\lor q)$
2. $p\leftrightarrow\neg q\equiv(p\land\neg q)\lor(\neg p\land q)\equiv(p\lor q)\land(\neg q\lor\neg p)$ after distributing
3. Same formula ✓

5: one row is enough. $p=F,\ q=F,\ r=F$: first is $(T)\to F=F$, second is $F\to(\dots)=T$. **Different**.
:::
## 1.4 Proofs
::: q 1. Contraposition with "or"
If $x+y\ge2$ then $x\ge1$ or $y\ge1$.
---
1. Contrapositive: if $x<1$ **and** $y<1$ then $x+y<2$.
2. Add the two: $x+y<1+1=2$ ✓ ∎
:::
::: q 2. If $n^3+5$ is odd then $n$ is even
(a) contraposition (b) contradiction
---
1. (a) Assume $n$ is odd: $n=2k+1$. $n^3+5=8k^3+12k^2+6k+6=2(4k^3+6k^2+3k+3)$: even. ✓
2. (b) Suppose $n^3+5$ is odd and $n$ is odd. A product of odd numbers is odd, so $n^3$ is odd, and odd + 5 is **even**. Contradiction. ∎
:::
::: q 3. If $3n+2$ is even then $n$ is even
(a) contraposition (b) contradiction
---
1. (a) $n=2k+1$: $3n+2=6k+5=2(3k+2)+1$: odd ✓
2. (b) Suppose $3n+2$ is even and $n$ is odd. The same line shows $3n+2$ is odd: contradiction. ∎
:::
::: q 4. $n$ is odd if and only if $5n+6$ is odd
Prove **both** directions.
---
1. (→) $n=2k+1$: $5n+6=10k+11=2(5k+5)+1$: odd ✓
2. (←) by contraposition: $n=2k$: $5n+6=2(5k+3)$: even ✓ ∎

The model answer shows only the first direction. "If and only if" needs two.
:::
::: q 5. Is this solution right?
$\sqrt{x+3}=3-x$ → square: $x+3=x^2-6x+9$ → $0=x^2-7x+6=(x-1)(x-6)$ → $x=1$ or $x=6$.
---
1. Each step is a one-way arrow. Squaring can add false roots, so check.
2. $x=1$: $\sqrt4=2=3-1$ ✓. $x=6$: $\sqrt9=3$ but $3-6=-3$ ✗
3. **Not correct**: only $x=1$ is a solution.
:::
## 5.1 Induction
::: q 1. $1^2+2^2+\dots+n^2=\dfrac{n(n+1)(2n+1)}6$
For $n\ge1$.
---
1. $P(1)$: $1=\frac{1\cdot2\cdot3}6=1$ ✓
2. Assume $1^2+\dots+k^2=\frac{k(k+1)(2k+1)}6$
3. Add $(k+1)^2$: $\frac{(k+1)[k(2k+1)+6(k+1)]}6=\frac{(k+1)(2k^2+7k+6)}6=\frac{(k+1)(k+2)(2k+3)}6$ ✓
4. This is $P(k+1)$, so $P(n)$ is true for all $n\ge1$. ∎
:::
::: q 2. $1^2+3^2+\dots+(2n+1)^2=\dfrac{(n+1)(2n+1)(2n+3)}3$
For $n\ge0$. **It came in the Fall 2025 final and the Fall 2026 midterm.**
---
1. $P(0)$: $1=\frac{1\cdot1\cdot3}3=1$ ✓
2. Assume it for $k$. The next term is $(2(k+1)+1)^2=(2k+3)^2$.
3. $\frac{(k+1)(2k+1)(2k+3)}3+(2k+3)^2=\frac{(2k+3)[(k+1)(2k+1)+3(2k+3)]}3$
4. $=\frac{(2k+3)(2k^2+9k+10)}3=\frac{(2k+3)(k+2)(2k+5)}3$ ✓ which is $P(k+1)$. ∎
:::
::: q 3. $5$ divides $n^5-n$
For $n\ge0$.
---
1. $0^5-0=0$ ✓
2. Assume 5 divides $k^5-k$.
3. $(k+1)^5-(k+1)=(k^5-k)+5(k^4+2k^3+2k^2+k)$: both parts are divisible by 5 ✓ ∎
:::

=== sheet3 | sheets | Sheet 3 and its practice sheet | Sets and relations, solved | Sheet 3, Practice Sheet 1 (Lecture 3)
::: q 1. List the members
(a) $\{x\in\mathbb R\mid x^2=1\}$ (b) positive integers less than 12 (c) squares of an integer, below 100 (d) $\{x\in\mathbb Z\mid x^2=2\}$
---
(a) $\{-1,1\}$ · (b) $\{1,2,\dots,11\}$ · (c) $\{0,1,4,9,16,25,36,49,64,81\}$ · (d) $\varnothing$
(The model answer for (c) also lists 56. That is a typo: 56 is not a square.)
:::
::: q 2. Which intervals contain the number?
Intervals: $(0,5),(0,5],[0,5),[0,5],(1,4],[2,3],(2,3)$.
---
| Number | Contained in |
|---|---|
| 0 | $[0,5),[0,5]$ |
| 1 | $(0,5),(0,5],[0,5),[0,5]$ |
| 2 | $(0,5),(0,5],[0,5),[0,5],(1,4],[2,3]$ |
| 3 | $(0,5),(0,5],[0,5),[0,5],(1,4],[2,3]$ |
| 4 | $(0,5),(0,5],[0,5),[0,5],(1,4]$ |
| 5 | $(0,5],[0,5]$ |
:::
::: q 3 and 4. Cardinality and power sets
3: size of $\{a\},\ \{\{a\}\},\ \{a,\{a\}\},\ \{a,\{a\},\{a,\{a\}\}\}$. 4: power set of $\{a\},\ \{a,b\},\ \{\varnothing,\{\varnothing\}\}$.
---
3: **1, 1, 2, 3**. Count the items separated by the outer commas.
4: $\{\varnothing,\{a\}\}$ · $\{\varnothing,\{a\},\{b\},\{a,b\}\}$ · $\{\varnothing,\{\varnothing\},\{\{\varnothing\}\},\{\varnothing,\{\varnothing\}\}\}$
:::
::: q 5. $A=\{1,2,3,4,5\}$, $B=\{0,3,6\}$
Find $A\cup B,\ A\cap B,\ A-B,\ B-A$.
---
$\{0,1,2,3,4,5,6\}$ · $\{3\}$ · $\{1,2,4,5\}$ · $\{0,6\}$
:::
::: q 6 and 7. Reflexive? Symmetric?
6, on $\{1,2,3,4\}$: (a) $\{(1,1),(1,2),(2,1),(2,2),(3,3),(4,4)\}$ (b) $\{(2,4),(4,2)\}$ (c) $\{(1,1),(2,2),(3,3),(4,4)\}$ (d) $\{(1,3),(1,4),(2,3),(2,4),(3,1),(3,4)\}$. 7, on the integers: (a) $x\ne y$ (b) $xy\ge1$ (c) $x=y+1$ or $x=y-1$ (d) $x\equiv y\pmod7$ (e) $x$ is a multiple of $y$ (f) both negative or both nonnegative
---
| | Reflexive | Symmetric | Why |
|---|---|---|---|
| 6a | yes | yes | all four $(a,a)$, pairs come in twos |
| 6b | no | yes | $(1,1)$ missing |
| 6c | yes | yes | |
| 6d | no | no | $(1,4)$ in, $(4,1)$ not |
| 7a | no | yes | $x\ne x$ is false |
| 7b | no | yes | $0\cdot0\not\ge1$ |
| 7c | no | yes | |
| 7d | yes | yes | |
| 7e | yes | no | 6 is a multiple of 3, not the reverse |
| 7f | yes | yes | |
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
| Graph | Directed | Multiple edges | Loops | Type |
|---|---|---|---|---|
| (a) | no | no | no | **simple graph** |
| (b) and (d) | no | yes | no | **multigraph** |
| (c) | no | yes | yes | **pseudograph** |
| (e), (f), (g) | yes | yes | yes | **directed multigraph** |
:::
::: q 2. Vertices, edges, degrees
!graph | a 0 0; b 1.6 0; c 3 0; f 0 1.3; e 1.6 1.3; d 3 1.3 | a-b; b-c; a-f; b-f; b-e; e-f | Part (a).
Find the number of vertices, the number of edges and every degree. (Parts (b) and (c) are a pseudograph with 5 vertices and a graph with 9.)
---
(a) 6 vertices, 6 edges. $a=2,\ b=4,\ c=1,\ d=0,\ e=2,\ f=3$. Sum $12=2\cdot6$ ✓. $d$ is isolated, $c$ is pendant.
(b) 5 vertices, 13 edges. $a=6,\ b=6,\ c=6,\ d=5,\ e=3$. Sum $26$ ✓
(c) 9 vertices, 12 edges. $a=3,\ b=2,\ c=4,\ d=0,\ e=6,\ f=0,\ g=4,\ h=2,\ i=3$. Sum $24$ ✓
:::
::: watch The handshake check finds two slips in the model answer
In (b) it writes $\deg(e)=4$, which makes the sum 27: impossible. In (c) it writes $\deg(c)=14$ and forgets $i$. Always check that the sum is $2|E|$.
:::
::: q 3. Can a simple graph have 15 vertices, each of degree 5?
Explain.
---
Sum of degrees $=15\cdot5=75$, which is odd. It must equal $2|E|$, which is even. **No.**
:::
::: q 4. In-degree and out-degree
!graph dir | a 0 0; b 2 0; d 0 1.6; c 2 1.6 | a-a; b-a; b-c; c-d; d-c; d-a; d-b | Part (a).
Count vertices, edges, in-degree and out-degree.
---
(a) 4 vertices, 7 edges. Out: $a=1,b=2,c=1,d=3$ (sum 7 ✓). In: $a=3,b=1,c=2,d=1$ (sum 7 ✓)
(b) 4 vertices, 8 edges. Out: $2,4,1,1$. In: $2,3,2,1$ ✓
(c) 5 vertices, 13 edges. Out: $1,5,5,2,0$. In: $6,1,2,4,0$ ✓
:::
::: q 5. Bipartite or not (show how)
(a) star with centre $e$ (b) edges ab, bc, cd, da, ae, ec (c) edges ab, bc, ad, ae, bf, cf, cd, ce (d) $f$ and $c$ each joined to $a,b,d,e$ (e) edges ab, af, fe, eb, ed, bd, dc, cf
---
(a) **Yes**: $\{e\}$ and $\{a,b,c,d\}$
(b) **Yes**: $\{a,c\}$ and $\{b,d,e\}$
(c) **No**: triangle $b,c,f$
(d) **Yes**: $\{c,f\}$ and $\{a,b,d,e\}$
(e) **No**: triangle $b,d,e$
:::
::: q 6. Union of two graphs
(a) the 6-cycle a b c d e f with the triangle b d f (b) the star e–a, e–b, e–c, e–d with edges af, fb, fe, eg, cg, gd
---
Keep every vertex, and every edge that is in either graph (count a shared edge once).
(a) The hexagon with the triangle inside: $6+3=9$ edges.
(b) $4+6=10$ edges on 7 vertices.
:::
::: q 7. Adjacency list and matrix
!graph | a 0 0; b 2 0; c 0 1.4; d 2 1.4 | a-b; a-c; a-d; b-d; c-d | Part (a).
!graph dir | a 0 0; b 2.2 0; c 0 1.7; d 2.2 1.7 | a-a; a-b; a-c; a-d; b-d; c-a; c-b; d-b; d-c; d-d | Part (c), directed.
---
(a) List: a: b, c, d · b: a, d · c: a, d · d: a, b, c. Matrix $\begin{bmatrix}0&1&1&1\\1&0&0&1\\1&0&0&1\\1&1&1&0\end{bmatrix}$
(b) edges ab, ad, bd, be, cd, ce: a: b, d · b: a, d, e · c: d, e · d: a, b, c · e: b, c
(c) List (start: ends): a: a, b, c, d · b: d · c: a, b · d: b, c, d. Matrix $\begin{bmatrix}1&1&1&1\\0&0&0&1\\1&1&0&0\\0&1&1&1\end{bmatrix}$
(d) a: b, d · b: a, c, d, e · c: b, c · d: a, e · e: c, e
:::
::: q 8 and 9. From matrix to drawing
8a: $\begin{bmatrix}0&1&0\\1&0&1\\0&1&0\end{bmatrix}$ 8b: $\begin{bmatrix}0&0&1&1\\0&0&1&0\\1&1&0&1\\1&1&1&0\end{bmatrix}$ (directed). 9: undirected $\begin{bmatrix}1&2&0&1\\2&0&3&0\\0&3&1&1\\1&0&1&0\end{bmatrix}$
---
Read row by row: "from row, to column".
8a: a→b, b→a, b→c, c→b
8b: a→c, a→d, b→c, c→a, c→b, c→d, d→a, d→b, d→c
!graph dir | d 0 0; b 2.2 0; a 0 1.7; c 2.2 1.7 | a-c; a-d; b-c; c-a; c-b; c-d; d-a; d-b; d-c | 8b.
9: loop at $a$, two edges ab, one ad, three bc, loop at $c$, one cd.
!graph | a 0 0; b 2.2 0; d 0 1.6; c 2.2 1.6 | a-a; a-b; a-b; a-d; b-c; b-c; b-c; c-c; c-d | 9.
:::
::: q 10. Isomorphic?
(a) a pentagon $u_1\dots u_5$ and a five-pointed star $v_1\dots v_5$ (b) a heptagon and a seven-pointed star
---
1. (a) 5 vertices, 5 edges, all degrees 2. Follow the star without lifting the pen: $v_1,v_3,v_5,v_2,v_4,v_1$. It is one 5-cycle.
2. Mapping: $u_1\to v_1,\ u_2\to v_3,\ u_3\to v_5,\ u_4\to v_2,\ u_5\to v_4$. **Isomorphic**.
3. (b) Star order: $v_1,v_3,v_5,v_7,v_2,v_4,v_6,v_1$. One 7-cycle. **Isomorphic**.
:::

=== sheet5 | sheets | Sheet 5 | Paths, connectivity and trees, solved | Sheet 5 (Fall 2026)
::: q 1. Path, simple, circuit, length?
!graph | a 0 0; b 1.6 0; c 3.2 0; d 0 1.4; e 1.6 1.4 | a-d; a-e; b-d; b-e; b-c; c-e |
(a) a, e, b, c, b (b) a, e, a, d, b, c, a (c) e, b, a, d, b, e (d) c, b, d, a, e, c
---
(a) Path of length 4. Not a circuit. **Not simple**: edge bc is used twice.
(b) **Not a path**: no edge ca.
(c) **Not a path**: no edge ba.
(d) **Simple circuit of length 5**.
:::
::: q 2 and 3. Connected?
2: (a) three separate pieces (b) one zigzag. 3 (directed): (a) b→a, b→e, e→a, b→c, c→d, d→b (b) b→a, a→e, a→d, e→b, e→d, d→b, b→c, d→c (c) a→c, a→g, g→d, d→c and b→f, f→e, e→b
---
2: (a) **not connected** (b) **connected**
3: (a) **Weakly** connected. $a$ has no way out, so it is not strongly connected.
(b) **Weakly** connected. $c$ has no way out.
(c) **Neither**: two separate pieces, $\{a,c,d,g\}$ and $\{b,e,f\}$.
:::
::: q Trees 1. Which graphs are trees?
A tree must be connected **and** have no circuit.
---
Trees: **(a), (c), (e)**. (b) is not connected. (d) and (f) contain a circuit.
Fast check: with $n$ vertices count $n-1$ edges, then check it is one piece.
:::
::: q Trees 2 to 5. Read a rooted tree
!graph tree | a 4 0; b 1.6 1; c 4 1; d 6.4 1; e 0.8 2; f 2.2 2; g 3.3 2; h 4.6 2; i 5.7 2; j 6.5 2; k 7.3 2; l 1.4 3; m 2.2 3; n 3 3; o 4.1 3; p 5 3; q 6 3; r 7 3; s 5.5 4; t 6.5 4; u 6.5 5 | a-b; a-c; a-d; b-e; b-f; c-g; c-h; d-i; d-j; d-k; f-l; f-m; f-n; h-o; h-p; j-q; j-r; q-s; q-t; t-u |
Root? Internal vertices? Leaves? Children of $j$? Parent of $h$? Siblings of $o$? Ancestors of $m$? Descendants of $b$? Is it a full $m$-ary tree? Levels? Subtree at $c$?
---
Root $a$ · Internal: a, b, c, d, f, h, j, q, t · Leaves: e, g, i, k, l, m, n, o, p, r, s, u
Children of $j$: q, r · Parent of $h$: c · Siblings of $o$: p · Ancestors of $m$: f, b, a · Descendants of $b$: e, f, l, m, n
Full $m$-ary? **No**: $a$ has 3 children, $b$ has 2, $t$ has 1.
Levels: 0: a · 1: b, c, d · 2: e to k · 3: l to r · 4: s, t · 5: u. Height **5**.
Subtree at $c$: c, g, h, o, p with edges cg, ch, ho, hp. Subtree at $e$: only $e$.
Check: 21 vertices and 20 edges ✓
:::

=== sheet6 | sheets | Sheet 6 | Spanning trees and shortest paths, solved | Sheet 6 (Fall 2026)
::: q 1. All spanning trees
!graph | a 0 0; b 2 0; d 1 1.5; c 3 1.5 | a-b; a-d; b-d; b-c |
---
$bc$ is the only edge to $c$, so it is always in. From the triangle $abd$ remove one edge: **3 spanning trees**.
$\{ab,ad,bc\}$, $\{ab,bd,bc\}$, $\{ad,bd,bc\}$
:::
::: q 2. MST with Kruskal and Prim
!graph w | a 0 1; b 1.4 0; c 4 0; d 5 1.4; e 3 1.1; f 2.6 2.4; g 0.8 2.2 | a-b 1; a-e 9; b-c 7; b-g 8; c-d 4; c-g 10 l; d-e 3; d-f 5; e-f 2; f-g 6 |
---
**Kruskal**

| Edge | Take? | | Edge | Take? |
|---|---|---|---|---|
| ab 1 | yes | | fg 6 | yes |
| ef 2 | yes | | bc 7 | yes |
| de 3 | yes | | bg 8 | no |
| cd 4 | yes | | ae 9 | no |
| df 5 | no, cycle d–e–f | | cg 10 | no |

MST = {ab, ef, de, cd, fg, **bc**}: $1+2+3+4+6+7=\mathbf{23}$

**Prim from a**

| Tree | Candidates | Pick |
|---|---|---|
| {a} | ab 1, ae 9 | ab 1 |
| {a, b} | ae 9, bc 7, bg 8 | bc 7 |
| {a, b, c} | ae 9, bg 8, cd 4, cg 10 | cd 4 |
| {a, b, c, d} | ae 9, bg 8, cg 10, de 3, df 5 | de 3 |
| {a, b, c, d, e} | bg 8, cg 10, df 5, ef 2 | ef 2 |
| {a, b, c, d, e, f} | bg 8, cg 10, fg 6 | fg 6 |

Total **23**. (The model answer's "Final MST" line forgets bc 7, but its total 23 includes it.)
:::
::: q 3. MST and Dijkstra on one graph
Edges: AB 3, AC 6, AD 2, BD 7, CD 5. (a) Kruskal (b) Prim (c) shortest paths from A. Not solved in the model answer.
!graph w | A 1.6 0; B 0 1.3; C 1.6 1.4; D 1.6 2.8 | A-B 3; A-C 6; A-D 2 r; B-D 7; C-D 5 |
---
1. Kruskal: AD 2 ✓, AB 3 ✓, CD 5 ✓, stop (3 edges). Weight **10**
2. Prim from A: AD 2, AB 3, DC 5. Weight **10**
3. Dijkstra:

| | Start | after A | after D | after B |
|---|---|---|---|---|
| B | ∞ | 3 | **3 ✓** | 3 |
| C | ∞ | 6 | 6 (via D: 7) | **6 ✓** |
| D | ∞ | **2 ✓** | 2 | 2 |

Paths: A→D = 2, A→B = 3, A→C = 6.
:::
::: q 4 and 5. Shortest paths
!graph w | a 0 1; b 1.4 0; c 1.4 2; d 3.2 0; e 3.2 2; z 4.6 1 | a-b 2; a-c 3; b-d 5; b-e 2; c-e 5; d-e 1; d-z 2; e-z 4 | Graph 4(a).
!graph w | a 0 1; b 1.4 0; c 1.4 2; d 2.8 0; e 2.8 2; f 4.2 0; g 4.2 2; z 5.6 1 | a-b 4; a-c 3; b-c 2; b-d 5; c-d 3; c-e 6; d-e 1; d-f 5; e-g 5; f-g 2; f-z 7; g-z 4 | Graph 4(b) and 5.
4: from $a$ to $z$ in both graphs. 5: in the second graph, $a$ to $d$, $a$ to $f$, $c$ to $f$, $b$ to $z$.
---
4a: Dijkstra: b 2, c 3, e 4, d 5, z 7. Path **a, b, e, d, z = 7**
4b: c 3, b 4, d 6, e 7, f 11, g 12, z 16. Path **a, c, d, e, g, z = 16**
5: a, c, d = **6** · a, c, d, f = **11** · c, d, f = **8** · b, d, e, g, z = **15** (b, c, d, e, g, z is also 15)
:::

=== sheet7 | sheets | Sheet 7 | Machines, solved | Sheet 7 (Fall 2026)
::: q 1 and 2. Draw from the table, then run 01110
Three tables ($f$ for 0 and 1, $g$ for 0 and 1). (a) $s_0$: $s_1,s_0$ / 0, 1 · $s_1$: $s_0,s_2$ / 0, 1 · $s_2$: $s_1,s_1$ / 0, 0. (b) $s_0$: $s_1,s_0$ / 0, 0 · $s_1$: $s_2,s_0$ / 1, 1 · $s_2$: $s_0,s_3$ / 0, 1 · $s_3$: $s_1,s_2$ / 1, 0. (c) $s_0$: $s_0,s_4$ / 1, 1 · $s_1$: $s_0,s_3$ / 0, 1 · $s_2$: $s_0,s_2$ / 0, 0 · $s_3$: $s_1,s_1$ / 1, 1 · $s_4$: $s_1,s_0$ / 1, 0
---
!graph state | s0 0 0; s1 2 0; s2 4 0 | s0-s1 0/0; s1-s0 0/0; s0-s0 1/1; s1-s2 1/1; s2-s1 0/0; s2-s1 1/0; >s0 | (a)
!graph state | s0 0 0; s1 2.4 0; s2 2.4 2; s3 4.8 1 | s0-s1 0/0; s0-s0 1/0; s1-s2 0/1; s1-s0 1/1; s2-s0 0/0; s2-s3 1/1; s3-s1 0/1; s3-s2 1/0; >s0 | (b)
!graph state | s0 0 0; s4 2.4 0; s1 2.4 2; s3 4.8 2; s2 0 2 | s0-s0 0/1; s0-s4 1/1; s4-s0 1/0; s4-s1 0/1; s1-s0 0/0; s1-s3 1/1; s3-s1 0/1; s3-s1 1/1; s2-s0 0/0; s2-s2 1/0; >s0 | (c)
(a) states $s_0,s_1,s_2,s_1,s_2,s_1$, output **01010**
(b) states $s_0,s_1,s_0,s_0,s_0,s_1$, output **01000**
(c) states $s_0,s_0,s_4,s_0,s_4,s_1$, output **11011** (not solved in the model answer)
:::
::: q 3. Table from the diagram
!graph state | s0 0 0; s1 3 0; s2 0 2.2; s3 3 2.2 | s0-s1 1/1; s1-s0 0/0; s1-s1 1/1; s0-s3 0/0; s2-s1 1/1; s2-s3 0/0; s3-s1 0/0; s3-s3 1/0; >s0 |
---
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
1. (a) $s_0$/0 → 0, R. $s_1$/1 → 1, R. $s_1$/0 → 1, R. $s_2$/1: no rule. Tape **0111**
2. (b) $s_0$/1 → 0, **L**. $s_1$/B → 0, R. $s_2$/0: no rule. Tape **0011** (one new 0 on the left)
3. (c) $s_0$/0 → 0, R. $s_1$/0 → 1, R. $s_2$/B → 0, R. $s_3$: halt. Tape **01000**
4. (d) $s_0$/B → 1, R. $s_1$/B → 0, R. $s_2$/B → 0, R. $s_3$: halt. Tape **100**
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
**Kruskal**: ST 1 ✓, PR 2 ✓, QR 3 ✓, PQ 4 ✗ (cycle P–Q–R), QT 5 ✓, stop: 4 edges. RT 6, RS 7, PS 8 skipped. **Weight 11**

**Prim from P**

| Iteration | Tree | Candidates | Pick |
|---|---|---|---|
| 0 | {P} | PR 2, PQ 4, PS 8 | PR 2 |
| 1 | {P, R} | RQ 3, PQ 4, RT 6, RS 7, PS 8 | RQ 3 |
| 2 | {P, R, Q} | QT 5, RT 6, RS 7, PS 8 | QT 5 |
| 3 | {P, R, Q, T} | TS 1, RS 7, PS 8 | TS 1 |
| 4 | all | done, 4 edges | weight **11** |

**Dijkstra from P**

| Vertex | Start | after P | after R | after Q | after T |
|---|---|---|---|---|---|
| P | **0 ✓** | 0 | 0 | 0 | 0 |
| Q | ∞ | 4 | **4 ✓** | 4 | 4 |
| R | ∞ | **2 ✓** | 2 | 2 | 2 |
| S | ∞ | 8 | 8 | 8 | **8 ✓** |
| T | ∞ | ∞ | 8 | **8 ✓** | 8 |

Paths: P→Q = 4 · P→R = 2 · P→S = 8 · P→R→T = 8. Visiting order: P, R, Q, T, S.
**Marks**: Kruskal 1.5, Prim 1.5, Dijkstra 2, clear drawings and tables 1.
:::
## Question 2
::: q 2 (I) State table and output for 10110010 (8 marks)
!graph state | s0 0 1; s1 1.9 0; s3 3.8 0; s2 5 1; s4 6.6 1.7 | s0-s1 0/0; s1-s0 1/0; s1-s3 0/1; s3-s1 1/1; s3-s2 0/0; s2-s3 1/0; s0-s2 1/1; s2-s4 0/1; s4-s4 1/0; s4-s0 0/1; >s0 |
---
| State | $f$: 0 | $f$: 1 | $g$: 0 | $g$: 1 |
|---|---|---|---|---|
| $s_0$ | $s_1$ | $s_2$ | 0 | 1 |
| $s_1$ | $s_3$ | $s_0$ | 1 | 0 |
| $s_2$ | $s_4$ | $s_3$ | 1 | 0 |
| $s_3$ | $s_2$ | $s_1$ | 0 | 1 |
| $s_4$ | $s_0$ | $s_4$ | 1 | 0 |

| State | $s_0$ | $s_2$ | $s_4$ | $s_4$ | $s_4$ | $s_0$ | $s_1$ | $s_0$ |
|---|---|---|---|---|---|---|---|---|
| Input | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 0 |
| Next | $s_2$ | $s_4$ | $s_4$ | $s_4$ | $s_0$ | $s_1$ | $s_0$ | $s_1$ |
| Output | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |

Output string: **11001000**. Marks: table 4, trace 4.
:::
::: q 2 (II) Turing machine (2 marks)
Rules: $(s_0,0,s_1,1,R)$, $(s_0,1,s_2,0,L)$, $(s_0,B,s_3,B,R)$, $(s_1,0,s_0,0,R)$, $(s_1,1,s_1,1,R)$, $(s_1,B,s_3,B,L)$, $(s_2,0,s_2,0,L)$, $(s_2,1,s_0,1,R)$, $(s_2,B,s_3,0,R)$. Tape: … B B 1 0 1 0 1 B …
---
1. $s_0$ reads 1: write 0, go to $s_2$, move **left**. Tape: B B 0 0 1 0 1
2. $s_2$ reads B: write 0, go to $s_3$, move right. Tape: B 0 0 0 1 0 1
3. No rule for $s_3$: **halt**. Final tape: **… B 0 0 0 1 0 1 B …**
:::
## Question 3
::: q 3 (I) Induction (6 marks)
Prove $\displaystyle\sum_{i=0}^n(2i+1)^2=\frac{(n+1)(2n+1)(2n+3)}3$ for every nonnegative integer $n$.
---
1. **Basis** $n=0$: left $1^2=1$, right $\frac{1\cdot1\cdot3}3=1$ ✓ (1 mark)
2. **Hypothesis**: $\sum_{i=0}^k(2i+1)^2=\frac{(k+1)(2k+1)(2k+3)}3$ (1 mark)
3. **Step**: $\sum_{i=0}^{k+1}(2i+1)^2=\frac{(k+1)(2k+1)(2k+3)}3+(2k+3)^2$
4. $=\frac{(2k+3)[(k+1)(2k+1)+3(2k+3)]}3=\frac{(2k+3)(2k^2+9k+10)}3=\frac{(k+2)(2k+3)(2k+5)}3$ ✓
5. **Conclusion**: true for all $n\ge0$ by mathematical induction. (0.5 mark: do not forget to write it)
:::
::: q 3 (II) True or false, with a reason (4 marks)
(a) If $A\subset B$ and $B\subset C$, then $A\subset C$ and $A\ne C$. (b) $R=\{(a,b)\mid a^2=b^2\}$ on the integers is reflexive and symmetric but not transitive. (c) If $|A\times B|=|B\times A|$ then $|A|=|B|$. (d) The empty relation on a non-empty set is symmetric and transitive.
---
(a) Model answer: **False**, because $A=B=C$ is possible when $\subset$ allows equality. (With strict subset it is true. Write which one you mean.)
(b) **False**: it is also transitive.
(c) **False**: the two products always have equal size.
(d) **True**: there is no pair that breaks the rule.
:::
## Question 4
::: q 4 (I) A directed graph (6 marks)
!graph dir | a 0 0; b 2.4 0; c 4.4 0.9; e 0 1.8; d 2.4 1.8; f 1.4 3.2 | a-b; b-a; b-c; c-b; c-c; b-d; d-c; e-a; e-d; e-f; f-e; f-d; f-f |
(a) Strongly connected? (b) Any circuits? (c) Is the underlying undirected graph simple? (d) Adjacency list. (e) Adjacency matrix.
---
1. (a) **No.** From $a$ you can reach only $a,b,c,d$. There is no way from $a$ to $e$ or $f$.
2. (b) **Yes**, for example $a\to b\to a$, $b\to d\to c\to b$, $e\to f\to e$, and the loops at $c$ and $f$.
3. (c) **No**: loops at $c$ and $f$ (and two edges between $a,b$).
4. (d) a: b · b: a, c, d · c: b, c · d: c · e: a, d, f · f: d, e, f
5. (e) order a, b, c, d, e, f:

$$\begin{bmatrix}0&1&0&0&0&0\\1&0&1&1&0&0\\0&1&1&0&0&0\\0&0&1&0&0&0\\1&0&0&1&0&1\\0&0&0&1&1&1\end{bmatrix}$$
:::
::: watch The model answer and the drawing do not agree
On Moodle the list leaves out $b\to a$, the matrix has edges that are not in the figure, and one listed cycle uses $d\to e$, which does not exist. The answer above follows the drawing. Row sums: $1+3+2+1+3+3=13$ edges ✓
:::
::: q 4 (II) If $n^2+2n$ is divisible by 4 then $n$ is even (4 marks)
(a) contraposition (b) contradiction
---
1. (a) Contrapositive: if $n$ is odd then $n^2+2n$ is not divisible by 4.
2. $n=2k+1$: $n^2+2n=4k^2+4k+1+4k+2=4(k^2+2k)+3$: remainder 3 ✓
3. (b) Suppose $4\mid n^2+2n$ and $n$ is odd. The same line gives $n^2+2n=4m+3$, not divisible by 4: contradiction. So $n$ is even. ∎
:::

=== mids | exam | Midterms, solved | Fall 2026, Spring 2026 and two from Fall 2025 | Midterm exams with model answers, checked
## Fall 2026 (this semester, 20 marks)
::: q Q1 (I) If $x$ is irrational, then $5x-4$ is irrational (3 marks)
By contradiction.
---
1. Suppose $x$ is irrational **and** $5x-4$ is rational: $5x-4=\frac pq$, integers, $q\ne0$.
2. $x=\frac{p+4q}{5q}$: a ratio of integers with $5q\ne0$, so $x$ is **rational**.
3. Contradiction. So $5x-4$ is irrational. ∎
Marks: say "by contradiction" 0.5, assumption 0.5, algebra 0.5, contradiction 1, conclusion 0.5.
:::
::: q Q1 (II) Translate (2 marks)
$a$: thermostat on, $b$: window open, $c$: energy saving active. (1) The window being open and the thermostat being on is sufficient for energy saving. (2) The thermostat is on but energy saving is not active. (3) Energy saving is active iff the window is open or the thermostat is off. (4) The window is open, the thermostat is on, and energy saving is not active.
---
(1) $(b\land a)\to c$ · (2) $a\land\neg c$ · (3) $c\leftrightarrow(b\lor\neg a)$ · (4) $b\land a\land\neg c$
:::
::: q Q1 (III) Represent the graph (3 marks)
!graph | a 0 0; b 2.4 0; d 0 2; c 2.4 2 | a-a; a-b; a-b; a-d; b-c; b-d; c-c; c-d; c-d; d-d |
---
List: a: a, b, d · b: a, c, d · c: b, c, d · d: a, b, c, d
Adjacency matrix $\begin{bmatrix}1&2&0&1\\2&0&1&1\\0&1&1&2\\1&1&2&1\end{bmatrix}$
Incidence (e1 = loop a, e2, e3 = ab, e4 = ad, e5 = bc, e6 = bd, e7 = loop c, e8, e9 = cd, e10 = loop d):
$$\begin{array}{c|cccccccccc}&e_1&e_2&e_3&e_4&e_5&e_6&e_7&e_8&e_9&e_{10}\\\hline a&1&1&1&1&0&0&0&0&0&0\\b&0&1&1&0&1&1&0&0&0&0\\c&0&0&0&0&1&0&1&1&1&0\\d&0&0&0&1&0&1&0&1&1&1\end{array}$$
:::
::: q Q1 (IV) True or false (2 marks)
(1) "$p$ only if $q$" means $q\to p$. (2) $a_n=a_{n-1}+2a_{n-2}$ with $a_0=1,a_1=2$ gives 1, 2, 4, 10. (3) $A\times B=B\times A$. (4) Every tree is bipartite.
---
(1) **False**: it means $p\to q$. (2) **False**: $a_2=4,\ a_3=4+4=8$. (3) **False**: $A=\{1\},B=\{2\}$ gives $(1,2)$ and $(2,1)$. (4) **True**: no cycles, so no odd cycle. Put even levels in one set and odd levels in the other.
:::
::: q Q2 (I) Isomorphic? Bipartite? (5 marks)
!graph | u1 0 0.6; u2 1 0.6; u3 2 0.6; u4 2 -0.3; u5 3 0.6; u6 4 0.6; u7 4.8 0; u8 4.8 1.2 | u1-u2; u2-u3; u3-u4; u3-u5; u5-u6; u6-u7; u6-u8 | 2(a)
!graph | v1 0 0.6; v2 1 0.6; v3 2 0.6; v4 2 -0.3; v5 2 1.5; v6 3 0.6; v7 4 0.6; v8 5 0.6 | v1-v2; v2-v3; v3-v4; v3-v5; v3-v6; v6-v7; v7-v8 | 2(b)
!graph | v1 1.2 0; v2 0 1; v3 1.6 1; v4 1.2 2; v5 2.8 1 | v1-v2; v1-v3; v1-v5; v2-v3; v2-v4; v3-v4; v4-v5 | 3(c)
!graph | u3 0 0; u4 2 0; u1 0 2; u2 2 2; u5 1 1 | u3-u4; u4-u2; u2-u1; u1-u3; u3-u5; u5-u1; u5-u2 | 3(d)
---
1. **2(a) and 2(b)**: both 8 vertices, 7 edges. Degrees of (a): 3, 3, 2, 2, 1, 1, 1, 1. Degrees of (b): **4**, 2, 2, 2, 1, 1, 1, 1. **Not isomorphic**.
2. Both are trees, so both are **bipartite**. (a): {u1, u3, u6} and the rest. (b): {v1, v3, v7} and the rest.
3. **3(c) and 3(d)**: 5 vertices, 7 edges, degrees 3, 3, 3, 3, 2 in both. Mapping: $v_1\to u_3,\ v_2\to u_1,\ v_3\to u_5,\ v_4\to u_2,\ v_5\to u_4$. All 7 edges check: **isomorphic**.
4. Both contain a triangle ($v_1v_2v_3$, $u_1u_3u_5$): **not bipartite**.
:::
::: q Q2 (II) Induction (5 marks)
The sum of odd squares, the same as the Fall 2025 final.
---
See [Final exam, question 3](#final25). It was asked twice, so learn it by heart.
:::

## Spring 2026 (20 marks)
::: q Translate, prove, choose
(1) The engine runs ($x$), the door is closed ($y$) and the belt is fastened ($z$). (2) For the engine to run it is necessary that the door is closed. (3) Belt fastened and door closed is sufficient for the engine to run. (4) The engine runs iff the door is closed or the belt is fastened.
---
(1) $x\land y\land z$ · (2) $x\to y$ · (3) $(z\land y)\to x$ · (4) $x\leftrightarrow(y\lor z)$
:::
::: q Induction: $\sum_{i=1}^ni^3=\left(\frac{n(n+1)}2\right)^2$ (6 marks)
---
1. $n=1$: $1=\left(\frac{1\cdot2}2\right)^2=1$ ✓
2. Assume $\sum_{i=1}^ki^3=\frac{k^2(k+1)^2}4$
3. $\frac{k^2(k+1)^2}4+(k+1)^3=\frac{(k+1)^2(k^2+4k+4)}4=\frac{(k+1)^2(k+2)^2}4$ ✓ ∎
:::
::: q Graph with loops and multiple edges (4 marks)
!graph | a 0 0; b 2.4 0; c 0 2; d 2.4 2 | a-a; a-b; a-b; a-c; b-b; b-d; b-d; c-d; c-d; d-d |
---
List: a: a, b, c · b: a, b, d · c: a, d · d: b, c, d
Adjacency matrix $\begin{bmatrix}1&2&1&0\\2&1&0&2\\1&0&0&2\\0&2&2&1\end{bmatrix}$
Incidence (e1 loop a, e2, e3 ab, e4 ac, e5 loop b, e6, e7 bd, e8, e9 cd, e10 loop d): a: 1111000000 · b: 0110111000 · c: 0001000110 · d: 0000011111
(The same figure was in the ECE midterm of Fall 2025.)
:::
::: q Isomorphic? Bipartite? (4 marks)
!graph | u1 0 0; u2 2 0; u3 3 1.2; u4 2 2.4; u5 0 2.4; u6 1 1.2 | u1-u2; u1-u6; u1-u5; u2-u6; u2-u3; u3-u4; u4-u5; u5-u6 | Figure 2
!graph | v1 0 0; v2 1.8 0; v6 0 1.3; v3 1.8 1.3; v5 0 2.5; v4 1.8 2.5 | v1-v2; v1-v6; v2-v6; v2-v3; v6-v3; v3-v4; v6-v5; v5-v4 | Figure 3
---
Both have 6 vertices and 8 edges. Degrees: Figure 2 has 3, 3, 3, 3, 2, 2. Figure 3 has **4**, 3, 3, 2, 2, 2. **Not isomorphic.**
Triangles $u_1u_2u_6$ and $v_1v_2v_6$: both **not bipartite**.
:::
::: q The product of a nonzero rational and an irrational is irrational (2 marks)
---
1. Suppose $r=\frac ab\ne0$ is rational, $s$ irrational, and $rs=\frac pq$ is rational.
2. $s=\frac pq\cdot\frac ba=\frac{pb}{qa}$ with $qa\ne0$: rational. Contradiction. ∎
:::

## Fall 2025 (two versions)
::: q CSE version: home security (6 marks) and $5n+2$ (4 marks)
Prove: if $5n+2$ is even, then $n$ is even, by contraposition and by contradiction.
---
Security system: solved in the [fault diagnosis sheet](#prac2), problem 3.
1. $n=2k+1$: $5n+2=10k+7=2(5k+3)+1$: odd. That proves the contrapositive.
2. Contradiction: suppose $5n+2$ is even and $n$ is odd. The same line says it is odd. Impossible. ∎
:::
::: q CSE version: are these trees isomorphic? (6 marks)
!graph | u1 0 1; u2 1 1; u3 2 1; u4 3 1; u5 4 1; u6 1 0; u7 2 0; u8 1 2; u9 2 2; u10 3 2 | u1-u2; u2-u3; u3-u4; u4-u5; u2-u6; u2-u8; u3-u7; u3-u9; u4-u10 | Figure 2
!graph | v1 0 1; v2 1 1; v3 2 1; v4 3 1; v5 4 1; v6 1 0; v7 3 0; v8 1 2; v9 2 2; v10 3 2 | v1-v2; v2-v3; v3-v4; v4-v5; v2-v6; v2-v8; v4-v7; v4-v10; v3-v9 | Figure 3
---
1. Both: 10 vertices, 9 edges, degrees 4, 4, 3, 1, 1, 1, 1, 1, 1, 1.
2. Look at the two vertices of degree 4. In Figure 2 they are $u_2,u_3$ and they are **adjacent**. In Figure 3 they are $v_2,v_4$ and they are **not adjacent** ($v_3$ of degree 3 is between them).
3. An isomorphism keeps adjacency, so they are **not isomorphic**.
4. Both are trees, so both are **bipartite**: {u1, u3, u5, u6, u8, u10} and {u2, u4, u7, u9}. {v1, v3, v5, v6, v7, v8, v10} and {v2, v4, v9}.
:::
::: watch The model answer says "isomorphic". It is wrong.
It stops after matching the degree lists. Its mapping sends $u_2,u_3$ to $v_2,v_4$: the edge $u_2u_3$ would need an edge $v_2v_4$, and there is none. In the exam always check the edges of your mapping.
:::
::: q ECE version: two lights (6 marks)
(1) Power on → junction box has power. (2) T1 closed and junction powered → light A gets power. (3) A powered and not faulty → A is lit. (4) T2 closed → light B gets power. (5) B powered and not faulty → B is lit. Observed: power on, T1 and T2 closed, A lit, B dark. Find the fault and the minimum number of components to check.
---
1. $P\to J$, $(T_1\land J)\to A_p$, $(A_p\land\neg F_A)\to A_l$, $T_2\to B_p$, $(B_p\land\neg F_B)\to B_l$
2. A: every step is true and A is lit. Nothing wrong there.
3. B: $T_2=T$ gives $B_p=T$. $B_l=F$, so $B_p\land\neg F_B$ must be F, so $F_B=T$.
4. **Light B is faulty.** Minimum to check: **1 component**, light B. A being lit already proves the power, the junction box and T1.
:::

=== quizzes | exam | Quizzes, solved | Fall 2026 and Spring 2026 | Quiz 1 (A, B, C), Quiz 1 compensation, Quiz 2
## Fall 2026, Quiz 1: proofs and sets
::: q Contraposition
(A) If $5n+1$ is even then $n$ is odd. (B) If $3n+1$ is even then $n$ is odd. (C) If 5 divides $n^2$ then 5 divides $n$.
---
(A) $n=2k$: $5n+1=2(5k)+1$: odd ✓ · (B) $n=2k$: $3n+1=2(3k)+1$: odd ✓
(C) If 5 does not divide $n$, then $n$ leaves remainder 1, 2, 3 or 4. The squares leave 1, 4, 4, 1. Never 0, so 5 does not divide $n^2$ ✓
:::
::: q Contradiction
(A) If 4 divides $n^2$ then $n$ is even. (B) If 3 divides $n^2$ then 3 divides $n$. (C) If $n$ is even then $n^2+1$ is odd.
---
(A) Suppose $n$ is odd: $n^2=4k(k+1)+1$: remainder 1, so 4 does not divide it. Contradiction.
(B) Suppose 3 does not divide $n$: $n\equiv1$ or $2$, and $n^2\equiv1\pmod3$. Contradiction.
(C) Suppose $n$ is even and $n^2+1$ is even. But $n=2k$ gives $n^2+1=4k^2+1$: odd. Contradiction.
:::
::: q Counterexamples and induction
Disprove: (A) $n^2\ge n+1$ for all positive $n$. (B) Every positive integer is a perfect square. (C) Every positive integer is prime. Prove: (A) $1+3+\dots+(2n-1)=n^2$ (B) $2+4+\dots+2n=n(n+1)$ (C) $3^n\ge2n+1$
---
Counterexamples: (A) $n=1$: $1\ge2$ is false. (B) $n=2$. (C) $n=1$ is not prime.
1. (A) $1=1^2$ ✓. $k^2+(2k+1)=(k+1)^2$ ✓
2. (B) $2=1\cdot2$ ✓. $k(k+1)+2(k+1)=(k+1)(k+2)$ ✓
3. (C) $3\ge3$ ✓. $3^{k+1}=3\cdot3^k\ge3(2k+1)=6k+3\ge2k+3=2(k+1)+1$ ✓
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
1. Kruskal takes QT 1, QS 2, RS 3, SU 4, PQ 5. Total **15**.
2. First rejected: **ST 6** (cycle Q–S–T).
3. Prim from P: PQ, QT, QS, SR, SU.
4. Dijkstra: Q 5, T 6, R 7, S 7, U 11. Path **P → Q → S → U = 11**.
:::
::: q Part 2: machine output for 10011
The run uses these arrows: $s_0\xrightarrow{1/0}s_1$, $s_1\xrightarrow{0/1}s_0$, $s_0\xrightarrow{0/1}s_3$, $s_3\xrightarrow{1/0}s_2$, $s_2\xrightarrow{1/1}s_3$.
---
$s_0\to s_1$ (0), $s_1\to s_0$ (1), $s_0\to s_3$ (1), $s_3\to s_2$ (0), $s_2\to s_3$ (1). Output **01101**
:::
## Spring 2026
::: q Quiz 1: represent, compare, prove
!graph | a 0 0; b 2 0; c 0 2; d 2 2 | a-a; b-b; c-c; d-d; a-c; a-c; b-d; b-d; a-d; b-c | Figure 1
!graph | u1 1 0; u6 0 0.6; u2 2 0.6; u5 0 1.8; u3 2 1.8; u4 1 2.4 | u1-u6; u1-u2; u6-u2; u5-u4; u4-u3; u5-u3; u1-u4; u6-u5; u2-u3 | Figure 2
!graph | v1 0 0; v2 2 0; v5 1 0.7; v6 1 1.7; v4 0 2.4; v3 2 2.4 | v1-v2; v1-v5; v2-v5; v5-v6; v4-v6; v3-v6; v4-v3; v1-v4; v2-v3 | Figure 3
(I) List and matrices for Figure 1. (II) Are Figures 2 and 3 isomorphic? Bipartite? (III) If $5n+2$ is even then $n$ is even.
---
1. (I) a: a, c, d · b: b, c, d · c: a, b, c · d: a, b, d. Matrix (a, b, c, d): $\begin{bmatrix}1&0&2&1\\0&1&1&2\\2&1&1&0\\1&2&0&1\end{bmatrix}$. The incidence matrix has 10 columns: 4 loops, 2 ac, 2 bd, ad, bc.
2. (II) Both: 6 vertices, 9 edges, all degrees 3, two triangles joined by three edges. Match triangle to triangle: $u_1\to v_5,\ u_6\to v_1,\ u_2\to v_2,\ u_4\to v_6,\ u_5\to v_4,\ u_3\to v_3$. All 9 edges check: **isomorphic**.
3. Triangles: **not bipartite**.
4. (III) Same as the Fall 2025 midterm: $n=2k+1$ gives $5n+2=2(5k+3)+1$, odd.
:::
::: q Quiz 2-A: MST and Dijkstra
!graph w | A 1.6 3.6; B 2.8 2.4; C 0.4 2.4; D 0.4 1.2; E 2.8 1.2; F 1.6 0 | A-B 2; A-C 4; B-C 1; B-D 7; C-D 3; C-E 5; D-E 2; D-F 6; E-F 4; B-E 5 |
(The exam calls the vertices P, Q, R, S, T, U.)
---
**Kruskal**: BC 1, AB 2, DE 2, CD 3, AC 4 ✗, EF 4. Weight **12**. **Prim from A**: AB 2, BC 1, CD 3, DE 2, EF 4 = 12.

| Vertex | Start | A | B | C | D | E |
|---|---|---|---|---|---|---|
| B | ∞ | **2 ✓** | 2 | 2 | 2 | 2 |
| C | ∞ | 4 | **3 ✓** | 3 | 3 | 3 |
| D | ∞ | ∞ | 9 | **6 ✓** | 6 | 6 |
| E | ∞ | ∞ | 7 | 7 | **7 ✓** | 7 |
| F | ∞ | ∞ | ∞ | ∞ | 12 | **11 ✓** |

Paths: B = A→B, C = A→B→C, D = A→B→C→D, E = A→B→E, F = **A→B→E→F = 2 + 5 + 4 = 11**.
:::
::: watch Slip in the model answer
It writes the path to F as A→B→C→D→E→F. That path costs $2+1+3+2+4=12$, not 11. The 11 comes from A→B→E→F.
:::
::: q Quiz 2-A: machine, input 01110
The diagram is the one from Sheet 7, question 3.
---
$s_0\to s_3\to s_3\to s_3\to s_3\to s_1$. Output **00000**
:::
::: q Quiz 2-B: MST, Dijkstra and a machine
Edges: V1V2 3, V1V3 6, V2V3 2, V2V4 5, V3V4 3, V3V5 4, V4V5 2, V4V6 6, V5V6 1. The model answer only says "same steps".
!graph w | V1 0 1.2; V2 1.4 0; V3 1.4 2.4; V4 3.2 0; V5 3.2 2.4; V6 4.6 1.2 | V1-V2 3; V1-V3 6; V2-V3 2; V2-V4 5; V3-V4 3; V3-V5 4; V4-V5 2; V4-V6 6; V5-V6 1 |
!graph state | s0 0 0; s1 2 0; s2 4 0 | s0-s0 0/0; s0-s1 1/0; s1-s0 0/0; s1-s2 1/0; s2-s2 1/1; s2-s0 0/0; >s0 | Output for 0111?
---
1. Kruskal: V5V6 1, V2V3 2, V4V5 2, V1V2 3, V3V4 3. Weight **11**.
2. Prim from V1: V1V2 3, V2V3 2, V3V4 3, V4V5 2, V5V6 1 = 11.
3. Dijkstra from V1: V2 3, V3 5, V4 8, V5 9, V6 10. Paths: V6 = V1→V2→V3→V5→V6. V4 = V1→V2→V4 or V1→V2→V3→V4.
4. Machine table: $s_0$: $s_0,s_1$ / 0, 0 · $s_1$: $s_0,s_2$ / 0, 0 · $s_2$: $s_0,s_2$ / 0, 1. Run 0111: $s_0,s_1,s_2,s_2$, output **0001**. It outputs 1 whenever the last three inputs were 1.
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
