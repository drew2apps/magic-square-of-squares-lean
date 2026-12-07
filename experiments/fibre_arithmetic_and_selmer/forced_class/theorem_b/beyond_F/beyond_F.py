# Written with Claude (an AI model), 6 December 2026 (UTC), research round r28 (source `r28_wall/beyond/beyond_F.py`); copied into the repository by
# INT31 for release 0.9.1; its second argument is now the programs folder (it was <r27>, whose item2/ held the programs). Not checked by a person.
"""r28 (AI-written, unreviewed), past the prompt: what is <c, s0> = <(1,d,d), (d,1,d)> outside family F?
Samples r odd, s = 0 mod 4, gcd 1, N = r^2+s^2 not a square, with at least one prime p = 5 (mod 8) dividing N.
  group E: every p = 5 (mod 8) divides N to an even power (so d's primes are all 1 mod 8; the 'P5' part of edge_norm)
  group O: some p = 5 (mod 8) divides N to an odd power.
  group E2: group E with at least two distinct primes p = 5 (mod 8).
For each: Sel^2 membership of c and s0 (repository full_selmer2), the pairing by the repository's DFull and by r27's
cassels_own, the per-place terms (L(P_v), d)_v of PROOF.md section 3 at random local points (two per place), and
two candidate rules: Q = prod over p = 1 (mod 8), p^e || N, of (2/p)_4^e;  G = (-1)^(s/4).
Usage: python3 -I beyond_F.py <repo> <r27dir> COUNT SEED MAXR group(E|E2|O) out.txt"""
import sys, os, random, math, time
repo, r27 = sys.argv[1], sys.argv[2]
sys.path.insert(0, repo + '/scripts/census/g1_full'); sys.path.insert(0, r27)
import compare as CMP
RS = CMP.RS; RI = RS.RI
from cassels_own import factor, sqf, hilbert, padic_sqrt, is_square_p, vp, pairing as own_pairing
from fractions import Fraction as Fr
def in_span(sel, s):
    span = {(1, 1)}
    for t in sel: span |= {(sqf(u[0]*t[0]), sqf(u[1]*t[1])) for u in span}
    return (sqf(s[0]), sqf(s[1])) in span
def loc_point(N, t, m, n, d, q, rng, prec=40, tries=20000):
    f = math.isqrt(N // d)
    for _ in range(tries):
        u = Fr(rng.randint(-q**5, q**5)) * Fr(q)**rng.randint(-3, 4)
        A = (u*u + N*t*m*m) / d; B = (u*u - N*t*n*n) / d
        if A == 0 or B == 0: continue
        if is_square_p(A, q) and is_square_p(B, q):
            v = padic_sqrt(A, q, prec) * rng.choice([1, -1]); w = padic_sqrt(B, q, prec) * rng.choice([1, -1])
            L = (v + w - f*N) * (v - w - 2*f*t)
            if L == 0 or vp(L, q) > prec - 8: continue
            return hilbert(L, d, q)
    return None
def quartic(a, p):
    a %= p
    if pow(a, (p-1)//2, p) != 1: return 0
    return 1 if pow(a, (p-1)//4, p) == 1 else -1
def run(r, s, rng):
    N = r*r + s*s; t = r*s; m = r + s; n = abs(r - s); d = sqf(N); b = m*m + n*n; fN = factor(N)
    es = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
    sel = RS.full_selmer2(es, random.Random(1))[2]
    cin = in_span(sel, (1, sqf(2*b))); sin = in_span(sel, (d, 1))
    res = dict(N='*'.join('%d^%d' % kv for kv in sorted(fN.items())), d=d, dim=len(sel), c_in=cin, s0_in=sin)
    if not (cin and sin): return res
    try: rep = RS.DFull(es, (1, RI.sqfree_part(2*b))).pairing((d, 1))[0]
    except AssertionError: rep = 'F'
    own = own_pairing(m, n, (d, 1), seed=1)
    S = set(factor(2*N*t*m*n)) | {q for q in range(3, 60) if all(q % k for k in range(2, q))}
    terms = {}; prod = 1
    for q in sorted(S):
        a = loc_point(N, t, m, n, d, q, rng); bb = loc_point(N, t, m, n, d, q, rng)
        if a is None or a != bb: terms[q] = ('?', a, bb); prod = None; continue
        if a == -1: terms[q] = -1
        if prod is not None: prod *= a
    Q = 1
    for p, e in fN.items():
        if p % 8 == 1: Q *= quartic(2, p) ** e
    G = -1 if s % 8 == 4 else 1
    res.update(repo=rep, own=own, localprod=prod, Q=Q, G=G, neg_terms={q: (q % 8, fN.get(q, 0), v) for q, v in terms.items()})
    return res
if __name__ == '__main__':
    COUNT, SEED, MAXR = map(int, sys.argv[3:6]); grp = sys.argv[6]; out = open(sys.argv[7], 'w')
    rng = random.Random(SEED); done = 0; tally = {}
    while done < COUNT:
        r = rng.randrange(1, MAXR) | 1; s = 4 * rng.randrange(1, MAXR // 4)
        if math.gcd(r, s) != 1: continue
        N = r*r + s*s
        if math.isqrt(N)**2 == N: continue
        f = factor(N); five = {p: e for p, e in f.items() if p % 8 == 5}
        if not five: continue
        if (grp[0] == 'E') != all(e % 2 == 0 for e in five.values()): continue
        if grp == 'E2' and len(five) < 2: continue
        t0 = time.time(); R = run(r, s, rng); done += 1
        key = ('c_in', R['c_in'], 's0_in', R['s0_in'])
        if R['c_in'] and R['s0_in']:
            own = R['own']; key = ('own=Q', own == R['Q'], 'own=G', own == R['G'], 'own=repo', own == R['repo'], 'own=localprod', own == R['localprod'])
        tally[key] = tally.get(key, 0) + 1
        print(r, s, R, round(time.time() - t0, 2), file=out, flush=True)
    for k, v in sorted(tally.items(), key=str): print('TALLY', k, v, file=out)
    out.close()
