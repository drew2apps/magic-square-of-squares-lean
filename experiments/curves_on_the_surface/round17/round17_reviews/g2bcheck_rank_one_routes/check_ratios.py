"""Written by an AI model, not read by a person.

check_ratios.py DATA_DIR  (hostile review of G2B; own code, no import from the folder under review).
At 26 pairs (r, s), for the five routes V, W, E+, E-, D: own models, PARI ellrank (effort 1) bounds, torsion,
canonical height of the section, own B + U (Silverman 1990 Thm 1.1 as I recall it, doubled), K; divisibility of
the section by primes <= 47 modulo torsion; comparison with the K_*.jsonl rows of the folder under review.
"""
import sys, json, glob, os
from math import gcd, isqrt, log
from fractions import Fraction as Fr
import cypari2
pari = cypari2.Pari(); pari.allocatemem(1000 * 10**6, silent=True)
print('Written by an AI model, not read by a person.')
DATA = sys.argv[1]
theirs = {}
for fn in sorted(glob.glob(os.path.join(DATA, 'K_*.jsonl'))):
    for line in open(fn):
        j = json.loads(line); theirs.setdefault((j['r'], j['s']), j)

PAIRS = [(61,54),(90,17),(349,116),(56,39),(104,25),(407,126),(321,64),(329,16),(25,24),(73,40),(104,33),(104,61),
         (113,48),(119,8),(120,71),(56,5),(2,1),(5,2),(7,4),(6,1),(7,6),(12,1),(57,16),(23,20),(117,44),(88,45)]

def ratio(r, s, typ):
    if typ == 'sq':
        m, n = r*r - s*s, 2*r*s
    else:
        m, n = r*r + 2*r*s - s*s, abs(r*r - 2*r*s - s*s)
    g = gcd(m, n); m //= g; n //= g
    return max(m, n), min(m, n)

def lg(v):
    return float(pari.log(pari(abs(v)) * pari('1.')))

def BplusU(a2, a4, a6):
    # Silverman 1990, Thm 1.1 (general integral Weierstrass model), in the normalisation hhat ~ h(x):
    #   -(1/12) h(j) - 2 mu - 1.946 <= hhat(P) - h(x(P)) <= 2 mu + 2.14,
    #   2 mu = (1/6) log|Delta| + (1/6) log^+|j| + log^+|b2/12| + log 2*   (2* = 2 if b2 != 0)
    E = pari.ellinit([0, a2, 0, a4, a6])
    D = int(E.disc()); c4 = int(E[9]); b2 = 4*a2
    j = Fr(c4**3, D)
    hj = max(lg(j.numerator), lg(j.denominator))
    twomu = lg(D)/6 + max(0.0, lg(j.numerator) - lg(j.denominator))/6 + (max(0.0, lg(b2) - log(12)) + log(2) if b2 else 0.0)
    return (hj/12 + twomu + 1.946) + (twomu + 2.14)

