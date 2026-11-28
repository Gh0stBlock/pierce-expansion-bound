"""Independent exact checks for the frozen November 28 Pierce referee draft."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path
import hashlib


def det(a):
    if not a:
        return 1
    return sum((-1)**i * x * det([row[:i] + row[i+1:] for row in a[1:]])
               for i, x in enumerate(a[0]))


def minor(m, cols):
    return det([[row[c] for c in cols] for row in m])


def wedge(rows):
    return [minor(rows, cols) for cols in combinations(range(5), 3)]


def moment_matrix(nodes):
    return [[v**r-u**r for u,v in zip(nodes, nodes[1:])] for r in (1,2,3)]


def check_dimension():
    nodes = [0,1,2,3,4,5]
    m = moment_matrix(nodes)
    piv = (0,1,2)
    denom = minor(m,piv)
    jac = []
    for j in range(1,5):
        dm = [[r*(int(l+1==j)*nodes[l+1]**(r-1) - int(l==j)*nodes[l]**(r-1))
               for l in range(5)] for r in (1,2,3)]
        def diff(cols):
            return sum(minor(m[:i]+[dm[i]]+m[i+1:], cols) for i in range(3))
        entries = []
        for cols in combinations(range(5),3):
            entries.append(F(diff(cols)*denom-minor(m,cols)*diff(piv),denom**2))
        jac.append(entries)
    cols = next(c for c in combinations(range(10),4) if minor(jac,c))
    idx = list(combinations(range(5),3))
    print('four-dimensional chart:',[idx[i] for i in cols], 'Jacobian minor',minor(jac,cols))


def check_series():
    # Formal multivariate Laurent expansion in z=1/q to z^4.
    # Evaluate its finite coefficients on a unisolvent grid for t,u,v,w.
    for t,u,v,w in product(range(4),repeat=4):
        nodes = (t,u,v,w)
        coeff = [0]*5
        term = [1,0,0,0,0]
        for size,width in enumerate(nodes,1):
            term = [0]+[sum(term[j]*(-width)**(h-j) for j in range(h+1)) for h in range(4)]
            for power in range(5):
                coeff[power] += (-1)**(size-1)*term[power]
        expected = [0,1,-(t+1),t*t+t+u+1,-(t**3+t*t+t*u+u*u+t+u+v+1)]
        assert coeff == expected
    print('reciprocal series:',4**4,'unisolvent evaluations (each variable degree <= 3)')


def check_orbits():
    checked = 0
    for a in range(2,301):
        for b in range(1,a):
            bs=[]; qs=[]
            while b:
                bs.append(b)
                qr,b = divmod(a,b)
                qs.append(qr)
            for i in range(len(bs)-8):
                k = [qs[i+j+1]-qs[i+j] for j in range(7)]
                d = [bs[i+j]-bs[i+j+1] for j in range(5)]
                s = [qs[i+j]-qs[i] for j in range(6)]
                m = moment_matrix(s)
                r = [x+y for x,y in zip(m[1],k[1:])]
                p = wedge([d,k[:5],r])
                assert p[0] > 0
                # Cofactor relation on columns 0,...,3; compare exact signs with (2).
                pp = dict(zip(combinations(range(5),3),p))
                n0,n1 = pp[0,1,2],pp[1,2,3]
                phi,chi = pp[0,2,3],-pp[0,1,3]
                assert n0*d[3] == n1*d[0]-phi*d[1]-chi*d[2]
                checked+=1
    assert checked
    print('orbit cofactor signs:',checked,'starts for all dividends <= 300')


def check_conics():
    cases = 0
    for A,B,C,D,E in product((-2,-1,1,2),repeat=5):
        for x,y in [(-2,1),(0,0),(1,-3),(2,4)]:
            f = -(A*x*x+B*x*y+C*y*y+D*x+E*y)
            disc=B*B-4*A*C
            ell=2*B*D-4*A*E
            m=D*D-4*A*f
            t=2*A*x+B*y+D
            assert t*t == disc*y*y+ell*y+m
            assert (2*disc*y+ell)**2 - disc*(2*t)**2 == ell*ell-4*disc*m
            cases+=1
    print('integral conic identity checks:',cases)


def check_exponents():
    def exponent(x,h=F(0),y=F(0)):
        return (3*x+h+6*y)/(1+10*x+3*h+20*y)
    x=F(9,2)
    terms = [exponent(x),exponent(x,F(1,17)),exponent(x,y=F(1,17)),exponent(F(4),F(1,3))]
    assert terms == [F(27,92),F(461,1570),F(471,1604),F(37,126)]
    assert max(terms)==F(37,126)<F(732,2491)<F(5,17)
    assert exponent(F(4),F(1,2))==F(5,17)
    print('window exponents:',*[str(t) for t in terms])
    print('margin above next term:',max(terms)-max(terms[:-1]))


if __name__ == '__main__':
    manuscript = Path(__file__).with_name('proof.md')
    digest = hashlib.sha256(manuscript.read_bytes()).hexdigest()
    if digest != '3715868c82b4ae0c5e2906d9afb8ff8942a4fb3f2188d931fe9e4d63ca002b36':
        raise ValueError('Manuscript checksum mismatch')
    print('Manuscript SHA-256', digest)
    check_series()
    check_dimension()
    check_orbits()
    check_conics()
    check_exponents()
