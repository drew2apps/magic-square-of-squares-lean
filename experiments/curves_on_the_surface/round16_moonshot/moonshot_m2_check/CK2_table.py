"""Written by an AI model, not read by a person.

CK2_table.py (hostile review of Theorem M2-U, items 2 and 5): one line per exceptional ratio with r <= RMAX.
Run from the repository root:   python3 -I experiments/research-pairing/moonshot_m2_check/CK2_table.py [RMAX]
(default RMAX = 120; two worker processes; about 12 minutes).  Needs cypari2.  Imports nothing from the repository.

For (r, s) coprime, opposite parity, r > s > 0 and both types
    sq: (m, n) = (r^2 - s^2, 2rs), S = k^2;     tw: (m, n) = (r^2 + 2rs - s^2, |r^2 - 2rs - s^2|), S = 2k^2;  k = r^2 + s^2
the curve E_a: Y^2 = (X + c)(X + 2Sm^4)(X + 2Sn^4), c = 2Sm^2n^2, and the point G = (c, 2ck^3) (sq), Gd = (0, 2cmnk) (tw):
  hi     PARI's ellrank upper bound for the rank (effort 0)
  tors   the torsion group (elltors)
  h      PARI's ellheight of G, resp. Gd   (model independent)
  BU     B + U + 2 log c, my own floating-point transcription of Silverman 1990, Theorem 1.1, doubled:
         B = 2mu + h(j)/12 + 1.946, U = 2mu + 2.14, 2mu = log|D|/6 + log+|j|/6 + log+|b2/12| + log 2 (b2 != 0)
  K      BU / h
Output: CK2_table.jsonl (sorted) and the summary CK2_table.txt.  Facts printed do not depend on PARI's choice of points.
"""
import sys, json
from math import gcd, log, isqrt
from fractions import Fraction as Fr
from pathlib import Path
from multiprocessing import Pool
HERE = Path(__file__).resolve().parent
RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 120


def ratio(r, s, typ):
    if typ == 'sq':
        return r * r - s * s, 2 * r * s
    return r * r + 2 * r * s - s * s, abs(r * r - 2 * r * s - s * s)


def biglog(x):
    x = abs(int(x)); b = x.bit_length()
    if b < 900:
        return log(x)
    return log(x >> (b - 900)) + (b - 900) * log(2)


def loghq(q):
    q = Fr(q); return max(biglog(q.numerator), biglog(q.denominator)) if q != 0 else 0.0


_pari = None


def work(job):
    global _pari
    if _pari is None:
        import cypari2
        _pari = cypari2.Pari(); _pari.allocatemem(400 * 10 ** 6, silent=True)
    pari = _pari
    r, s, typ = job
    m, n = ratio(r, s, typ); k = r * r + s * s
    S = m * m + n * n; c = 2 * S * m * m * n * n
    assert S == (k * k if typ == 'sq' else 2 * k * k) and gcd(m, n) == 1
    e = [-c, -2 * S * m ** 4, -2 * S * n ** 4]
    a2, a4, a6 = -(e[0] + e[1] + e[2]), e[0] * e[1] + e[0] * e[2] + e[1] * e[2], -e[0] * e[1] * e[2]
    P = [c, 2 * c * k ** 3] if typ == 'sq' else [0, 2 * c * m * n * k]
    assert P[1] ** 2 == (P[0] - e[0]) * (P[0] - e[1]) * (P[0] - e[2])
    E = pari.ellinit([0, a2, 0, a4, a6])
    red = pari('(E)->my(v);[ellminimalmodel(E,&v),v]')(E)
    Em = pari.ellinit(red[0]); Pm = pari.ellchangepoint(P, red[1])
    hi = int(pari.ellrank(Em)[1])
    tors = [int(x) for x in pari.elltors(Em)[1]]
    h = float(pari.ellheight(Em, Pm))
    # Silverman 1990, Theorem 1.1 on the integral model [0, a2, 0, a4, a6] (my transcription)
    b2 = 4 * a2; b4 = 2 * a4; b6 = 4 * a6; b8 = 4 * a2 * a6 - a4 * a4
    D = -b2 * b2 * b8 - 8 * b4 ** 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6
    c4 = b2 * b2 - 24 * b4
    assert D == int(E.disc()) and D == 2 ** 10 * S ** 8 * m ** 4 * n ** 4 * (m * m - n * n) ** 6
    j = Fr(c4 ** 3, D)
    twomu = biglog(D) / 6 + max(0.0, biglog(j.numerator) - biglog(j.denominator)) / 6 + max(0.0, biglog(b2) - log(12)) + log(2)
    B = twomu + loghq(j) / 12 + 1.946; U = twomu + 2.14
    BU = B + U + 2 * biglog(c)
    return dict(r=r, s=s, typ=typ, m=m, n=n, hi=hi, tors=tors, h=h, B=B, U=U, BU=BU, K=BU / h)


if __name__ == '__main__':
    jobs = [(r, s, typ) for r in range(2, RMAX + 1) for s in range(1, r) if gcd(r, s) == 1 and (r - s) % 2 == 1 for typ in ('sq', 'tw')]
    out = HERE / ('CK2_table.jsonl' if RMAX == 120 else 'CK2_table_r%d.jsonl' % RMAX)
    with Pool(2) as pool:
        rows = pool.map(work, jobs, chunksize=20)
    rows.sort(key=lambda d: (d['r'], d['s'], d['typ']))
    with open(out, 'w') as f:
        for d in rows:
            f.write(json.dumps(d, sort_keys=True) + '\n')
    lines = []
    ok = True
    for typ, thr in (('sq', 48.0), ('tw', 24.0)):
        A = [d for d in rows if d['typ'] == typ]
        R1 = [d for d in A if d['hi'] == 1]
        lines.append('%s: %d ratios with r <= %d; torsion groups: %s' % (typ, len(A), RMAX, sorted({tuple(d['tors']) for d in A})))
        lines.append('%s: hhat(section) > 0.5 at all: %s; PARI rank upper bound: %s' % (typ, all(d['h'] > 0.5 for d in A), {u: sum(1 for d in A if d['hi'] == u) for u in sorted({d['hi'] for d in A})}))
        lines.append('%s: rank upper bound 1 at %d ratios; K in [%.2f, %.2f]; K >= %g at %d' % (typ, len(R1), min(d['K'] for d in R1), max(d['K'] for d in R1), thr, sum(1 for d in R1 if d['K'] >= thr)))
        lines.append('%s: over ALL ratios (any rank) K in [%.2f, %.2f]' % (typ, min(d['K'] for d in A), max(d['K'] for d in A)))
        ok = ok and all(d['tors'] == [2, 2] for d in A)
    pairs = {(d['r'], d['s']) for d in rows if d['hi'] == 1 and d['K'] < (48 if d['typ'] == 'sq' else 24)}
    lines.append('pairs with rank upper bound 1 and K below the threshold at one of the two ratios: %d of %d' % (len(pairs), len(jobs) // 2))
    lines.append('# matches' if ok else '# DIFFERS')
    txt = '\n'.join(lines)
    print(txt)
