# Independent supplemental review of the exponent 49/167

28 November 2026. Reviewed supplement SHA-256 `9442ff65d86b3c18758f0221dabb8a188cdc91ffc2ba3fb1d2b8c29bbf2491f1`. The companion base proof has SHA-256 `def42e0bc9568dc3c96f322eee31a19e81283b63126ff4bbbf5f0821b95ce897`. The separate report accepting the base exponent of 37/126 has SHA-256 `c0bd395ebb7e2ac7ac53c98df49e9dd5bdc8fe0a366dc252728c64025ab7fb46`.

**Verdict.** I accept the proof of
$$
\max_{0<b<a} P(a,b)\ll_\varepsilon a^{49/167+\varepsilon}.
$$
The gain over the independently reviewed base exponent is exactly $5/21042$. The supplement uses the base proof's Taylor expansion, the integer-parameter lemma and its treatment of lines and conics. The other external inputs are the indicated unconditional results of Davies, the fixed-variety tube theorem and the uniform affine curve bound. The result is ready for mathematical submission on these inputs. My verification is a paper proof review with exact auxiliary checks. [Davies v1](https://hexagonmath.org/2610.00588v1), [Wongkew's Main Theorem](https://msp.org/pjm/1993/159-1/pjm-v159-n1-p10-s.pdf#page=3), [Cluckers et al., Corollary 2.2](https://doi.org/10.1017/fms.2025.10096)

## 1. Counting the planes and their integral representatives

The two starting inequalities $H^2\asymp XT^4/a$ and $X\ll a^{1/7+o(1)}$ imply $H,T\gg X^{7/10}$ for $T\ge a^{2/7}$. Indeed $T^4/a\ge a^{1/7}\gg X^{2/5}$. For $\|p\|>X^{4/5}$ the relative error in the real moment-plane witness is therefore $O(X^{-1/2})$. Below this cutoff Davies Proposition 7.9 gives $X^4a^{o(1)}$. This treatment is uniform at the boundary of the simplex of gaps.

For a primitive plane of covolume of order $h$, fix one reduced basis on dyadic length scales $U,V$. Then $UV\asymp h$, $U\ll V$, and $U\ll\sqrt h$. Its shears $(u,v+ju)$ give $\gg V/U$ distinct pairs in the same enlarged rectangular box. After scaling, the two vectors are bounded and their wedge has norm bounded below, since shearing leaves $u\wedge v$ fixed. Pairs belonging to different planes cannot coincide. For the contributing planes $h\ll X$, so the projective error and the grid-cell diameters are both $O(1/U)$. The real frame variety has codimension at least two by the base report. Its tube contains at most $O((UV)^5/U^2)$ cells. For bounded $U$ the same order follows from the full box. Dividing by the number of shears leaves $O((UV)^4)=O(h^4)$ planes per pair of dyadic scales. Summing over those scales and the gcd of the minor coordinates preserves $X^4a^{o(1)}$.

## 2. Geometry and heights on the cubic

In Davies's proof of Lemma 8.1(2), the degree-two part of the pattern equation has Hessian determinant $-8\gamma_0\gamma_1\gamma_2\gamma_3\ne0$ for every actual pattern. Rank three rules out factorization into two linear forms even over the algebraic closure. Its homogenization therefore contains no plane. A geometrically integral cubic lying on this quadric must be nonplanar by the plane-section degree bound. A cubic integral only over the rationals has boundedly many rational points by intersection of distinct conjugate components in characteristic zero.

Take two distinct good rational points on a nonplanar cubic. The hyperplane line bundle on the normalization has degree three. The pencil through their joining line has fixed divisor of degree at least two there. Its residual system defines a nonconstant map to the projective line since the cubic spans projective three-space. Its degree is therefore one. This proves that the normalization is the rational projective line over the base field. It also forces two simple base points, ruling out any extra intersection with the secant or additional branches there. Pulling back the four coordinates gives four independent sections of the degree-three line bundle. They span the complete space of binary cubics, which has dimension four. The resulting embedding is the rational normal cubic, and distinct remaining points have distinct secant parameters.

Here are explicit height exponents. Put $M=\max(2,3H)$. The projective vectors of the affine triples have coordinates bounded by $M$. Select a nonzero two-column minor of the two secant points. Eliminating the other two coordinates supplies a pair of defining forms with integer coefficients of absolute value at most $2M^2$. Evaluating them at any other point, then dividing by their gcd, gives primitive parameters satisfying $\max(|u|,|v|)\le8M^3$. Choose seven more distinct points, possible whenever the supplement treats a cubic by interpolation. The 21 equations in the 16 cubic coefficients have entries at most $M(8M^3)^3$.

For any vector in the kernel, cross multiplication against the true four forms gives binary sextics with seven distinct projective roots, hence zero. The true forms span the binary cubics, so have no common zero and no common polynomial factor. The common rational-function scalar relating the two systems consequently has constant denominator. Equality of degrees makes it constant. This also covers a proposed solution with zeroth form identically zero, which must be the zero vector. Thus the kernel has dimension one, and maximal minors of 15 independent rows give integer form coefficients of size $O(M^{150})$. Their four-by-four determinant $D$ is nonzero and $|D|\ll M^{600}$. These estimates use absolute constants independent of the cubic, its arithmetic field and the chosen good points.

## 3. Integral points and the cubic norm

At a good affine point, $m=F_0(u,v)\ne0$ divides the other three evaluated forms. The adjugate of the form matrix shows that $m$ divides both $Du^3$ and $Dv^3$. Primitivity gives $m\mid D$. Thus there are at most $2\tau(|D|)=a^{o(1)}$ possible nonzero values of $m$.

If $F_0$ has a rational linear factor, choose it primitive and integral. Gauss's lemma and the fixed-degree factor bound give $L(u,v)\mid m$ and bounded coefficient height. For fixed $m$ and nonzero $L(u,v)=l$, pick one of $u,v$ independent of $L$ as the integer parameter. The other is rational affine in that parameter with polynomial height, and the three nodes at actual points are the polynomials $F_j/m$ after substitution. Each realized parameter determines a single triple and hence at most one start of this pattern. The base proof's arithmetic parameter lemma applies to this subset, even when $F_0=m$ fails away from it. Multiplication by the two divisor counts leaves $a^{o(1)}$ starts. This step counts starts subject to the orbit identities.

Suppose now that $F_0=Au^3+Bu^2v+Cuv^2+Ev^3$ is irreducible. Then $A\ne0$, and a root $\theta$ of $z^3+Bz^2+ACz+A^2E$ is an algebraic integer of degree three. The determinant of multiplication by $Au-v\theta$ gives the exact identity
$$
N_{K/\mathbb Q}(Au-v\theta)=A^2 F_0(u,v)=A^2m.
$$
The map $(u,v)\mapsto Au-v\theta$ is injective. The coefficient bounds and the elementary monic root bound control all conjugates of this element by $a^C$ for an absolute $C$. Its nonzero integral norm also bounds each absolute value below by $a^{-2C}$.

In the maximal order of the cubic field, the principal ideal of this element divides the ideal generated by its rational norm. Indeed the norm divided by the element is integral by its characteristic polynomial. Above each rational prime of exponent $e$ in the norm, there are at most three primes and all exponents in the extended ideal are at most $3e$. This gives at most $\tau(|A^2m|)^9$ ideal choices, including ramification. For a fixed principal ideal, two generators differ by a unit. In degree at most three the vectors of all conjugate log absolute values of units are uniformly separated modulo torsion. To see this, a unit with all conjugate absolute values between 1/2 and 2 belongs to a fixed finite set by bounding the coefficients of its monic minimal polynomial. If every conjugate has absolute value one, its powers likewise belong to a fixed finite set and it is torsion. Taking a minimum positive distance over the finite set gives uniform separation for distinct log vectors. It also gives an absolute torsion bound. Packing the box of sidelength $O(\log a)$ in three log coordinates gives $O((1+\log a)^3)$ generators per ideal. Together these estimates prove a uniform $a^{o(1)}$ bound, including as the field and order vary. The maximal order and unit argument needs no lower estimate depending on a particular field's regulator.

## 4. Window bound and exact checks

All components of degree at most three contribute $a^{o(1)}$ starts per pattern. Every remaining component has bounded degree at least four, and its integer triples lie in the original box of width $O(H)$. Davies (27) gives $a^{o(1)}H^{1/4}$ per component. There are at most 24 components per pattern. Therefore
$$
T\ll a^{o(1)}X^4 H^{1/4},\qquad
T^{167/4}\ll a^{49/4+o(1)}.
$$
The smaller windows and the logarithmic number of dyadic intervals preserve the stated exponent. The conjectural logarithm-squared bound and prize adjudication remain open.

The companion script verifies both frozen input hashes and checks 24,500 cubic multiplication determinants, nine independent seven-point secant reconstructions with 396 additional point checks, 159 determinant divisibilities and 129 integral shears. It also recomputes the exponent and its exact gain. The proofs of uniformity and coverage of all possible configurations are given above.
