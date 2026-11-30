"""Written by an AI model, not read by a person.

W-6: polynomial (function-field) 3x3 magic squares of squares whose centre root has at most three distinct roots.

Setting (see MOONSHOT_WILD.md, section W-6).  Roots of the nine cells are binary forms of degree d over C.
For the four lines through the centre, x_k^2 + y_k^2 = 2 e^2, so A_k = x_k + i y_k, B_k = x_k - i y_k satisfy
A_k B_k = 2 e^2 and alpha_k = x_k^2 - e^2 = (A_k^2 + B_k^2)/4.  If e = s^a t^b w^c (w = s + t; any three points of
the line are projectively equivalent to 0, infinity, -1), then A_k = c_k M_k with M_k a monomial in s, t, w dividing
e^2, of degree d, and alpha_k = p_k M_k^2 + q_k M_k'^2 with M_k' = e^2/M_k and p_k q_k = 1/4.
The magic conditions are   (1) alpha_1 + alpha_2 = alpha_3,   (2) alpha_1 - alpha_2 = alpha_4.

This script enumerates, for every exponent pattern (a, b, c) with a >= b >= c >= 0, a + b + c <= DMAX, every
4-tuple of types (M_1, ..., M_4) (types up to M <-> M'), computes the exact null space of the linear system (1), (2)
in (p_1, q_1, ..., p_4, q_4) over Q, and decides by a Groebner basis over Q (sympy) whether the null space contains
a point with p_k q_k = 1/4 for all k and alpha_k != 0 for all k.  A 4-tuple of types all equal to the self-dual
type M = e gives only the constant solutions (all cells proportional to e^2) and is skipped.
It also solves (1) alone (seven squares: three lines through the centre) as a positive control: there the
solutions p_2 = omega p_1 (omega a primitive cube root of unity) must be found whenever the three types are equal
and not self-dual.

Run from the repository root:  python3 -I experiments/research-pairing/moonshot_wild/w6_function_field.py
Needs sympy only.  Run time about 1 to 3 minutes.  Deterministic.  Last line: "# matches" or "# DIFFERS".
"""
import sys
from fractions import Fraction
from itertools import product
import sympy as sp

DMAX = 6


def poly_mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def mono_coeffs(i, j, l, deg):
    """coefficients (in s, with t = 1) of s^i t^j (s+1)^l, padded to length deg+1"""
    assert i + j + l == deg
    p = [0] * i + [1]
    for _ in range(l):
        p = poly_mul(p, [1, 1])
    return p + [0] * (deg + 1 - len(p))


def nullspace(rows, ncols):
    """exact null space over Q of the matrix with the given rows (lists of ints)"""
    M = [[Fraction(x) for x in r] for r in rows]
    piv = []
    r = 0
    for c in range(ncols):
        pr = None
        for k in range(r, len(M)):
            if M[k][c] != 0:
                pr = k
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        inv = 1 / M[r][c]
        M[r] = [x * inv for x in M[r]]
        for k in range(len(M)):
            if k != r and M[k][c] != 0:
                f = M[k][c]
                M[k] = [x - f * y for x, y in zip(M[k], M[r])]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        v = [Fraction(0)] * ncols
        v[f] = Fraction(1)
        for k, c in enumerate(piv):
            v[c] = -M[k][f]
        basis.append(v)
    return basis


def types_for(a, b, c):
    d = a + b + c
    out = []
    seen = set()
    for i in range(0, 2 * a + 1):
        for j in range(0, 2 * b + 1):
            l = d - i - j
            if 0 <= l <= 2 * c:
                dual = (2 * a - i, 2 * b - j, 2 * c - l)
                if dual in seen:
                    continue
                seen.add((i, j, l))
                out.append((i, j, l))
    return out


