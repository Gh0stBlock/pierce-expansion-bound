# Refinement to 49/167

Supplement to the [base proof](proof.md), 28 November 2026. Sharpening two estimates gives

    max_b P(a,b) <<_epsilon a^(49/167+epsilon),    49/167 = 0.2934131736526946...

It uses Davies's pattern quadric and curve bound, and dispenses with the exceptional-pattern split and his joint-invariant graphs. All constants below are uniform in the dividend and the orbit.

## 1. A sharper count by shearing dual bases

Keep T>=a^(2/7), the notation and the Taylor estimate (3) of the main draft. Use the small-pattern cutoff ||p||<=X^(4/5), which contributes at most a^o(1) X^4 by Davies Proposition 7.9. For all other patterns the relative plane error is at most C X^(1/5)(1/H+1/T). This is O(X^-1/2). Indeed H^2 is comparable to X T^4/a and T^4/a>=a^(1/7). By (1), X<=a^(1/7+o(1)). Thus H>>X^(7/10) (already T^4/a>>X^(2/5)). Also T>>X^(7/10). These inequalities have fixed positive power slack. This step still covers arbitrarily unequal gaps and small moment determinants.

Use a reduced basis u,v with dyadic lengths U,V in a primitive shell h, so UV is comparable to h and U<=C sqrt(h). For each chosen reduced basis represent the *same* plane also by (u,v+ju), for every integer j with |j|<=V/U. Up to enlarging absolute constants these give at least c V/U distinct ordered pairs per plane. Their second vectors have length O(V); after separate scaling by U,V the frames are bounded and uniformly independent because the wedge is unchanged with norm comparable to UV. Each ordered pair determines its plane uniquely, even when many different planes or basis choices have the same size ranges.

For all these pairs repeat the grid-cell argument of Section 2 of the main draft. Error O(X^-1/2) is O(h^-1/2), and hence O(1/U). The grid cells have diameter O(1/U). Wongkew's codimension-two estimate gives at most O((UV)^5/U^2) distinct pairs in this dyadic box. Dividing by the representatives per plane yields

    O((UV)^5/U^2 * U/V) = O((UV)^4) = O(h^4).

For U bounded the same inequality holds by the trivial volume bound with an enlarged constant. Sum over dyadic U,V,h and the common integral factor g as in the main draft; the g^-4 series converges. We have proved uniformly

    number of actual patterns << a^o(1) X^4.                                   (7)

## 2. Cubic components

We show every degree-three component contributes a^o(1) actual starts. This statement uses Section 3 of the main draft (integer parameter lemma), but does not require the curve to be retained or the pattern to be nonexceptional.

An integral curve over Q that splits geometrically has O(1) rational points at bounded degree, by intersection of distinct conjugate components. Otherwise its projective closure is a geometrically integral cubic in P^3. It cannot be planar: it lies on Davies's quadric f, whose degree-two homogeneous part has rank three, by the proof of Lemma 8.1, so f is geometrically irreducible and contains no plane. The section by any plane has degree at most two. We may discard components with fewer than ten distinct good triples immediately.

Here are explicit height and parameter details for the remaining nonplanar cubic. Choose two good points and project from their joining line to P^1. The pencil of planes through that line cuts hyperplane divisors of degree three on the normalization, with at least the two fixed points counted with multiplicities. This map is nonconstant because the curve is nonplanar. Removing fixed base points leaves a linear system of degree at most one, hence exactly one. The map is defined over Q, has degree one and identifies the normalization with P^1. There are exactly those two fixed simple points; at any other point of the curve the projection is defined (a third point on the joining line would give at least three base points). Two independent integer linear forms L_0,L_1 defining the line have coefficient sizes a^O(1), by elimination on its two integer projective point vectors. At each additional good point the primitive parameter pair (u,v) proportional to (L_0,L_1) consequently has size a^O(1).

