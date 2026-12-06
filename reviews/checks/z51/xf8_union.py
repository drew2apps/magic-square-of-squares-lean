# Written by an AI model (z51), not read by a person.
"""Review z51, task 2: the ratios closed by XF-8 (S3 and rank 0 by XF-1 or XF-4) against X8's Theorem U ((A) and
(B)) and U' ((A') and (B)), on every square-type ratio m <= MMAX; and the union.

Own code: the Redei corank (XF-1 = X8's Theorem B, written from EXCEPTIONAL_FAMILY.md section 2), the pairing law
(XF-3 product; X8's congruence law for prime triples), and the criterion S3 (written from section 11).  Imported
from the repository, unchanged: theorem_e.cand (Theorem E's Cand) for (A), famlib.crit_side (Theorem G's radical) for
(A').  usage: python3 -I xf8_union.py MMAX"""
import sys, json, time
import os as _os, pathlib as _pl
_HERE = _pl.Path(__file__).resolve().parent
_ROOT = _HERE.parents[2] if (_HERE.parent.name == 'checks') else _pl.Path(_os.environ.get('MSS_REPO', '<workspace>/pub16/repo'))
from math import gcd, isqrt
from itertools import product
R = str(_ROOT / 'experiments' / 'local_laws_and_pairings')
sys.path.insert(0, R + '/good_prime_mechanism'); sys.path.insert(0, R + '/pairing_conjecture')
import theorem_e as TE, famlib as FL
from sympy import factorint, isprime

def leg(a, p): return 1 if pow(a % p, (p - 1) // 2, p) == 1 else -1
def corank(alpha, beta, k):
    A = sorted(factorint(alpha)); B = [q for q in sorted(factorint(beta)) if q % 8 == 1]; K = sorted(factorint(k))
    P = [(0, p) for p in A] + [(1, q) for q in B] + [(2, l) for l in K]
    rows = []
    for (ti, pi) in P:
        rows.append(sum((1 << j) for j, (tj, pj) in enumerate(P) if ti != tj and leg(pj, pi) == -1))
    rk = 0; basis = []
    for v in rows:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v); rk += 1
    return len(P) - rk
def xf_pair(alpha, beta, r, s):
    for (r1, s1) in ((r, s), (r, -s), (s, r), (s, -r)):
        if r1 % 2 == 0: continue
        a1 = r1*r1 - 2*r1*s1 - s1*s1; b1 = r1*r1 + 2*r1*s1 - s1*s1
        if abs(a1) == alpha and abs(b1) == beta: return r1, s1, a1, b1
    raise ValueError
def xf_value(r1, s1, a1, b1, k):
    p = abs(a1); t = -1 if (s1 % 4 == 0 and a1 < 0) else 1
    if p % 32 not in (1, 15): t = -t
    for q, e in factorint(abs(b1)).items():
        if e % 2 and leg(k, q) == -1 and leg(p, q) == -1: t = -t
    return t
_eps = {}
def eps(l):
    if l not in _eps:
        i = next(x for x in range(2, l) if (x*x + 1) % l == 0); _eps[l] = leg(1 + i, l)
    return _eps[l]
def S3(m, n, k):
    P1 = [l for l in sorted(factorint(m*n)) if l % 8 in (1, 7)]
    Q = sorted(factorint(k)) + [p for p in sorted(factorint(m*m - n*n)) if p % 8 == 1]
    for asg in product((0, 1, 2), repeat=len(P1)):
        if not any(asg): continue
        D0 = 1; D8 = 1
        for l, x in zip(P1, asg):
            if x == 1: D0 *= l
            elif x == 2: D8 *= l
        if any(leg(D0 * D8, p) == -1 for p in Q): continue           # L2k, L2a
        ok = True
        for l, x in zip(P1, asg):                                     # L3 (chi_l(c) = chi_l(d4) = 1 on the square type)
            if l % 8 == 1 and x:
                if leg(D8 if x == 1 else D0, l) != eps(l): ok = False; break
        if ok: return False
    return True