def solve_case(abc, typs, signs_list):
    """typs: tuple of types, one per k.  signs_list: list of equations, each a dict k -> sign.
    Returns list of solution descriptions (empty if none)."""
    a, b, c = abc
    d = a + b + c
    K = len(typs)
    cols = []
    for (i, j, l) in typs:
        cols.append(mono_coeffs(2 * i, 2 * j, 2 * l, 2 * d))
        cols.append(mono_coeffs(4 * a - 2 * i, 4 * b - 2 * j, 4 * c - 2 * l, 2 * d))
    rows = []
    for eq in signs_list:
        for deg in range(2 * d + 1):
            row = [0] * (2 * K)
            for k, sg in eq.items():
                row[2 * k] = sg * cols[2 * k][deg]
                row[2 * k + 1] = sg * cols[2 * k + 1][deg]
            rows.append(row)
    N = nullspace(rows, 2 * K)
    if not N:
        return None
    # every coordinate must be not identically zero on N
    for col in range(2 * K):
        if all(v[col] == 0 for v in N):
            return None
    cs = sp.symbols('c0:%d' % len(N))
    coords = [sum(sp.Rational(v[col].numerator, v[col].denominator) * cs[n] for n, v in enumerate(N))
              for col in range(2 * K)]
    eqs = [sp.expand(coords[2 * k] * coords[2 * k + 1] - sp.Rational(1, 4)) for k in range(K)]
    extra = []
    for k, (i, j, l) in enumerate(typs):
        if (i, j, l) == (a, b, c):  # self-dual: alpha_k = (p_k + q_k) e^2 must be non-zero
            z = sp.Symbol('z%d' % k)
            eqs.append(sp.expand(z * (coords[2 * k] + coords[2 * k + 1]) - 1))
            extra.append(z)
    G = sp.groebner(eqs, *cs, *extra, order='lex', domain=sp.QQ)
    if list(G.exprs) == [1]:
        return None
    return (len(N), [str(g) for g in G.exprs])


def main():
    out = []
    P = out.append
    P("W-6 function-field search; DMAX = %d" % DMAX)
    ok = True
    total_quads = 0
    total_sol_nine = 0
    control_expected = 0
    control_found = 0
    seven_other = []
    patterns = [(a, b, c) for a in range(1, DMAX + 1) for b in range(0, a + 1) for c in range(0, b + 1)
                if a + b + c <= DMAX and a + b + c >= 1]
    for abc in patterns:
        a, b, c = abc
        typs = types_for(a, b, c)
        sd = (a, b, c)
        nq = 0
        nsol = 0
        # nine squares: equations (1) and (2)
        for q in product(typs, repeat=4):
            if all(t == sd for t in q):
                continue
            nq += 1
            res = solve_case(abc, q, [{0: 1, 1: 1, 2: -1}, {0: 1, 1: -1, 3: -1}])
            if res is not None:
                nsol += 1
                P("  NINE-SQUARE SOLUTION pattern %s types %s nullity %d GB %s" % (abc, q, res[0], res[1]))
        total_quads += nq
        total_sol_nine += nsol
        # seven squares (control): equation (1) alone
        n7 = 0
        n7sol = 0
        n7eq = 0
        n7eqsol = 0
        for q in product(typs, repeat=3):
            if all(t == sd for t in q):
                continue
            n7 += 1
            res = solve_case(abc, q, [{0: 1, 1: 1, 2: -1}])
            equal = (q[0] == q[1] == q[2])
            if equal:
                n7eq += 1
            if res is not None:
                n7sol += 1
                if equal:
                    n7eqsol += 1
                else:
                    seven_other.append((abc, q, res))
        control_expected += n7eq
        control_found += n7eqsol
        P("pattern e = s^%d t^%d w^%d (d = %d): %d types; nine squares: %d type 4-tuples, %d with a solution; "
          "seven squares: %d type triples, %d with a solution (%d of the %d equal-type triples)"
          % (a, b, c, a + b + c, len(typs), nq, nsol, n7, n7sol, n7eqsol, n7eq))
    P("")
    P("total type 4-tuples examined (nine squares): %d; with a solution: %d" % (total_quads, total_sol_nine))
    P("control (seven squares, three equal non-self-dual types must be soluble): %d of %d found"
      % (control_found, control_expected))
    P("seven squares, type triples not all equal with a solution: %d" % len(seven_other))
    for abc, q, res in seven_other[:40]:
        P("  pattern %s types %s nullity %d GB %s" % (abc, q, res[0], res[1]))
    ok = (total_sol_nine == 0) and (control_found == control_expected) and control_expected > 0
    P("# matches" if ok else "# DIFFERS")
    print("\n".join(out))


if __name__ == "__main__":
    main()