The four original projective coordinates of the normalized cubic give four independent binary forms of degree three without a common zero. Indeed the pullback of O(1) has degree three and is O(3) on P^1; linear independence follows from nonplanarity. This complete linear system identifies the curve with the rational normal cubic. In particular the distinct points outside the chosen line have distinct parameters. We can choose a common integer scaling of the four forms, denoted F_0,F_1,F_2,F_3 with F_0 the old affine denominator, giving coefficient heights a^O(1). To see the uniform height directly, use any seven additional good points and impose the linear conditions F_j(u_i,v_i)=s_{j,i} F_0(u_i,v_i) for j=1,2,3. For any solution of these equations, its cross-products with the actual four forms (using coordinate 0) are binary forms of degree six vanishing at seven distinct projective parameters. Thus they vanish identically. Since the actual forms have no common factor and have degree three, the solution is their common scalar multiple. The coefficient matrix has rank 15, and its integer cofactors give the asserted bounded representative.

Let D be the nonzero integer determinant of the 4-by-4 matrix of the F_i in the cubic monomial basis. It has |D|<=a^O(1). At an integral affine point F_0 divides all F_j evaluated at coprime u,v. By the adjugate matrix it therefore divides D u^3 and D v^3, hence D. In particular the possible nonzero values m of F_0(u,v) number at most 2 tau(|D|)=a^o(1).

If F_0 has a rational linear factor, take a primitive integer one L. By Gauss's lemma L(u,v) divides m and is nonzero. The coefficients of L are a^O(1), by the fixed-degree factor height bound. Fix m and the value l=L(u,v) in at most a^o(1) ways. On the line L=l take t equal to u or v, choosing a coordinate independent from L. The pair (u,v) is rational affine in t, with height a^O(1), and t is an integer of magnitude a^O(1). At the points being counted the nodes equal F_j(u(t),v(t))/m, j=1,2,3. These are bounded-degree rational polynomials with coefficient heights a^O(1). The integer parameter lemma applies: its proof only uses the required identities at the actual points, so there is no need that F_0 be identically m on the entire parametrizing line. Each start has a unique parameter up to a common sign, which may be fixed. This gives a^o(1) starts in total.

If F_0 is irreducible over Q, write F_0(u,v)=A u^3+B u^2v+C uv^2+E v^3. Then A is nonzero. If theta is a root of z^3+B z^2+AC z+A^2 E, the element theta is integral of degree three and

    Norm(Au-theta v) = A^2 F_0(u,v) = A^2 m.

The complex absolute values of all conjugates of alpha=Au-theta v are a^O(1) by the root bound and the size of (u,v). Each absolute value is also >=a^-O(1) by the nonzero integral norm. Work in the maximal order of the cubic field. The principal ideal (alpha) divides (A^2m), which has at most tau(|A^2m|)^9 ideal divisors: over p^e there are at most three prime ideals and at most (3e+1)^3 <= (e+1)^9 exponent choices. For any fixed ideal, ratios of generators are units. In degree <=3 their vectors of logarithmic conjugate absolute values are uniformly separated in sup norm modulo roots of unity. For completeness, units with all absolute values in [1/2,2] have monic minimal polynomials with bounded integer coefficients, so they belong to a fixed finite set. A unit with all absolute values one is a root of unity, since the minimal polynomials of its powers also have bounded coefficients and some two powers must then agree. This gives an absolute separation and an absolute bound on the number of roots of unity. Packing a box of side O(log(2a)) in three log coordinates gives at most O((log(2a))^3) generators per ideal. As (u,v) maps injectively to alpha, this proves the uniform a^o(1) estimate for the irreducible case as well.

## 3. Final inequality

For every pattern there are at most 24 integral curve components (Davies Lemma 8.1). Degree one and two contribute a^o(1) by the main draft. Degree three was just treated. On each degree >=4 component use the coefficient-uniform affine curve bound of Castryck, Cluckers, Dittmann and Nguyen in the original box of side 3H, giving a^o(1) H^(1/4). It applies uniformly to these bounded-degree curves and is Davies equation (27). [Primary research paper](https://arxiv.org/abs/1904.13109)

Consequently T << a^o(1) X^4 (1+H^(1/4)). Since H>=1 and (1) holds, this gives

    T^(1+40+3/4) << a^(12+1/4+o(1)),   hence T << a^(49/167+o(1)).

The same bound holds for T<a^(2/7) and survives the dyadic sum. The 37/126 proof is independent of this refinement. [Davies](https://hexagonmath.org/2610.00588v1) [Wongkew](https://msp.org/pjm/1993/159-1/p10.xhtml)
