# A uniform exponent 37/126 for finite Pierce expansions

Private referee draft, 28 November 2026. This is a proposed proof, dependent on specified results of Jason Davies. Its new arguments have not been formally verified. For every fixed epsilon > 0 it gives

    max_{0 < b < a} P(a,b) <<_epsilon a^(37/126 + epsilon).

Here b_0=b, b_{i+1}=a mod b_i, and P is the number of positive terms. The exponent is 0.29365079365079365, compared with Davies's 0.2941336553. The exponent 5/17 is 0.2941176471. The result concerns an upper bound, with no conclusion about payment of the sponsor's discretionary prize.

## 1. Starting inputs and notation

Use the definitions and results in J. Davies, *Hankel determinants and the length of finite Pierce expansions*, version 1, 27 October 2026. The local copies are davies.pdf and its plain-text extraction davies.txt. [Preprint](https://hexagonmath.org/2610.00588v1)

Fix a run of T consecutive remainders in [A,2A), put K=a/A, and write q_i=floor(a/b_i). Davies Lemma 2.1 gives strictly increasing q_i. A loss a^o(1) means O_eta(a^eta) for every eta>0. It suffices to handle T >= a^(2/7) and sufficiently large a. Since T distinct positive integer quotients are at most K, we have T <= K. Set H=floor(80K/T)+1, so H is comparable to K/T. Discard the final twelve states and starts whose next ten increments include an increment larger than H. Their number is at most 12+10K/H, by telescoping all increments in the run. For sufficiently large T at least T/2 starts survive. All ensuing arguments of Davies at an individual good start require only his specified number of bounded increments, not the numerical constant in H. The retained starts meet those hypotheses with our H. We call them good below.

At a good start i let q=q_i, s_j=q_{i+j}-q, k_j=s_{j+1}-s_j, d_j=b_{i+j}-b_{i+j+1}, r_j=s_{j+1}^2-s_j^2+k_{j+1}. Write vectors over j=0,...,4. Let p be the ten ordered three-column minors of the matrix with rows d,k,r; it is nonzero by Davies Theorem 6.2 and Section 7.6. Define, up to fixed absolute factors,

    X = C A^4 H^6/a^3,       S = C A^3 H^3/a^2,       Y = C A^5 H^10/a^4.

Take C large enough to dominate the constants in Davies Proposition 7.8 and Lemma 8.8 and to make X>=1. We have K/4<q<=K. The window drop bound (Davies Proposition 5.1) gives A >= T^2 a^-o(1), up to an absolute factor. Substitution gives

    H,S << a^(1+o(1))/T^3,    X << a^(3+o(1))/T^10,    Y << a^(6+o(1))/T^20.       (1)

Also H^2 is comparable to X T^4/a. Thus H >> sqrt(X) for the T under consideration. Since T>=a^(2/7), (1) gives X <= a^(1/7+o(1)) and hence T >> sqrt(X). Bounded X may be included by enlarging constants throughout.

The ten-vector p, including its common factor, is the pattern. Davies Lemma 8.1 and Section 8.1 place the distinct triples (s_1,s_2,s_3) of starts with a fixed pattern on at most 24 integral curves over Q in affine three-space, of total degree <=24. Here and below any overlaps only increase an upper bound. Distinct starts on the same orbit with the same pattern have distinct triples. The following are the only further arithmetic-geometry inputs from his paper.

* His Lemma 8.6, first assertion, counts at most a^o(1) X^4 exceptional patterns. This assertion holds without his inequality (22).
* His Lemma 8.3 bounds starts on any nonretained component by O(1). His Corollary 8.5 makes the degree of every nonexceptional component even.
* On a retained nonexceptional component of degree >=4, his Lemmas 8.8 and 8.13 with m=n=1 and the uniform affine curve point bound (his (27)) give at most a^o(1) max(1,H,S,Y)^(1/17) starts. Those lemmas do not assume (22). The use of (22) in Proposition 8.14 concerns exceptional lines. We handle them separately below. On any integral component of degree >=3 the original node box and (27) give a^o(1) H^(1/3) starts.
* At a good start Q=q and B=b_i are rational functions of the free nodes, of bounded degree and coefficient heights a^O(1). Explicitly, with the cofactors c_0,c_1,c_2 of his Section 8.2 they are (c_1-c_2)/(c_1-c_0) and a c_0(c_1-c_0)/(c_1^2-c_0 c_2). Their denominators are nonzero at every good start. These facts precede the retained-component restriction. All coefficients are obtained by a bounded number of operations from pattern ratios with integer numerators and denominators O(X^2), and the integer a. The same holds for s_4,s_5, which are linear functions of the free nodes. At these starts the first four drops obey
     
      d_3 = rho d_0 - phi d_1 - chi d_2,                                      (2)

  with fixed rational coefficients for the pattern, by Davies Lemma 7.1.

## 2. The archimedean restriction on integer patterns

For the five adjacent intervals let D_r=(s_{j+1}^r-s_j^r)_{j=0}^4. Let W(s) be the wedge D_1 ^ D_2 ^ D_3, with the usual Euclidean metric on the ten exterior coordinates. For six distinct increasing nodes W is nonzero. Indeed an affine combination of the first three positive powers whose adjacent differences all vanish would be constant at six distinct nodes, hence constant identically.

**Approximation lemma.** Uniformly at good starts,

    || (q^4/a) p - W(s) || << H^6 (1/H + H/q).                                (3)

The row permutation used here moves the first row to the end, preserving the sign. To see the error including its independence of the smallest gap, let t=s_j, u=s_{j+1}, v=s_{j+2}. Back substitution of the division identities through four quotients followed by expansion at q=infinity gives, for 0<=j<=5,

    b_{i+j}/a = 1/q - (t+1)/q^2 + (t^2+t+u+1)/q^3
      - (t^3+t^2+tu+u^2+t+u+v+1)/q^4 + O(H^4/q^5).                           (4)

Indeed the four summands before expansion are the alternating reciprocals of the successive prefix products of q+s_l. The residual term after four substitutions has absolute value at most q^-5 since b_{i+j+4}/a<=1/q. All nodes appearing are O(H), nonnegative, and H/q << 1/T. Expanding each reciprocal by the finite geometric identity proves the uniform error. Subtracting two adjacent expansions makes the coefficient of q^-2 equal k_j and that of q^-3 equal -(r_j+k_j). The coefficient of q^-4 is D_{3,j}+O(H^2). Consequently after row elimination the last row equals D_3+O(H^2+H^4/q); the middle row r equals D_2+O(H), and k=D_1. The row size bounds H,H^2,H^3 and multilinearity give (3).

Set V to be the closure in the real Grassmannian of the planes spanned by D_1,D_2,D_3 for strictly increasing nodes starting at zero. This is a fixed semialgebraic set of dimension <=4. Divide all five positive gaps by their sum, obtaining four free variables in the open simplex; scaling preserves the plane. The matrix entries on this simplex are polynomials and the Plucker coordinates define a rational map. Its Zariski closure over C also has dimension <=4. The orthogonal complements form a family V* in Gr(2,5) of the same dimension. In particular no uniform inverse to the node parametrization is required.

For ||p|| > X^(9/10) we obtain from (3) a projective distance O(X^(1/10)(1/H+1/T)) = O(X^-2/5) to V. Here aH^6/q^4 << X, H/q << 1/T, and H,T >> sqrt(X). Explicitly the absolute discrepancy from (a/q^4)W is at most C X(1/H+1/T). Relative to ||p|| it is small for large X; normalization, or sign-independent projective distance, costs an absolute factor. This is valid even if the moment determinant is much smaller than H^6. The small-||p|| range has O(a^o(1) X^(9/2)) patterns by Davies Proposition 7.9 with height X^(9/10). This split is essential near the singular boundary of the normalized node simplex.

**Lattice tube lemma.** Fix a complex algebraic family V* of 2-planes in dimension five of dimension at most four, defined over R. In a dyadic primitive covolume range h<=height<2h, the number of primitive rational 2-planes at projective distance <= C h^-1/4 from its real locus is O(h^(9/2) log^2(2h)). Constants can depend on the fixed variety and C. Covolume is the Euclidean norm of the primitive two-vector.

Proof. For each plane take a two-dimensional Gauss-reduced basis u,v of its intersection with Z^5. Write U,V_0 for dyadic sizes of ||u||,||v||. Then U <= O(V_0), U V_0 is comparable to h, and |u.v|<=||u||^2/2. The latter projection condition and ||u||<=||v|| imply sin(angle(u,v))>=sqrt(3)/2. If U<=h^1/4 there are O(U^5) choices for u. Choose a largest coordinate of u. For fixed other four coordinates of v there are O(1+U) choices for the last, by the projection condition. Thus at most O(U^6 V_0^4)=O(h^4 U^2)=O(h^(9/2)) pairs occur in this range.

For U>=h^1/4 use scaled coordinates (u/U,v/V_0) in a fixed box of R^10. The algebraic closure of ordered independent pairs spanning a member of V* has complex dimension <=8: the frame fiber is GL(2), of dimension four. This closure is a single fixed algebraic set (possibly reducible), independent of U,V_0,h. A plane within distance delta<=C h^-1/4 of a real member has its two scaled vectors within O(delta) of this frame set. Orthogonal projection to the nearby real plane moves bounded vectors by O(delta) and preserves independence for small delta, because of the uniform angle bound. The comparison of projection distance with projective Plucker distance is uniform, for example by principal angles: the absolute inner product of unit Plucker vectors is the product of their principal-angle cosines. Small h is absorbed by constants.

Each scaled lattice pair has a disjoint half-open rectangular grid cell of volume U^-5 V_0^-5 and diameter O(1/U+1/V_0)=O(h^-1/4). These cells are contained in the O(h^-1/4) tube about the real algebraic frame closure in a fixed ball. That tube has volume O(h^-1/2), by Wongkew's tube theorem in codimension at least two; the complex dimension bound also bounds the dimension of the real locus. Thus the number of cells is O((U V_0)^5 h^-1/2)=O(h^(9/2)). Sum the logarithmically many dyadic choices. The argument uses existence of a close *real* plane, provided here directly by the actual node vector. [R. Wongkew, Pacific J. Math. 159 (1993), 177-184](https://doi.org/10.2140/pjm.1993.159.177)

The primitive integral dual wedge of p is its integral Hodge dual divided by g=gcd(p). Its norm h_0=||p||/g is the covolume of the saturated dual lattice, by the primitive basis extension theorem (or Smith normal form). Since h_0 << X/g and the distance O(X^-2/5) is O(h_0^-1/4), the lemma counts each primitive shell. There are at most two signs for an oriented primitive wedge. Sum the dyadic shells up to O(X/g), then all g<=O(X); the convergent sum of g^(-9/2) absorbs the common factors. Together with the small-pattern count this proves

    number of actual patterns in the window << a^o(1) X^(9/2).                 (5)

## 3. Uniform bound for all lines and conics

**Parameter lemma.** Suppose a component, or the curve containing the starts in question, has its node triples given injectively by rational polynomials in an integer parameter t of bounded degree and coefficient height <=a^C, with |t|<=a^C. Then the component contains a^o(1) good starts. The bound is uniform at fixed degree and C.

Pull Q,B of Section 1 back to t. They are rational functions of bounded degree and height a^O(1) wherever a good start occurs. A denominator identically zero permits no such point. For a reduced nonpolynomial R=N/D in Q(t), clear scalar denominators to get coprime over Q integer polynomials of height a^O(1). Cancelling common factors preserves such a bound by the fixed-degree polynomial factor bound (or the subresultant algorithm). A nonzero integer resultant L of absolute value <=a^O(1) belongs to (N,D) in Z[t]. If R(t) is an integer and D(t) is nonzero, then D(t) divides L. Each of the at most 2 tau(|L|) signed divisors has at most deg D inverse images among integer t. This also holds for constant nonzero N. If Q or B is nonpolynomial this already proves the claim.

Otherwise define polynomial B_0=B, Q_j=Q+s_j, B_{j+1}=a-Q_j B_j for 0<=j<=3, and D_j=B_j-B_{j+1}. At an actual start these are exactly the quotients, remainders and drops. If any of Q_0,...,Q_3 is constant, at most one start is possible since q_{i+j} strictly increases with i for fixed j. If B_0 is identically zero no start is possible. Otherwise every Q_j is nonconstant and the recurrence gives deg B_{j+1}=deg Q_j+deg B_j>deg B_j. It follows that the polynomials D_0,...,D_3 have strictly increasing degrees. Thus D_3-rho D_0+phi D_1+chi D_2 is a nonzero polynomial of bounded degree. All allowed t are roots by (2), so there are O(1). The argument only uses identities evaluated at actual points.

A rational line with at least two such triples is parametrized by a coordinate that differs between the two triples. Its other coordinates are affine in that integer coordinate with rational coefficients of height O(a^2), by interpolation. Apply the parameter lemma.

An integral conic with fewer than five distinct good triples contributes O(1). A conic integral over Q but not geometrically integral has at most one rational point, the intersection of its two conjugate lines. Otherwise the five triples determine a rational plane, using any three and their cross product, of height a^O(1). Drop a coordinate whose plane coefficient is nonzero to identify this plane with A^2. The projected irreducible conic admits an integer equation

    A_2 x^2+B_2 xy+C_2 y^2 + D x+E y+F=0

with coefficients <=a^O(1). For example interpolate the six monomials at the five distinct points. The kernel is one-dimensional, by Bezout since a different conic would have at most four common points. Its cofactor vector has the requisite bound. After an integer linear change with bounded coefficients we may take A_2 nonzero: one of (1,0),(0,1),(1,1) has nonzero quadratic evaluation. Write

    Delta=B_2^2-4 A_2 C_2,   L=2 B_2 D-4 A_2 E,   M=D^2-4 A_2 F,
    t=2 A_2 x+B_2 y+D,      t^2=Delta y^2+L y+M.

If Delta=0 then L is nonzero, since otherwise a rational point would factor the equation over Q. Hence y=(t^2-M)/L and x=(t-B_2 y-D)/(2A_2); the dropped coordinate is rational affine in x,y. This supplies the integer parameter and all height bounds of the parameter lemma.

If Delta is nonzero put U=2 Delta y+L and V=2t. Then

    U^2-Delta V^2 = N,      N=L^2-4 Delta M.

The linear map to (U,V) is injective. N is nonzero, since N=0 would factor the conic geometrically into lines. All quantities have height a^O(1), including both unknowns. If Delta is a square, factor the equation over Z and use the divisor bound on N. Otherwise write Delta=c^2 D_0 with D_0 squarefree and work in the maximal order of Q(sqrt(D_0)). The algebraic integer alpha=U+c V sqrt(D_0) has norm N, so (alpha) divides (N). For each rational prime power p^e exactly dividing |N| there are at most (2e+1)^2 choices of exponents above p; their product is at most tau(|N|)^4. For a fixed principal ideal its generators differ by units. There are at most six roots of unity in a quadratic field. In a real quadratic field absolute values greater than one of units are bounded away from one uniformly: a nontrivial such value is at least the golden ratio, by its integer trace and norm +/-1. Both embeddings of alpha have absolute value <=a^O(1), hence also >=a^-O(1). The log absolute values of distinct units modulo sign are separated by at least log((1+sqrt(5))/2), so a fixed ideal contributes O(log(2a)) generators in this box. In an imaginary quadratic field all units are roots of unity. The equation has a^o(1) solutions in either case. This proves the uniform bound for all conics, including exceptional and nonretained ones.

## 4. Final balance

There are at least T/2 good starts. Use (5) for low-degree components and retained nonexceptional components of degree >=4. For exceptional components of degree >=3 use Davies's unconditional exceptional count X^4 a^o(1) and his uniform affine point bound. With B_*=max(1,H,S,Y) we obtain

    T << a^o(1) { X^(9/2) [1 + B_*^(1/17)] + X^4 H^(1/3) }.                  (6)

All degrees are bounded absolutely. Substituting (1), the exponents for T from the constant, H or S, Y, and exceptional terms are respectively

    27/92,    461/1570,    471/1604,    37/126.

For example the exceptional term gives T^42 << a^(37/3+o(1)). The maximum is 37/126. Runs shorter than a^(2/7) satisfy the same bound. There are O(log a) nonempty dyadic windows in a single orbit, so summation gives the stated uniform estimate. No assertion about a superlogarithmic lower bound or the conjectural log-squared upper bound follows from this argument.

## 5. Separately checkable fallback

The moment-plane and lattice-tube proof alone, with *unchanged* handling of lines and conics from Davies Proposition 8.14, gives 5/17. The exceptional term X^4 H^(1/2) and his failure-of-(22) bound T^17 << a^(5+o(1)) are unchanged. On the intervals satisfying (22) the X^5 counts in that proposition become (5); the three resulting exponents are strictly less than 5/17. This fallback does not use Section 3.

Conversely the low-degree lemma is independent of the tube lemma. A positive prize assessment would require independent mathematical verification and the sponsor's decision that this quantitative improvement meets his wording. [Shallit's US$200 offer, MathOverflow 164129](https://mathoverflow.net/questions/164129/improving-known-bounds-for-pierce-expansions-cash-prize)
