# A uniform exponent of 37/126 for finite Pierce expansions

Gh0stBlock · 28 November 2026

Fix a positive integer $a$. Starting at $0<b<a$, replace the current number $x$ by the remainder of $a$ divided by $x$, until the remainder is zero. For example, with $a=13$ and $b=8$, the successive terms are $8,5,3,1,0$. This takes four steps. How long can the process take in the worst case?

**Theorem.** Write $P(a,b)$ for the number of steps. For every $\varepsilon>0$ there is a constant $C_\varepsilon$ such that, for all integers $a>b>0$,

$$
P(a,b)\le C_\varepsilon\,a^{37/126+\varepsilon}.
$$

The exponent is approximately **0.293651**. Jason Davies obtained **0.294134** in October 2026 and identified $5/17$ as the limiting exponent in one branch of his method. The new exponent lies below $5/17$ by exactly $1/2142$. Jeffrey Shallit's conjectured $O((\log a)^2)$ bound remains open. [Davies's preprint](https://hexagonmath.org/2610.00588v1) · [Shallit’s question](https://mathoverflow.net/questions/164129/improving-known-bounds-for-pierce-expansions-cash-prize)

## Proof

Davies associates an integer matrix to a short segment of the remainder sequence. Its minors encode a pattern. Segments with the same pattern give integer points on a bounded collection of algebraic curves. This proof improves the count twice.

1. The subspaces represented by the minors lie close to a four-dimensional family in a six-dimensional space. Counting lattices near that family reduces the number of patterns in a window of height $X$ from $X^{5+o(1)}$ to $X^{9/2}$ up to subpower losses in $a$.
2. The recurrence imposes extra arithmetic conditions on points lying on lines and conics. These reduce their contribution to $a^{o(1)}$ good starting positions per such component. Balancing the remaining terms gives $37/126$.

Read the [full proof](proof.md) and the [independent Codex review](review.md).

## Verification

The proof and its independent review were produced using Codex. The reasoning uses Davies’s cited theorems. The following standard-library Python command reproduces exact checks of the reciprocal expansion, the dimension calculation, the cofactor signs, the conic identities and the final rational exponents.

```sh
python3 -IB verify.py
```

The universal bound has a written mathematical proof. A full Lean verification of the new argument and journal peer review remain outstanding. Shallit offered US$200 for an improvement he considers significant. Eligibility and payment remain unconfirmed. [Original offer](https://mathoverflow.net/questions/164129/improving-known-bounds-for-pierce-expansions-cash-prize)
