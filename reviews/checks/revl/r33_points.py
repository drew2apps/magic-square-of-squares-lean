# Written with Claude (an AI model): a program of the separate AI review REV-L, 6 December 2026 (UTC), of the forced-class
# research rounds r30-r33; copied by INT31 (release 0.9.1), unchanged below these two lines. Not checked by a person.
# REV-L (own code): r33's realised forced classes at p = 233, 281. For each member, find rational points with PARI
# ellrank (effort raised if needed), compute their Kummer images exactly (squarefree parts), and look for a
# combination (with torsion) whose image is the forced class; print that point explicitly and re-verify it.
import sys, json, itertools, cypari2
pari = cypari2.Pari(); pari.allocatemem(3*10**9)
def core(x):
    x = pari(x); s = -1 if x < 0 else 1
    num, den = abs(int(pari.numerator(x))), int(pari.denominator(x))
    return s * int(pari.core(num * den))
def curve(roots):
    e = roots; a2 = -sum(e); a4 = e[0]*e[1] + e[0]*e[2] + e[1]*e[2]; a6 = -e[0]*e[1]*e[2]
    return pari.ellinit([0, a2, 0, a4, a6])
def kummer(P, e):
    if P == [0] or len(P) == 1: return (1, 1, 1)
    x = pari(P[0])
    comp = []
    for i in range(3):
        if x == e[i]:
            j, k = [t for t in range(3) if t != i]
            comp.append(core((e[i] - e[j]) * (e[i] - e[k])))
        else:
            comp.append(core(x - e[i]))
    return tuple(comp)
def mul(a, b): return tuple(core(x*y) for x, y in zip(a, b))
def target(cl): return tuple(core(x) for x in cl)
def analyse(roots, classes, effort=1):
    E = curve(roots)
    R = pari.ellrank(E, effort)
    pts = list(R[3])
    if pts: pts = list(pari.ellsaturation(E, pts, 2))
    tors = [[e, 0] for e in roots]
    gens = tors[:2] + pts
    res = {'rank_bounds': (int(R[0]), int(R[1])), 'npts': len(pts)}
    for name, cl in classes.items():
        tgt = target(cl); found = None
        for coeffs in itertools.product([0, 1], repeat=len(gens)):
            Q = [0]
            for cf, G in zip(coeffs, gens):
                if cf: Q = pari.elladd(E, Q, G)
            if kummer(Q, roots) == tgt:
                found = Q; break
        if found is not None:
            assert int(pari.ellisoncurve(E, found)) == 1 and kummer(found, roots) == tgt
            res[name] = 'point: x = %s' % (str(found[0]) if len(found) > 1 else 'O')
        else:
            res[name] = 'not found in span of %d points' % len(pts)
    return res
for (p, r, s) in [(233, 13, 8), (281, 5, 16)]:
    for tag, (m, n) in (('odd', (r + s, abs(r - s))), ('op', (max(r, s), min(r, s)))):
        b = m*m + n*n
        Ep = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
        J = [0, -2*b*m*m, -2*b*n*n]
        out = {'p': p, 'member': tag, 'm': m, 'n': n,
               'Eprime': analyse(Ep, {'c': (1, 2*b, 2*b)}),
               'J': analyse(J, {'k04': (2*b, 2*b, 1), 'k84': (2*b, 1, 2*b)})}
        print(json.dumps(out), flush=True)
