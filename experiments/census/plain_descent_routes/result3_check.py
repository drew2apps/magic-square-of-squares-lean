#!/usr/bin/env python3
"""X9: the twelve genus-1 quotients of G1_FULL_SYSTEM.md Result 3 (y^2 = P(w), w = t^2), at the six ratios: PARI ellrank
[r, R, s] on every curve of the 2-power isogeny class.  A curve with r >= 1 (a point of infinite order found) has no
2-Selmer bound 0 anywhere in its class, so it gives no rank-0 route.  Written by an AI model (X9), not read by a person."""
import sys, json
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r
def curves(m, n):   # as scripts/census/g1_full/global.py
    W = [0, 1]; f0 = [m*m, n*n]; f8 = [n*n, m*m]; S = m*m + n*n; g4 = [2*S, 2*S]
    K = [S*S, 2*S*S - 16*m*m*n*n, S*S]
    return {'w*f0*g4': pmul(W, pmul(f0, g4)), 'w*f8*g4': pmul(W, pmul(f8, g4)), 'w*f0*f8': pmul(W, pmul(f0, f8)),
         'f0*g4*f8': pmul(f0, pmul(g4, f8)), 'f0*K': pmul(f0, K), 'g4*K': pmul(g4, K), 'f8*K': pmul(f8, K),
         'w*K': pmul(W, K), 'w*f0*K': pmul(W, pmul(f0, K)), 'w*g4*K': pmul(W, pmul(g4, K)), 'w*f8*K': pmul(W, pmul(f8, K)),
         'w*f0*g4*f8': pmul(W, pmul(f0, pmul(g4, f8)))}
for a in sys.argv[1:]:
    m, n = map(int, a.split(','))
    for name, poly in curves(m, n).items():
        if len(poly) == 5:
            assert poly[0] == 0; c = [poly[4], poly[3], poly[2], poly[1]]
        else: c = poly
        c0, c1, c2, c3 = c
        E = pari.ellminimalmodel(pari.ellinit([0, c2, 0, c1 * c3, c0 * c3 * c3]))
        mem = []
        for F in pari.ellisomat(E, 2, 1)[0]:
            rk = pari.ellrank(pari.ellinit(F)); mem.append([int(rk[0]), int(rk[1]), int(rk[2])])
        print(json.dumps(dict(pair=[m, n], curve=name, members=mem, max_lower=max(x[0] for x in mem),
                              min_sel=min(x[1] + x[2] for x in mem))), flush=True)
