"""Written by an AI model, not read by a person.

M2_gusic_tadic.py: generic rank 0, made rigorous at one specialisation per class.
Run from the repository root (after M2_inventory.py and M2_ranks.py):

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2_gusic_tadic.py > .../M2_gusic_tadic.txt

Quoted criterion (I. Gusic, P. Tadic, "Injectivity of the specialization homomorphism of elliptic curves",
arXiv:1409.7189, Theorems 1.1 and 1.3, as read through a fetch tool on 29 November 2026):
  (1.1) E: y^2 = (x - e1)(x - e2)(x - e3), e_i in Z[t]; if for every nonconstant square-free divisor h in Z[t] of
        (e1-e2)(e1-e3), (e2-e1)(e2-e3) or (e3-e1)(e3-e2) the number h(t0) is not a square in Q, then the
        specialisation homomorphism E(Q(t)) -> E_t0(Q) is injective.
  (1.3) E: y^2 = (x - e1)(x^2 + a x + b) with exactly one rational point of order 2, coefficients in Z[t]; the same
        with the divisors of e1^2 + a e1 + b and of a^2 - 4 b.
For each isomorphism class the script searches the pairs (r, s) in order for t0 = r/s that satisfy the hypothesis
(every divisor c * prod of a non-empty set of the irreducible factors, c running over +- the squarefree divisors
of the integer content: a superset of the divisors in Z[t]) and takes the least upper bound that PARI's ellrank
proves there (stopping when it equals the lower bound from the sections of M2_ranks.py, or after 40 such pairs).
At such a t0 the group E(Q(t)) injects into E_t0(Q), so the generic rank is at most that bound; it is 0 when the
bound is 0.  What this rests on: the quoted theorems; PARI's ellrank upper bound; PARI's
factorisation over Q.
Needs cypari2.  Deterministic.  Under 2 minutes.
"""
import sys
import json
from itertools import combinations
from pathlib import Path
from math import gcd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from M2_lib import *  # noqa: E402,F401

tab = json.loads((HERE / 'M2_inventory.json').read_text())
rk = json.loads((HERE / 'M2_ranks.json').read_text())
PAIRS = [(r, s) for r in range(2, 60) for s in range(1, r) if gcd(r, s) == 1 and (r - s) % 2 == 1]
ok = True


def int_model(ai):
    """Roots/quadratic of the cubic over Q(T), scaled to Z[T].  Returns ('full', [e1, e2, e3]) or ('one', e1, a, b)."""
    a2, a4, a6 = ai
    f = X ** 3 + a2 * X ** 2 + a4 * X + a6
    den = pari.denominator(pari.content(f))
    fa = pari.factor(f * den)
    lin = []; quad = None
    for k in range(len(fa[0])):
        g = fa[0][k]
        if g.type() != 't_POL' or pari.variable(g) != X:
            continue
        if pari.poldegree(g, X) == 1:
            lin.append(-pari.polcoef(g, 0, X) / pari.polcoef(g, 1, X))
        elif pari.poldegree(g, X) == 2:
            lc = pari.polcoef(g, 2, X)
            quad = (pari.polcoef(g, 1, X) / lc, pari.polcoef(g, 0, X) / lc)
    items = lin + (list(quad) if quad else [])
    # u in Z[T] with u^2 * (roots) and u^2 a, u^4 b in Z[T]
    u = pari(1)
    for it in items:
        dd = pari.denominator(it)
        u = pari.lcm(u, dd)
    u = u * pari.denominator(pari.content(u)) if u.type() == 't_POL' else u
    for _ in range(3):
        okk = True
        vals = [u * u * e for e in lin] + ([u * u * quad[0], u ** 4 * quad[1]] if quad else [])
        for v in vals:
            c = pari.content(v) if v != 0 else pari(1)
            if pari.denominator(v) != 1 or pari.denominator(c) != 1:
                okk = False; u = u * pari.denominator(c) * (pari.denominator(v) if pari.denominator(v).type() == 't_INT' else 1)
        if okk:
            break
    assert okk
    if len(lin) == 3:
        return ('full', [u * u * e for e in lin])
    assert len(lin) == 1 and quad
    return ('one', u * u * lin[0], u * u * quad[0], u ** 4 * quad[1])


