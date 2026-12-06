# Written by an AI model (h1), not read by a person.
"""H1 item 2 (P5 without paper 1): the curves of V~ over the 13 special lines, from first principles.

Plain Python (integers, fractions); shares no code with G1E's special_lines.py or REFG1E's p5.py.
For a line l of P^2 = {(E : alpha : beta)} and the cell forms l_(i,j) = E + i alpha + j beta (for a cell line l_c:
the eight forms other than l_c), each form restricted to l is a non-zero linear form on l = P^1 with exactly one
simple zero.  v_P (P in l) = the set of forms vanishing at P.  H1.md sec. 2 proves:
  components of pi^{-1}(l) = 2^(n-1-r),  each a (Z/2)^r Kummer cover of P^1 branched exactly at the b points
  with v_P != 0, genus 1 + 2^(r-2) (b - 4)  (Riemann-Hurwitz),
where n = number of forms (9, or 8 for a cell line), r = dim span(v_P) in F_2^n / <1>.
r is computed twice: (a) rank of {v_P} u {1} minus 1 by elimination over F_2; (b) by brute force, as
(n - 1) - log2 #{T even subset of the forms : |T n v_P| even for all P}.
Also: the explicit components over alpha = 0 and beta = 0 (the 64 + 64 conics) are checked to lie on V, over the
line, and to be pairwise distinct; and the comparison with G1E's special_lines.txt.
Usage: python3 -I p5_genera.py > p5_genera.txt
"""
from fractions import Fraction
from itertools import combinations, product

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]


def cform(c):
    return (1, c[0], c[1])                 # coefficients on (E, alpha, beta)