MMAX = int(sys.argv[1]); t0 = time.time()
rows = []
r = 2
while True:
    if 2*r*1 > MMAX and r*r - (r - 1)**2 > MMAX: break
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        m0, n0 = r*r - s*s, 2*r*s; M, N = max(m0, n0), min(m0, n0)
        if M > MMAX: continue
        a = r*r + 2*r*s - s*s; b = abs(r*r - 2*r*s - s*s); k = r*r + s*s
        assert (M + N == a and abs(M - N) == b) or (M + N == a and M - N == b)
        R1 = {}; PL = {}
        for side, (alpha, beta) in (('E', (b, a)), ('T', (a, b))):
            c = corank(alpha, beta, k); R1[side] = (c == 0)
            PL[side] = None
            if c != 0 and alpha > 1 and isprime(alpha) and isprime(k) and all(q % 8 == 7 for q in factorint(beta)):
                r1, s1, a1, b1 = xf_pair(alpha, beta, r, s)
                if a1 % 16 == 1: PL[side] = ('prime' if isprime(beta) else 'composite', xf_value(r1, s1, a1, b1, k))
        rank_R1 = R1['E'] or R1['T']
        rank_P = any(v is not None and v[0] == 'prime' and v[1] == -1 for v in PL.values())
        rank_XF4c = any(v is not None and v[0] == 'composite' and v[1] == -1 for v in PL.values())
        deg = TE.sqf(2*M*N); C = TE.cand(M, N); A = (C == [deg])
        _, cc, rad = FL.crit_side(M, N); Ap = (rad == [deg])
        s3 = S3(M, N, k)
        rows.append(dict(M=M, N=N, r=r, s=s, R1=rank_R1, P=rank_P, XF4c=rank_XF4c, A=A, Ap=Ap, S3=s3))
    r += 1
def cnt(f): return sum(1 for x in rows if f(x))
rank0 = lambda x: x['R1'] or x['P'] or x['XF4c']
out = {}
out['ratios'] = len(rows)
out['R1'] = cnt(lambda x: x['R1']); out['R1 or P'] = cnt(lambda x: x['R1'] or x['P']); out['rank0 (R1, P, XF4 composite)'] = cnt(rank0)
out['A'] = cnt(lambda x: x['A']); out["A'"] = cnt(lambda x: x['Ap']); out['S3'] = cnt(lambda x: x['S3'])
out['A implies S3 fails at'] = cnt(lambda x: x['A'] and not x['S3']); out['S3 and not A'] = cnt(lambda x: x['S3'] and not x['A'])
out["S3 and not A'"] = cnt(lambda x: x['S3'] and not x['Ap']); out["A' and not S3"] = cnt(lambda x: x['Ap'] and not x['S3'])
out['U = A and R1'] = cnt(lambda x: x['A'] and x['R1'])
out['U with P = A and (R1 or P)'] = cnt(lambda x: x['A'] and (x['R1'] or x['P']))
out["U' = A' and R1"] = cnt(lambda x: x['Ap'] and x['R1'])
out['XF8 = S3 and rank0'] = cnt(lambda x: x['S3'] and rank0(x))
out['XF8 with R1 only'] = cnt(lambda x: x['S3'] and x['R1'])
out["XF8 not in U'"] = cnt(lambda x: x['S3'] and rank0(x) and not (x['Ap'] and x['R1']))
out["U' not in XF8"] = cnt(lambda x: (x['Ap'] and x['R1']) and not (x['S3'] and rank0(x)))
out["union U' + XF8"] = cnt(lambda x: (x['Ap'] and x['R1']) or (x['S3'] and rank0(x)))
out["union with the pairing law on both class sides: (A' or S3) and rank0"] = cnt(lambda x: (x['Ap'] or x['S3']) and rank0(x))
out['rank0 but neither class law'] = cnt(lambda x: rank0(x) and not (x['Ap'] or x['S3']))
print("Written by an AI model (z51), not read by a person.")
for k_, v in out.items(): print('%-70s %d' % (k_, v))
census = [(195, 28), (440, 279), (609, 200), (627, 364), (861, 620)]
for x in rows:
    if (x['M'], x['N']) in census: print('census ratio', json.dumps(x))
if _HERE.parent.name != 'checks':            # rows are written only outside the repository
    with open(str(_HERE / ('xf8_union_rows_%d.jsonl' % MMAX)), 'w') as f:
        for x in rows: f.write(json.dumps(x) + '\n')
print('run time %.0f s' % (time.time() - t0))
EXPECT = {3000: {'ratios': 534, 'R1': 238, 'A': 352, "A'": 466, 'U = A and R1': 157, "U' = A' and R1": 212},
          30000: {'ratios': 5356, 'R1': 2030, 'rank0 (R1, P, XF4 composite)': 2153, 'A': 3051, "A'": 4412, 'S3': 3436,
                  'U = A and R1': 1162, "U' = A' and R1": 1695, 'XF8 = S3 and rank0': 1331}}
ok = all(out[k_] == v for k_, v in EXPECT.get(MMAX, {}).items()) and out['A implies S3 fails at'] == 0
print('# matches' if ok else '# DIFFERS'); sys.exit(0 if ok else 1)
