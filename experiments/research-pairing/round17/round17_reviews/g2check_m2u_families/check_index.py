"""Written by an AI model, not read by a person.

check_index.py (reviewer g2check): G2-K1 re-certified with own code at 60 curves (30 per type) with r <= 120:
the 12 curves per type with the largest N in G2_index.jsonl (the table was read only to choose them and to compare),
the 4 per type with the smallest margin, the small curves, and a fixed spread.  Per curve:
  own exponent e (elllocalred on PARI's minimal model), own e3, Binf, lam = (log e3 - Binf)/e^2, hhat(sigma),
  N = floor(sqrt(hhat/lam));  torsion by elltors;  for every prime p <= max(N, 7): sigma + T not divisible by p for the
  four T in E[2], by PARI's ellisdivisible (exact; a method different from the auxiliary primes of G2_index.py);
  PARI's ellrank bounds.  For (2,1) twice-square (lam undefined): all points with x = a/d^2, |a|, d^2 <= exp(Binf + 2)
  (ellratpoints), as in G2_index.py, then the same.
"Certified" means: IF (CS1), (CS2) hold as quoted, then sigma = jP + T forces j = +-1.  It is index 1 only where the
rank is 1 (ellrank's upper bound 1); hhat, lam, N are floating point.
Run: python3 -I check_index.py [path to G2_index.jsonl]   (needs cypari2; a few minutes).  Last line # matches / # DIFFERS.
"""
import sys, pathlib, json, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from math import log, sqrt, exp
from check_common import *

SEL = {
    'sq': [(46, 3), (82, 49), (83, 64), (98, 39), (117, 44), (41, 38), (24, 7), (86, 27), (103, 4), (120, 119), (29, 28), (69, 58),
           (53, 36), (37, 10), (98, 45), (19, 8), (2, 1), (3, 2), (4, 1), (4, 3), (5, 2), (120, 1), (119, 2), (120, 7),
           (101, 100), (99, 2), (64, 27), (81, 16), (100, 81), (113, 112)],
    'tw': [(103, 92), (92, 81), (41, 10), (61, 10), (72, 41), (16, 3), (22, 3), (29, 16), (47, 22), (52, 47), (54, 53), (55, 54),
           (50, 1), (29, 12), (44, 19), (11, 2), (2, 1), (3, 2), (4, 1), (4, 3), (5, 2), (120, 1), (119, 2), (120, 7),
           (101, 100), (99, 2), (64, 27), (81, 16), (100, 81), (113, 112)],
}


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def main():
    ok = True
    table = {}
    path = sys.argv[1] if len(sys.argv) > 1 else None
    if path:
        for line in open(path):
            x = json.loads(line); table[(x['typ'], x['r'], x['s'])] = x
    t0 = time.time()
    for typ in ('sq', 'tw'):
        assert len(set(SEL[typ])) == 30
        Ns = []; cert = 0; diffN = 0; diffe = 0; rk1 = 0; pmax = 0
        for (r, s) in SEL[typ]:
            assert is_pair(r, s)
            d = setup(r, s, typ)
            E, Em, (sg,), ch = minimal(d['ainv'], [d['sig']])
            lb = lam_of(Em)
            h = float(pari.ellheight(Em, sg))
            tors = pari.elltors(Em)
            tor_ok = [int(t) for t in tors[1]] == [2, 2]
            if lb['lam'] is None:
                hb = lb['Binf'] + 2.0
                X = int(exp(hb)) + 1
                pts = pari.ellratpoints(Em, X)
                hs = []
                for i in range(len(pts)):
                    Q = pts[i]
                    xq = to_fr(Q[0])
                    if xq < lb['e3'] - 1e-9: continue          # identity component only
                    hq = float(pari.ellheight(Em, Q))
                    if hq > 1e-9: hs.append(hq)
                lam = min([2.0] + hs) / lb['e'] ** 2
                note = 'search X=%d, %d points' % (X, len(hs))
            else:
                lam = lb['lam']; note = 'closed'
            N = int(sqrt(h / lam * (1 + 1e-9)))
            need = primes_upto(max(N, 7))
            T = [None] + [pari.ellchangepoint(pari([ei, 0]), ch) for ei in d['e']]
            div = []
            for p in need:
                for t in T:
                    Q = sg if t is None else pari.elladd(Em, sg, t)
                    if int(pari.ellisdivisible(Em, Q, p)): div.append(p)
            rk = pari.ellrank(Em)
            good = tor_ok and not div
            cert += good
            if not good: ok = False; print('NOT CERTIFIED', typ, r, s, div, tor_ok)
            Ns.append(N); pmax = max(pmax, max(need))
            rk1 += int(rk[1]) == 1
            x = table.get((typ, r, s))
            if x:
                if x['N'] != N: diffN += 1; print('   N differs', typ, r, s, 'mine', N, 'table', x['N'], note)
                if x['e'] != lb['e']: diffe += 1; print('   e differs', typ, r, s, 'mine', lb['e'], 'table', x['e'])
                if x['rank_hi'] != int(rk[1]): print('   rank bound differs', typ, r, s, int(rk[1]), x['rank_hi'])
        print('%s: 30 curves; sigma primitive modulo torsion (no prime <= max(N,7) divides sigma + T; torsion (Z/2)^2): %d of 30; '
              'N: max %d, values %s; largest prime tested %d; ellrank upper bound 1 at %d; N differing from the table: %d; e differing: %d'
              % (typ, cert, max(Ns), sorted(set(Ns)), pmax, rk1, diffN, diffe))
        if diffN or diffe: ok = False
    print('time %.0f s' % (time.time() - t0))
    print('# matches' if ok else '# DIFFERS')


main()
