"""Exact checks for the frozen 49/167 Pierce supplement, using only the standard library."""
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from math import gcd
from pathlib import Path

from verify import det


def multiply(matrix, vector):
    return [sum(a * b for a, b in zip(row, vector)) for row in matrix]


def monomials(u, v):
    return [u**3, u*u*v, u*v*v, v**3]


def check_norm():
    count = 0
    for A, B, C, E in product(range(-2, 3), repeat=4):
        if A == 0:
            continue
        for u, v in product(range(-3, 4), repeat=2):
            # Matrix of multiplication by Au - theta*v in the integral power basis.
            matrix = [[A*u, 0, v*A*A*E], [-v, A*u, v*A*C], [0, -v, A*u+v*B]]
            assert det(matrix) == A*A*multiply([[A, B, C, E]], monomials(u, v))[0]
            count += 1
    return count


def secant_forms(p, q):
    # Two linear equations defining the span of the two projective points.
    def skew(i, j):
        return p[i]*q[j] - p[j]*q[i]
    i, j = next((i, j) for i, j in combinations(range(4), 2) if skew(i, j))
    forms = []
    for k in range(4):
        if k in (i, j):
            continue
        row = [0]*4
        row[i], row[j], row[k] = skew(j, k), skew(k, i), skew(i, j)
        forms.append(row)
    return forms


def normalized_pair(u, v):
    divisor = gcd(u, v)
    assert divisor
    if u < 0 or (u == 0 and v < 0):
        divisor = -divisor
    return (u//divisor, v//divisor)


def reconstruct_conditions(z, uv):
    row = monomials(*uv)
    for j in range(1, 4):
        result = [0]*16
        result[:4] = [-z[j]*x for x in row]
        result[4*j:4*j+4] = [z[0]*x for x in row]
        yield result


def kernel_generator(rows):
    """Find the single kernel line by exact Gauss-Jordan elimination."""
    reduced = [[Fraction(x) for x in row] for row in rows]
    pivots = []
    for col in range(16):
        i = len(pivots)
        pivot = next((k for k in range(i, len(rows)) if reduced[k][col]), None)
        if pivot is None:
            continue
        reduced[i], reduced[pivot] = reduced[pivot], reduced[i]
        reduced[i] = [x/reduced[i][col] for x in reduced[i]]
        for k in range(len(rows)):
            if k != i and reduced[k][col]:
                coeff = reduced[k][col]
                reduced[k] = [x-coeff*y for x, y in zip(reduced[k], reduced[i])]
        pivots.append(col)
    assert len(pivots) == 15
    free = next(k for k in range(16) if k not in pivots)
    result = [0]*16
    result[free] = 1
    for i, col in enumerate(pivots):
        result[col] = -reduced[i][free]
    return result


def check_parametrization():
    charts = [
        [[0,0,0,1],[0,0,1,0],[0,1,0,0],[1,0,0,0]],
        [[2,1,-1,1],[0,2,1,0],[1,-1,0,3],[3,0,1,1]],
        [[1,0,-2,3],[1,3,1,0],[1,-2,-1,2],[2,2,-2,-2]],
    ]
    source = [(u,v) for v in range(1,6) for u in range(-7,8) if gcd(u,v) == 1]
    holdouts = divisibilities = 0
    for matrix in charts:
        assert det(matrix) != 0
        points = [multiply(matrix, monomials(*uv)) for uv in source]
        for z in points:
            assert det(matrix) % gcd(*z) == 0
            divisibilities += 1
        finite = [z for z in points if z[0] != 0]
        for i, j in [(0,1),(2,6),(8,11)]:
            forms = secant_forms(finite[i], finite[j])
            assert multiply(forms, finite[i]) == multiply(forms, finite[j]) == [0,0]
            remaining = [z for k,z in enumerate(finite) if k not in (i,j)]
            params = [normalized_pair(*multiply(forms, z)) for z in remaining]
            assert len(set(params)) == len(params)
            rows = [r for z, uv in zip(remaining[:7], params[:7]) for r in reconstruct_conditions(z, uv)]
            kernel = kernel_generator(rows)
            recovered = [kernel[k:k+4] for k in range(0,16,4)]
            assert det(recovered) != 0
            for z, uv in zip(remaining[7:], params[7:]):
                actual = multiply(recovered, monomials(*uv))
                assert all(actual[k]*z[0] == actual[0]*z[k] for k in range(4))
                holdouts += 1
    return 9, holdouts, divisibilities


def check_shears():
    u = [2, -1, 4, 1, 0]
    v = [1, 9, -1, 1, 8]
    def minors(w):
        return tuple(u[i]*w[j]-u[j]*w[i] for i,j in combinations(range(5), 2))
    pairs = [tuple(y+j*x for x,y in zip(u,v)) for j in range(-64,65)]
    assert any(minors(v)) and len(set(pairs)) == 129
    assert all(minors(w) == minors(v) for w in pairs)
    return len(pairs)


if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    digest = sha256((root/'refinement.md').read_bytes()).hexdigest()
    assert digest == '7ccc0cfb636c502a95a0f23aac5d42ff0f5a8bc658524b50ab374b5b55848484'
    assert sha256((root/'proof.md').read_bytes()).hexdigest() == '3715868c82b4ae0c5e2906d9afb8ff8942a4fb3f2188d931fe9e4d63ca002b36'
    print('supplement SHA-256', digest)
    print('multiplication norm identities', check_norm())
    print('secant reconstructions, held-out points, adjugate divisor checks', *check_parametrization())
    print('same-plane integral shears', check_shears())
    exponent = (12+Fraction(1, 4))/(41+Fraction(3, 4))
    assert Fraction(2,7) < exponent == Fraction(49,167) < Fraction(37,126)
    print('final exponent', exponent, 'gain against 37/126', Fraction(37,126)-exponent)
