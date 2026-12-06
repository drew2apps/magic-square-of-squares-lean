#!/usr/bin/env python3
# Written by an AI model (k7), not read by a person.
"""Stage 1 of the k7 triage: for each of the 268 census pairs closed by an elliptic curve of rank 0
(425 exceptions of G1Census1000.lean minus the 157 of open_pairs_1000.txt), PARI data on the twelve
curves of G1_FULL_SYSTEM.md Result 3 (same models as scripts/census/g1_full/global.py) and on the four
full-2-torsion families of the partner pair.  Output: one JSON line per pair.
usage: python3 -I curves12.py REPO OUT.jsonl"""
import json, math, re, sys, time
import cypari2
pari = cypari2.Pari(); pari.allocatemem(3 * 10**9)
JF = pari('e->e.j')

def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r

def curves(m, n):
    W = [0, 1]; f0 = [m*m, n*n]; f8 = [n*n, m*m]; S = m*m + n*n; g4 = [2*S, 2*S]
    K = [S*S, 2*S*S - 16*m*m*n*n, S*S]
    return {'w*f0*g4': pmul(W, pmul(f0, g4)), 'w*f8*g4': pmul(W, pmul(f8, g4)), 'w*f0*f8': pmul(W, pmul(f0, f8)),
            'f0*g4*f8': pmul(f0, pmul(g4, f8)), 'f0*K': pmul(f0, K), 'g4*K': pmul(g4, K), 'f8*K': pmul(f8, K),
            'w*K': pmul(W, K), 'w*f0*K': pmul(W, pmul(f0, K)), 'w*g4*K': pmul(W, pmul(g4, K)),
            'w*f8*K': pmul(W, pmul(f8, K)), 'w*f0*g4*f8': pmul(W, pmul(f0, pmul(g4, f8)))}

def model(poly):
    if len(poly) == 5:
        assert poly[0] == 0
        c = [poly[4], poly[3], poly[2], poly[1]]
    else:
        c = poly
    c0, c1, c2, c3 = c
    return [0, c2, 0, c1 * c3, c0 * c3 * c3]

def info(ai):
    E = pari.ellinit(ai)
    t = time.time()
    rk = pari.ellrank(E)
    lo, hi, s = int(rk[0]), int(rk[1]), int(rk[2])
    T = pari.elltors(E)
    d = dict(ai=ai, rank=[lo, hi], s=s, j=str(JF(E)), tors=[int(x) for x in T[1]], t=round(time.time() - t, 2))
    if hi > 0 and lo == 0:
        iso = pari.ellisomat(pari.ellminimalmodel(E), 0, 1)[0]
        his = []
        for item in iso:
            e2 = pari.ellinit(item); r2 = pari.ellrank(e2)
            his.append([int(r2[1]), int(r2[2])])
        d['iso_hi'] = his
        d['hi_class'] = min(h for h, _ in his)
    else:
        d['hi_class'] = hi
    return d

def partner(m, n):
    M, N = m + n, m - n; g = math.gcd(M, N); return M // g, N // g

def main():
    repo, out = sys.argv[1], sys.argv[2]
    txt = open(repo + '/MagicSquareOfSquares/G1Census1000.lean').read()
    line = [l for l in txt.splitlines() if l.startswith('def exceptions1000')][0]
    ex = [tuple(map(int, t)) for t in re.findall(r'\((\d+), (\d+)\)', line)]
    assert len(ex) == 425
    op = set()
    for l in open(repo + '/scripts/census/g1_full/open_pairs_1000.txt'):
        if l.startswith('#'): continue
        for t in l.split(): op.add(tuple(map(int, t.split(','))))
    assert len(op) == 157
    pairs = [p for p in ex if p not in op]
    assert len(pairs) == 268
    done = set()
    try:
        for l in open(out): done.add(tuple(json.loads(l)['pair']))
    except FileNotFoundError:
        pass
    f = open(out, 'a')
    for (m, n) in pairs:
        if (m, n) in done: continue
        P = partner(m, n)
        rec = dict(pair=[m, n], partner=list(P), curves={}, pcurves={})
        for name, poly in curves(m, n).items():
            rec['curves'][name] = info(model(poly))
        for name in ('w*f0*f8', 'f0*g4*f8', 'w*f0*g4', 'w*f8*g4'):
            rec['pcurves'][name] = info(model(curves(*P)[name]))
        f.write(json.dumps(rec) + '\n'); f.flush()
        print(m, n, flush=True)

main()
