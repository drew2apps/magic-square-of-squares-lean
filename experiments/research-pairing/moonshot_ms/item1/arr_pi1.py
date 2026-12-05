# Written by an AI model (ms), not read by a person.
# Presentation of pi_1(P^2 - A) for a REAL line arrangement A (all lines defined over Q, real), by the
# wiring-diagram form of the Zariski-van Kampen theorem (braid monodromy of a real arrangement):
# generators = meridians of the lines in their bottom-to-top order over a real base fibre left of all vertices;
# at each vertex (lines in consecutive positions [a,b]) the current meridians c_a..c_b satisfy
# [c_i, c_a c_{a+1} ... c_b] = 1; passing the vertex applies the half-twist of the block (Artin action
# sigma_i: c_i -> c_i c_{i+1} c_i^-1, c_{i+1} -> c_i; the product c_1...c_n is invariant).
# Side of the detours and sign of the twists only change the presentation by a mirror choice of paths.
# Projective complement: add the relator x_1 x_2 ... x_n (line at infinity generic).
from fractions import Fraction as F
import itertools, random

def red(w):
    out = []
    for g in w:
        if out and out[-1] == -g: out.pop()
        else: out.append(g)
    return out
def inv(w): return [-g for g in reversed(w)]
def mul(*ws):
    r = []
    for w in ws: r = red(r + list(w))
    return r
def comm(u, v): return mul(u, v, inv(u), inv(v))

def sigma(c, i):
    # Artin action on tuple of words, positions i, i+1 (0-based)
    c = list(c)
    ci, cj = c[i], c[i+1]
    c[i] = mul(ci, cj, inv(ci)); c[i+1] = ci
    return c
def halftwist(c, a, b):
    # Garside half-twist on positions a..b (inclusive): (s_a ... s_{b-1})(s_a ... s_{b-2}) ... (s_a)
    for top in range(b, a, -1):
        for i in range(a, top):
            c = sigma(c, i)
    return c

def presentation(lines3, seed=0, verbose=False):
    """lines3: list of integer triples (A,B,C) for lines A*X0 + B*X1 + C*X2 = 0 in P^2 (real).
    Returns (n, relators) with generators 1..n = meridians in the base order, and line_of_gen map."""
    n = len(lines3)
    rng = random.Random(seed)
    for attempt in range(200):
        M = [[rng.randint(-7, 7) for _ in range(3)] for _ in range(3)]
        # new coords (W, X, Y) = M^{-1}-free: we substitute old coords X_old = M * (W, X, Y)
        det = (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
               + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
        if det == 0: continue
        # line coefficients in new coords: (A,B,C).M
        L = [tuple(sum(l[k]*M[k][j] for k in range(3)) for j in range(3)) for l in lines3]
        # affine chart W = 1: line  a0 + a1 X + a2 Y = 0 ; need a2 != 0 (not vertical); Y = -(a0 + a1 X)/a2
        if any(l[2] == 0 for l in L): continue
        if any(l[1] == 0 and l[0] == 0 for l in L): continue  # line at infinity
        slope = [F(-l[1], l[2]) for l in L]; icpt = [F(-l[0], l[2]) for l in L]
        # vertices
        pts = {}
        ok = True
        for i, j in itertools.combinations(range(n), 2):
            if slope[i] == slope[j]: ok = False; break   # meet at infinity: line at infinity not generic
            x = (icpt[j] - icpt[i]) / (slope[i] - slope[j]); y = slope[i]*x + icpt[i]
            pts.setdefault((x, y), set()).update((i, j))
        if not ok: continue
        xs = [p[0] for p in pts]
        if len(set(xs)) != len(xs): continue
        break
    else:
        raise RuntimeError("no generic chart")
    verts = sorted(pts.items(), key=lambda kv: kv[0][0])
    x0 = verts[0][0][0] - 1
    order = sorted(range(n), key=lambda i: slope[i]*x0 + icpt[i])     # bottom to top
    gen_of_line = {order[k]: k+1 for k in range(n)}
    c = [[k+1] for k in range(n)]           # current meridian words, by position
    rels = []
    mult = {}
    for (x, y), S in verts:
        pos = sorted(order.index(i) for i in S)
        a, b = pos[0], pos[-1]
        assert pos == list(range(a, b+1)), "block not consecutive"
        prod = mul(*[c[k] for k in range(a, b+1)])
        for k in range(a, b):
            rels.append(comm(c[k], prod))
        mult.setdefault(len(S), []).append((tuple(sorted(S)), prod))
        c = halftwist(c, a, b)
        order[a:b+1] = order[a:b+1][::-1]
    # sanity: after all vertices order is reversed (all pairs crossed exactly once)
    rels.append(mul(*[[k+1] for k in range(n)]))   # product = loop around line at infinity
    return n, rels, gen_of_line, mult

def abelian_invariants(n, rels):
    from sympy import Matrix
    from sympy.matrices.normalforms import smith_normal_form
    rows = []
    for r in rels:
        v = [0]*n
        for g in r: v[abs(g)-1] += 1 if g > 0 else -1
        rows.append(v)
    Mx = Matrix(rows)
    S = smith_normal_form(Mx)
    d = [abs(S[i, i]) for i in range(min(S.shape))]
    free = n - sum(1 for x in d if x != 0)
    tors = [x for x in d if x not in (0, 1)]
    return free, tors

CELLS = [(1, i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]   # E + i*alpha + j*beta
