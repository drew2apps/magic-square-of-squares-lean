"""Written by an AI model, not read by a person.

nonplanar111.py -- exponents (1,1,1): the supports in which every three of the four vectors are linearly
independent (the ones NOT excluded by curves111.py).  For every such support, every role assignment and every sign
pattern, the nine-square system is two equations P1 = P2 = 0 of multidegree (2,2,2) in t_i = tan(theta_i / 2).
The script computes R = Res_{t3}(P1, P2) in Q[t1, t2] with PARI, factors it over Q, removes the factors that force
exp(i(m1 theta_1 + m2 theta_2)) to be a root of unity (|m| <= 2), and reports for the remaining factors the bidegree
and the number of interior lattice points of the Newton polygon (Baker's upper bound for the geometric genus of that
plane curve; an upper bound only, NOT the genus).  Facts printed: counts of cases by (number of non-torsion factors,
bidegrees, Baker bounds).

Run from the repository root:  python3 -I experiments/research-pairing/nine_three_primes/nonplanar111.py
"""
import sys, itertools, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sympy as sp
import cypari2
import classify_lib as CL
pari = cypari2.Pari(); pari.allocatemem(1024 * 10 ** 6, silent=True)
ok = True
t1, t2, t3 = sp.symbols('t1 t2 t3'); ts = (t1, t2, t3)

def num_sin(v):
    w = 1
    for vi, t in zip(v, ts):
        w = w * (((1 - t * t) + sp.I * vi * 2 * t) if vi else (1 + t * t))
    return sp.im(sp.expand(w, complex=True)) if False else sp.expand((sp.expand(w) - sp.expand(sp.conjugate(w).subs({sp.conjugate(t): t for t in ts}))) / (2 * sp.I))

NS = {}
def ns(v):
    if v not in NS: NS[v] = sp.expand(num_sin(v))
    return NS[v]

# torsion table in (t1, t2)
def num_trig(m1, m2, kind):
    zA = (1 + sp.I * t1) / (1 - sp.I * t1); zB = (1 + sp.I * t2) / (1 - sp.I * t2)
    Z = zA ** m1 * zB ** m2
    e = (Z - 1 / Z) / (2 * sp.I) if kind == 's' else (Z + 1 / Z) / 2
    return sp.expand(sp.numer(sp.together(sp.simplify(e))))
tors = set()
for m1 in range(-2, 3):
    for m2 in range(-2, 3):
        if (m1, m2) == (0, 0): continue
        for kind in 'sc':
            F = pari(str(num_trig(m1, m2, kind)).replace('**', '^'))
            fa = pari.factor(F)
            for i in range(len(fa[0])):
                f = fa[0][i]
                tors.add(str(f)); tors.add(str(-f))

def interior_points(f):
    """f: PARI polynomial in t1, t2. Number of interior lattice points of its Newton polygon."""
    e = sp.Poly(sp.sympify(str(f).replace('^', '**')), t1, t2)
    pts = [m for m in e.monoms()]
    # convex hull
    P = sorted(set(pts))
    if len(P) < 3: return 0
    def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo = []
    for q in P:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], q) <= 0: lo.pop()
        lo.append(q)
    up = []
    for q in reversed(P):
        while len(up) >= 2 and cross(up[-2], up[-1], q) <= 0: up.pop()
        up.append(q)
    hull = lo[:-1] + up[:-1]
    if len(hull) < 3: return 0
    from math import gcd
    A2 = abs(sum(hull[i][0] * hull[(i + 1) % len(hull)][1] - hull[(i + 1) % len(hull)][0] * hull[i][1] for i in range(len(hull))))
    B = sum(gcd(abs(hull[i][0] - hull[(i + 1) % len(hull)][0]), abs(hull[i][1] - hull[(i + 1) % len(hull)][1])) for i in range(len(hull)))
    return (A2 - B + 2) // 2          # Pick

k = (1, 1, 1)
sup = [S for S in CL.supports(k) if not CL.pm_relation(S)
       and all(sp.Matrix(T).rank() == 3 for T in itertools.combinations(S, 3))]
G = CL.box_syms(k)
seen = set(); reps = []
for S in sup:
    if S in seen: continue
    seen |= set(tuple(sorted(CL.act(g, v) for v in S)) for g in G); reps.append(S)
print("# nonplanar111.py: supports with every three vectors independent: %d, in %d orbits" % (len(sup), len(reps)))
if (len(sup), len(reps)) != (76, 6): ok = False
total = 0; nzero = 0; onevar = set(); hyper = set()
for S in reps:
    stats = {}
    for roles in itertools.permutations(S):
        a, b, c, d = [ns(v) for v in roles]
        for sb, sc, sd in itertools.product([1, -1], repeat=3):
            P1 = sp.expand(sc * c - a - sb * b); P2 = sp.expand(sd * d - a + sb * b)
            R = pari.polresultant(pari(str(P1).replace('**', '^')), pari(str(P2).replace('**', '^')), 't3')
            total += 1
            if R == 0: nzero += 1; ok = False; continue
            fa = pari.factor(R)
            desc = []
            for i in range(len(fa[0])):
                f = fa[0][i]
                if str(f) in tors: continue
                d1 = int(pari.poldegree(f, 't1')); d2 = int(pari.poldegree(f, 't2'))
                if d1 == 0 and d2 == 0: continue
                if d1 == 0 or d2 == 0:
                    onevar.add(str(f))
                    g1 = pari.subst(pari.subst(f, 't1', 'x'), 't2', 'x')
                    if len(pari.nfroots(None, g1)) > 0: ok = False       # a rational root would be a line t_i = const
                if (d1, d2) in ((3, 2), (4, 2)) and S == reps[0]:
                    dsc = pari.poldisc(f, 't2'); core = pari.factor(dsc)
                    sqf = 1
                    for j in range(len(core[0])):
                        if int(core[1][j]) % 2 == 1 and int(pari.poldegree(core[0][j], 't1')) > 0: sqf = sqf * core[0][j]
                    hyper.add((d1, d2, int(pari.poldegree(sqf, 't1'))))
                desc.append(((d1, d2), interior_points(f), int(fa[1][i])))
            key = tuple(sorted(desc))
            stats[key] = stats.get(key, 0) + 1
    rk, n = CL.rank_and_relation(S)
    print("support %s  relation n = %s  cases 192:" % (S, n))
    for key, cnt in sorted(stats.items()):
        print("    %4d cases: non-torsion factors of Res_t3 [(bidegree), Baker bound, multiplicity] = %s" % (cnt, list(key)))
print("one-variable non-torsion factors met (none has a rational root):", sorted(onevar))
print("first support, factors of bidegree (d1, 2): (d1, d2, degree in t1 of the squarefree part of disc_t2) =", sorted(hyper),
      "-> hyperelliptic y^2 = that polynomial, genus = ceil(deg/2) - 1")
print("cases: %d; resultant identically zero (common component independent of t3): %d" % (total, nzero))
print("# matches" if ok else "# DIFFERS")
