#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

Point search on the 2-coverings of the eight curves in the isogeny classes of E(14, d) and E(23, -d) of (627,364)
(d = 521266): PARI ell2cover, then hyperellratpoints with height bound 200000 on every covering quartic; a point is
mapped to the curve and its order computed (PARI ellorder).  A search: it can prove rank >= 1 (a point of infinite
order), never rank 0.  "computed (PARI)".  Also PARI ellrank (effort 1) on each curve: [lower, upper, s].

    python3 -I experiments/research-pairing/last_pair_ranks/lp_cover_search.py        (from the repository root, about 1.5 minutes)
"""
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9, silent=True)
B = 200000
C = {'E(14,+d)[627,364]': [0, 1, 0, 2886129688298164378106722684590591, 148998179056972314020148649018293041677827927734271],
     'E(23,-d)[627,364]': [0, 1, 0, -9021844464060727080567249465409409, -1065536839977348440557569074642072134560212252985729]}
found = 0
for k, ai in C.items():
    E = pari.ellinit(ai)
    cls = sorted((pari.ellminimalmodel(pari.ellinit(F)) for F in pari.ellisomat(E, 0, 1)[0]), key=lambda F: [int(F[i]) for i in range(5)])
    print('%s: conductor %s, root number %+d, isogeny class of %d curves' % (k, pari.ellglobalred(E)[0], int(pari.ellrootno(E)), len(cls)))
    for F in cls:
        cov = pari.ell2cover(F); n = inf = 0
        for c in cov:
            pts = pari.hyperellratpoints(c[0], B)
            if len(pts):
                n += 1; x0, y0 = pts[0][0], pts[0][1]
                P = [pari.subst(pari.subst(c[1][0], 'x', x0), 'y', y0), pari.subst(pari.subst(c[1][1], 'x', x0), 'y', y0)]
                assert pari.ellisoncurve(F, P)
                inf += int(pari.ellorder(F, P)) == 0
        r = pari.ellrank(F, 1)
        found += inf
        print('  %s torsion %s: ellrank [%s, %s, %s]; 2-coverings %d, with a point of height <= %d: %d, giving a point of infinite order: %d'
              % ([int(F[i]) for i in range(5)], pari.elltors(F)[1], r[0], r[1], r[2], len(cov), B, n, inf))
print('points of infinite order found: %d' % found)
print('# matches' if found == 0 else '# DIFFERS')
