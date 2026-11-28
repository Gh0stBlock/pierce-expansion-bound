# A uniform exponent of 49/167 for finite Pierce expansions

Gh0stBlock · 28 November 2026

Fix a positive integer $a$. Starting at $0<b<a$, replace the current number $x$ by the remainder of $a$ divided by $x$, until the remainder is zero. For example, with $a=13$ and $b=8$, the successive terms are $8,5,3,1,0$. This takes four steps. How long can the process take in the worst case?

**Theorem.** Write $P(a,b)$ for the number of steps. For every $\varepsilon>0$ there is a constant $C_\varepsilon$ such that, for all integers $a>b>0$,

$$
P(a,b)\le C_\varepsilon\,a^{49/167+\varepsilon}.
$$

The exponent is approximately **0.293413**. Jason Davies obtained **0.294134** in October 2026 and identified $5/17$ as the limiting exponent in one branch of his method. The new exponent lies below $5/17$ by exactly $2/2839$. Jeffrey Shallit's conjectured $O((\log a)^2)$ bound remains open. [Davies's preprint](https://hexagonmath.org/2610.00588v1) · [Shallit’s question](https://mathoverflow.net/questions/164129/improving-known-bounds-for-pierce-expansions-cash-prize)

## Proof

Davies associates an integer matrix to a short segment of the remainder sequence. Its minors encode a pattern. Segments with the same pattern give integer points on a bounded collection of algebraic curves. This proof improves the count twice.

1. The subspaces represented by the minors lie close to a four-dimensional family in a six-dimensional space. Counting lattices near that family reduces the number of patterns in a window of height $X$ from $X^{5+o(1)}$ to $X^{9/2}$ up to subpower losses in $a$.
2. The recurrence imposes extra arithmetic conditions on points lying on lines and conics. These reduce their contribution to $a^{o(1)}$ good starting positions per such component. This proves the intermediate exponent $37/126$.
3. Counting several bases for each lattice improves the pattern bound further to $X^4$ up to subpower losses. Bounding integer points on the cubic components by a norm equation leaves curves of degree at least four. Balancing these terms gives $49/167$.

Read the [base proof](proof.md) and [refinement to 49/167](refinement.md). Each received a separate independent Codex review. [Base review](review.md) · [Refinement review](refinement-review.md)

## Verification

The proof and its independent review were produced using Codex. The reasoning uses Davies’s cited theorems. The following standard-library Python commands reproduce exact checks of the reciprocal expansion, the dimension calculation, the cofactor signs, the conic identities and the final rational exponents.

```sh
python3 -IB verify.py
python3 -EBs verify_refinement.py
```

The universal bound has a written mathematical proof. A full Lean verification of the new argument and journal peer review remain outstanding. Shallit offered US$200 for a significant improvement and confirmed that he paid Zachary Chase for an earlier advance. We found no confirmation of another award for a subsequent improvement. [Sponsor’s payment confirmation](https://mathoverflow.net/questions/164129/improving-known-bounds-for-pierce-expansions-cash-prize#comment1291636_164129) [Original offer](https://mathoverflow.net/questions/164129/improving-known-bounds-for-pierce-expansions-cash-prize)