def model(name, r, s):
    if name in ('V', 'D'):
        m, n = ratio(r, s, 'sq'); S = m*m + n*n; k = isqrt(S); assert k*k == S
    else:
        m, n = ratio(r, s, 'tw'); S = m*m + n*n; k = isqrt(S//2); assert 2*k*k == S
    if name == 'E-':
        m, n = n, m
    if name == 'V':
        return [2*S, 4*m*m*n*n, 0], (Fr(2*n*n), Fr(4*n*n*k)), 2*log(max(m, n)), 1
    if name == 'W':
        return [S, m*m*n*n, 0], (Fr(-k*k), Fr(k*(m*m - n*n), 2)), 2*log(max(m, n)), 4
    if name in ('E+', 'E-'):
        e = k**4*m*m; a = 2*n*n*(k**4 - 2*m*m*n*n); b = k**8*n**4
        return [e + a, e*a + b, e*b], (Fr(0), Fr(k**6*m*n*n)), 2*log(n*n*k**4), 1
    # D: expand q(-1 + h) by hand
    # q(x) = 2 (n^2 x + m^2)(x + 1)(S^2 x^2 + (2S^2 - 16 m^2 n^2) x + S^2)
    x = pari('x'); h = pari('h')
    q = 2*(n*n*x + m*m)*(x + 1)*(S*S*x**2 + (2*S*S - 16*m*m*n*n)*x + S*S)
    P = pari.subst(q, x, h - 1)
    c = [int(pari.polcoef(P, i, h)) for i in range(5)]
    A = c[1]; y1 = 4*k*(m*m - n*n)
    return [c[2], c[1]*c[3], c[1]**2*c[4]], (Fr(A, 2), Fr(A*y1, 4)), log(2*abs(A)), 1

def P_(v):
    return pari(v.numerator) / pari(v.denominator)

NAMES = {'V': 'V', 'W': 'W', 'E+': 'B+', 'E-': 'B-', 'D': 'D'}
THR = {'V': 16, 'W': 5, 'E+': 20, 'E-': 20, 'D': 20}
ndis = 0; ncmp = 0
for (r, s) in PAIRS:
    for name in ('V', 'W', 'E+', 'E-', 'D'):
        (a2, a4, a6), Gp, rel, unit = model(name, r, s)
        E0 = pari.ellinit([0, a2, 0, a4, a6])
        G0 = [P_(Gp[0]), P_(Gp[1])]
        assert pari.ellisoncurve(E0, G0)
        v = pari('(E)->my(v);ellminimalmodel(E,&v);v')(E0)
        Em = pari.ellinit(pari.ellminimalmodel(E0)); Gm = pari.ellchangepoint(G0, v)
        rk = pari.ellrank(Em, 1); lo, hi = int(rk[0]), int(rk[1])
        tors = pari.elltors(Em); ts = [int(z) for z in tors[1]]
        hG = float(pari.ellheight(Em, Gm))
        bu = BplusU(a2, a4, a6) + rel
        K = bu / (unit * hG)
        w = int(pari.ellrootno(Em))
        # divisibility of G modulo torsion by primes <= 47
        tp = [pari('[0]')]
        gens = list(tors[2])
        if len(gens) >= 1:
            tp = []
            for i in range(ts[0]):
                b = pari.ellmul(Em, gens[0], i)
                if len(gens) == 2:
                    for jx in range(ts[1]):
                        tp.append(pari.elladd(Em, b, pari.ellmul(Em, gens[1], jx)))
                else:
                    tp.append(b)
        div = []
        for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
            if any(pari.ellisdivisible(Em, pari.elladd(Em, Gm, Tt), p) for Tt in tp):
                div.append(p)
        th = theirs.get((r, s), {}).get(NAMES[name])
        msg = ''
        if th is None:
            msg = 'NO ROW in their data'
        else:
            ncmp += 1
            d = []
            if (th['lo'], th['hi'], th['w']) != (lo, hi, w):
                d.append('rank/w theirs [%d,%d] w=%d' % (th['lo'], th['hi'], th['w']))
            if 'K' in th:
                if th['tors'] != ts: d.append('tors theirs %s' % th['tors'])
                if abs(th['h'] - hG) > 1e-6: d.append('h theirs %.6f' % th['h'])
                if abs(th['K'] - K) > 1e-3: d.append('K theirs %.4f' % th['K'])
                want_two = 1 if name in ('E+', 'E-') else 0
                if th['two'] != want_two: d.append('their "two" = %d' % th['two'])
                if (2 in div) != (th['two'] > 0): d.append('2-divisibility differs')
            if d:
                ndis += 1; msg = 'DISAGREE: ' + '; '.join(d)
            else:
                msg = 'agrees'
        appl = (hi == 1 and K < THR[name])
        print('(%3d,%3d) %-2s rank [%d,%d] w=%+d tors %s hhat=%.4f B+U+rel=%.2f K=%.3f (thr %d) section divisible mod torsion by %s | %s | %s' % (
            r, s, name, lo, hi, w, ts, hG, bu, K, THR[name], div, 'rank bound 1 and K below threshold' if appl else '-', msg))
        sys.stdout.flush()
print('compared %d (pair, route) rows; disagreements: %d' % (ncmp, ndis))
print('# matches' if ndis == 0 else '# DIFFERS')