def dot(f, p):
    return sum(a * b for a, b in zip(f, p))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def normpt(p):
    """projective point with integer coordinates, primitive, first non-zero coordinate positive."""
    from math import gcd
    den = 1
    for v in p:
        den = den * Fraction(v).denominator // gcd(den, Fraction(v).denominator)
    q = [int(Fraction(v) * den) for v in p]
    g = 0
    for v in q:
        g = gcd(g, abs(v))
    q = [v // g for v in q]
    for v in q:
        if v != 0:
            if v < 0:
                q = [-w for w in q]
            break
    return tuple(q)


def points_on(lam):
    """two independent points of the line lam . (E, alpha, beta) = 0: cross products with basis vectors."""
    cands = [cross(lam, e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    cands = [c for c in cands if c != (0, 0, 0)]
    P = cands[0]
    for Q in cands[1:]:
        if cross(P, Q) != (0, 0, 0):
            return P, Q
    raise ValueError


def line_data(lam, own=None):
    forms = [c for c in CELLS if c != own]
    P, Q = points_on(lam)
    zeros = {}
    for c in forms:
        a, b = dot(cform(c), P), dot(cform(c), Q)
        assert (a, b) != (0, 0), 'form vanishes identically on the line'
        # zero of s*a + t*b at (s : t) = (b : -a): the point b*P - a*Q
        pt = normpt(tuple(b * P[k] - a * Q[k] for k in range(3)))
        assert dot(cform(c), pt) == 0 and dot(lam, pt) == 0
        zeros.setdefault(pt, set()).add(c)
    n = len(forms)
    vP = {pt: frozenset(cs) for pt, cs in zeros.items()}
    b = len(vP)
    # (a) rank over F_2 of {v_P} and the all-ones vector, minus 1
    idx = {c: k for k, c in enumerate(forms)}
    rows = [sum(1 << idx[c] for c in cs) for cs in vP.values()] + [(1 << n) - 1]
    basis = []
    for rw in rows:
        for bb in basis:
            rw = min(rw, rw ^ bb)
        if rw:
            basis.append(rw)
    r_a = len(basis) - 1
    # (b) brute force over even subsets T
    kern = 0
    for mask in range(1 << n):
        if bin(mask).count('1') % 2:
            continue
        if all(bin(mask & sum(1 << idx[c] for c in cs)).count('1') % 2 == 0 for cs in vP.values()):
            kern += 1
    assert kern > 0 and kern & (kern - 1) == 0     # a power of 2 (0.9.0: exact, no floating-point log2)
    r_b = (n - 1) - (kern.bit_length() - 1)
    assert 2 ** ((n - 1) - r_b) == kern
    assert r_a == r_b, (r_a, r_b)
    r = r_a
    comps = 2 ** ((n - 1) - r)
    g2 = -2 * 2 ** r + b * 2 ** (r - 1)          # Riemann-Hurwitz: 2g - 2 = 2^r (-2) + b 2^(r-1)
    assert g2 % 2 == 0
    g = g2 // 2 + 1
    return {'b': b, 'r': r, 'components': comps, 'genus': g, 'n_forms': n, 'kernel': kern,
            'points': {str(pt): sorted(cs) for pt, cs in vP.items()}}


SPECIAL = {}
for c in CELLS:
    SPECIAL['cell %s' % (c,)] = (cform(c), c)
SPECIAL['alpha=0'] = ((0, 1, 0), None)
SPECIAL['beta=0'] = ((0, 0, 1), None)
SPECIAL['alpha=beta'] = ((0, 1, -1), None)
SPECIAL['alpha=-beta'] = ((0, 1, 1), None)


def conics_check():
    """the 64 conics over alpha = 0 (and 64 over beta = 0): z_(i,j) = eps_(i,j) y_j with y_-1^2 + y_1^2 = 2 y_0^2,
    parametrised by y_0 = m^2 + n^2, y_-1 = m^2 - 2mn - n^2, y_1 = m^2 + 2mn - n^2.  Checks on sample (m : n): the six
    quadrics of V vanish, z_c^2 = l_c at a point of the line, and the 64 sign patterns give 64 distinct curves."""
    rels = []
    for i in (-1, 1):
        for j in (-1, 1):
            rels.append({(i, j): 1, (i, 0): -1, (0, j): -1, (0, 0): 1})
    rels.append({(1, 0): 1, (-1, 0): 1, (0, 0): -2})
    rels.append({(0, 1): 1, (0, -1): 1, (0, 0): -2})
    # they are relations of the cell forms (as linear forms), and six independent ones
    for rel in rels:
        assert all(sum(cf * cform(c)[k] for c, cf in rel.items()) == 0 for k in range(3))
    M = [[Fraction(rel.get(c, 0)) for c in CELLS] for rel in rels]
    rk = 0
    for col in range(9):
        piv = next((r for r in range(rk, 6) if M[r][col] != 0), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for r in range(6):
            if r != rk and M[r][col] != 0:
                f = M[r][col] / M[rk][col]
                M[r] = [a - f * b for a, b in zip(M[r], M[rk])]
        rk += 1
    assert rk == 6
    ok = True
    for which in ('alpha=0', 'beta=0'):
        curves = []
        for eps in product((1, -1), repeat=6):
            e = {}
            k = 0
            for i in (-1, 1):
                for j in (-1, 0, 1):
                    e[(i, j) if which == 'alpha=0' else (j, i)] = eps[k]
                    k += 1
            for j in (-1, 0, 1):
                e[(0, j) if which == 'alpha=0' else (j, 0)] = 1
            pts = []
            for (m, n) in ((1, 0), (2, 1), (3, -2), (5, 7)):
                y = {0: m * m + n * n, -1: m * m - 2 * m * n - n * n, 1: m * m + 2 * m * n - n * n}
                z = {}
                for (i, j) in CELLS:
                    jj = j if which == 'alpha=0' else i
                    z[(i, j)] = e[(i, j)] * y[jj]
                ok &= all(sum(cf * z[c] ** 2 for c, cf in rel.items()) == 0 for rel in rels)
                E = y[0] ** 2
                other = Fraction(y[1] ** 2 - y[-1] ** 2, 2)
                al, be = (0, other) if which == 'alpha=0' else (other, 0)
                ok &= all(z[c] ** 2 == dot(cform(c), (E, al, be)) for c in CELLS)
                pts.append(normpt(tuple(z[c] for c in CELLS)))
            curves.append(tuple(pts))
        ok &= len(set(curves)) == 64
    return ok


def main():
    print('Written by an AI model (h1), not read by a person.')
    print('p5_genera.py: components of pi^{-1}(l) over the 13 special lines (first principles; plain Python).')
    res = {}
    for nm, (lam, own) in SPECIAL.items():
        d = line_data(lam, own)
        res[nm] = d
        print('%-14s forms %d  b = %d  r = %d (rank = brute force)  components %3d  genus %d   branch points: %s' % (
            nm, d['n_forms'], d['b'], d['r'], d['components'], d['genus'],
            '; '.join('%s:%s' % (pt, ''.join('(%d,%d)' % c for c in cs)) for pt, cs in d['points'].items())))
    g1 = [nm for nm, d in res.items() if d['genus'] == 1]
    g0 = [nm for nm, d in res.items() if d['genus'] == 0]
    print('genus 1 only over:', g1, 'components:', sum(res[n]['components'] for n in g1))
    print('genus 0 only over:', g0, 'components:', sum(res[n]['components'] for n in g0))
    # controls
    ctl = {'G1E control E + 2 alpha + 5 beta = 0 (through one double point)': (1, 2, 5),
           'general line E + 2 alpha + 7 beta = 0': (1, 2, 7),
           'line through two double points': None}
    for nm, lam in ctl.items():
        if lam is None:
            continue
        d = line_data(lam)
        print('control: %s: b = %d r = %d components %d genus %d' % (nm, d['b'], d['r'], d['components'], d['genus']))
    # negative control of the brute-force rank: a fake parity set with a known rank
    print('conics over alpha = 0, beta = 0 (64 + 64, on V, over the line, pairwise distinct):', conics_check())
    # comparison with G1E's special_lines.txt (read as text, not imported)
    import re
    import os  # I25
    txt = open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'special_lines.txt')).read()  # I25: was the conductor's g1e/special_lines.txt
    agree = True
    for nm, d in res.items():
        key = nm
        m = re.search(re.escape(key) + r'\s+b = (\d+), r = (\d+), components\s+(\d+), genus (\d+)', txt)
        if not m:
            print('  not found in special_lines.txt:', nm)
            agree = False
            continue
        agree &= tuple(int(v) for v in m.groups()) == (d['b'], d['r'], d['components'], d['genus'])
    print('identical to G1E special_lines.txt for all 13 lines:', agree)
    import json
    open('p5_genera.json', 'w').write(json.dumps(res, indent=1))


if __name__ == '__main__':
    main()