def divisor_data(P):
    """Irreducible primitive factors and the squarefree divisors of the content of P in Z[T]."""
    fa = pari.factor(P); irr = []
    for k in range(len(fa[0])):
        g = fa[0][k]
        if g.type() == 't_POL' and pari.poldegree(g, T) > 0:
            irr.append(g / pari.content(g))
    c = abs(int(pari.content(P)))
    pr = [int(p) for p in pari.factor(c)[0]] if c > 1 else []
    cs = [1]
    for p in pr:
        cs += [x * p for x in cs]
    return irr, sorted(cs)


def hypothesis(polys, t0):
    for P in polys:
        irr, cs = divisor_data(P)
        vals = [subsT(g, t0) for g in irr]
        for k in range(1, len(irr) + 1):
            for I in combinations(range(len(irr)), k):
                v = pari(1)
                for i in I:
                    v = v * vals[i]
                if v == 0:
                    return False
                for c in cs:
                    for sg in (1, -1):
                        if pari.issquare(sg * c * v):
                            return False
    return True


print('# class | representative | 2-torsion | irreducible factors of the polynomials tested | t0 = r/s with the hypothesis and the least proved upper bound (among the first %d pairs that satisfy the hypothesis) | [lo, hi] there | lower bound from sections | conclusion' % 40)
done = {}
exact = 0
for cid in sorted(rk, key=int):
    v = rk[cid]
    rep = v['names'][0]
    ai = [pari(c) for c in tab[rep]['ai']]
    mod = int_model(ai)
    if mod[0] == 'full':
        e1, e2, e3 = mod[1]
        polys = [(e1 - e2) * (e1 - e3), (e2 - e1) * (e2 - e3), (e3 - e1) * (e3 - e2)]
        Ei = [-(e1 + e2 + e3), e1 * e2 + e1 * e3 + e2 * e3, -e1 * e2 * e3]
    else:
        _, e1, a, b = mod
        polys = [e1 * e1 + a * e1 + b, a * a - 4 * b]
        Ei = [a - e1, b - a * e1, -e1 * b]
    # the integral model is isomorphic to the class representative (same iso key)
    assert iso_key(surface_data(Ei)) == iso_key(surface_data(ai))
    nf = [len(divisor_data(P)[0]) for P in polys]
    best = None; nvalid = 0
    for (r, s) in PAIRS:
        t0 = '%d/%d' % (r, s)
        E = pari.ellinit(numeric_model(Ei, t0))
        if E.disc() == 0:
            continue
        if not hypothesis(polys, t0):
            continue
        nvalid += 1
        Em = pari.ellinit(pari.ellminimalmodel(E))
        rr = pari.ellrank(Em, 1)
        cand = (int(rr[1]), r, s, int(rr[0]))
        if best is None or cand[0] < best[0]:
            best = cand
        if best[0] <= v['lower'] or nvalid >= 40:
            break
    if best is None:
        ok = False
        print('class %2d | %-14s | %s | factors %s | no pair satisfies the hypothesis among %d' % (int(cid), rep, mod[0], nf, len(PAIRS)))
        continue
    hi, r, s, lo = best
    if hi < v['lower']:
        ok = False
    concl = 'generic rank = %d exactly' % hi if hi == v['lower'] else 'generic rank in [%d, %d]' % (v['lower'], hi)
    exact += hi == v['lower']
    print('class %2d | %-14s | %s | factors %s | t0 = %d/%d | [%d, %d] | sections >= %d | %s' % (int(cid), rep, mod[0], nf, r, s, lo, hi, v['lower'], concl))
    done[cid] = {'t0': [r, s], 'upper': hi, 'lower': v['lower']}
print('# classes: %d; generic rank determined exactly (given the quoted criterion, PARI ellrank and the heights of M2_ranks.py): %d; of these rank 0: %d' % (
    len(done), exact, sum(1 for c in done.values() if c['upper'] == 0)))
print('# classes of generic rank 0: %s' % sorted(int(c) for c, d in done.items() if d['upper'] == 0))
print('# classes not determined: %s' % sorted((int(c), d['lower'], d['upper']) for c, d in done.items() if d['upper'] != d['lower']))
(HERE / 'M2_gusic_tadic.json').write_text(json.dumps(done, sort_keys=True))
print('# matches' if ok else '# DIFFERS')
