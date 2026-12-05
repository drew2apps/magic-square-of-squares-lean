"""Written by an AI model (g1e), not read by a person.

special_lines.py -- P5: the curves of V~ over the 13 special lines (exact, F_2 linear algebra).

Uses Lemma lem:genera of the M3-12 paper (v3 tex, sec. 6): for a rational plane curve Gamma (not a cell line) with
normalisation phi: P^1 -> Gamma, v_P = (ord_P phi^* l_c mod 2)_c in F_2^9, b = #{P : v_P != 0},
r = dim span(v_P) in F_2^9/<1>: pi^{-1}(Gamma) has 2^(8-r) components, each of genus 1 + 2^(r-2)(b-4).
For a cell line l_c: the same with the eight other forms, F_2^8/<1>, 2^(7-r) components.

The 9 cell forms l_(i,j) = E + i*alpha + j*beta (i, j in {-1,0,1}); the four other special lines alpha = 0,
beta = 0, alpha = beta, alpha = -beta.  A line is parametrised by two points; orders of linear forms on a line
are 0 or 1 at a point (or infinite if the form vanishes on the line).
"""
from fractions import Fraction as F
from itertools import product

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]


def form(c):
    i, j = c
    return (1, i, j)                      # coefficients of (E, alpha, beta)


def ev(f, P):
    return sum(a * b for a, b in zip(f, P))


def rank_mod2(vecs, n):
    rows = [int(''.join(map(str, v)), 2) for v in vecs]
    r = 0
    basis = []
    for x in rows:
        for b in basis:
            x = min(x, x ^ b)
        if x:
            basis.append(x)
            r += 1
    return r


def line_data(P, Q, own=None):
    """Line through the points P, Q (in (E, alpha, beta)); own = the cell c if the line is the cell line l_c."""
    forms = [c for c in CELLS if c != own]
    # point at parameter (s : t) is s*P + t*Q; l_c(sP + tQ) = s l_c(P) + t l_c(Q): one zero (s:t) = (l(Q) : -l(P))
    zeros = {}
    for c in forms:
        a, b = ev(form(c), P), ev(form(c), Q)
        assert (a, b) != (0, 0), 'form vanishes on the line'
        z = (F(b), F(-a)) if a != 0 else (F(1), F(0))       # (s : t) normalised
        z = (F(1), z[1] / z[0]) if z[0] != 0 else (F(0), F(1))
        zeros.setdefault(z, []).append(c)
    vecs = []
    for z, cs in zeros.items():
        v = [1 if c in cs else 0 for c in forms]
        vecs.append(v)
    b = len(vecs)
    n = len(forms)
    # quotient by <1>: rank of span(v_P, 1) minus 1
    r = rank_mod2(vecs + [[1] * n], n) - 1
    comps = 2 ** ((7 if own else 8) - r)
    g2 = 2 ** r * (-2) + b * 2 ** (r - 1)       # 2g - 2
    g = F(g2 + 2, 2)
    return b, r, comps, g, sorted(len(cs) for cs in zeros.values())


def main():
    print('Written by an AI model (g1e), not read by a person.')
    lines = {}
    # cell lines: l_(i,j) = 0; two points on it
    for c in CELLS:
        i, j = c
        # points (E, alpha, beta) with E + i alpha + j beta = 0
        pts = [(-i, 1, 0), (-j, 0, 1), (0, j, -i)]
        pts = [q for q in pts if q != (0, 0, 0)]
        P, Q = pts[0], pts[1] if pts[1] != pts[0] else pts[2]
        lines['cell %s' % (c,)] = line_data(P, Q, own=c)
    lines['alpha=0'] = line_data((1, 0, 0), (0, 0, 1))
    lines['beta=0'] = line_data((1, 0, 0), (0, 1, 0))
    lines['alpha=beta'] = line_data((1, 0, 0), (0, 1, 1))
    lines['alpha=-beta'] = line_data((1, 0, 0), (0, 1, -1))
    for nm, (b, r, comps, g, mult) in lines.items():
        print('%-14s b = %d, r = %d, components %3d, genus %s   (forms vanishing at each branch point: %s)' % (
            nm, b, r, comps, g, mult))
    g1 = [nm for nm, d in lines.items() if d[3] == 1]
    print('special lines carrying components of genus 1: %s (%d components)' % (g1, sum(lines[n][2] for n in g1)))
    print('special lines carrying components of genus 0: %s' % [nm for nm, d in lines.items() if d[3] == 0])
    # controls: a line through one double point (b = 8, r = 7, genus 129) and a general line (b = 9, r = 8, one
    # component, genus 1 + 2^6 * 5 = 321)
    print('control, a line through one double point, E + 2 alpha + 5 beta = 0:', line_data((-2, 1, 0), (-5, 0, 1)))
    print('control, a general line, E + 2 alpha + 7 beta = 0:', line_data((-2, 1, 0), (-7, 0, 1)))


if __name__ == '__main__':
    main()
