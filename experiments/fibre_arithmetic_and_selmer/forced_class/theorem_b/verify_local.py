# Written with Claude (an AI model), 6 December 2026 (UTC), research round r28 (source `r28_wall/proof/verify_local.py`); copied into the repository by
# INT31 for release 0.9.1; its first argument is now the programs folder (it was <r27>, whose item2/ held the programs). Not checked by a person.
"""r28 (AI-written, unreviewed): numerical check of each step of PROOF.md.
Model (PROOF.md §1): N = r^2 + s^2 (r odd, s even, gcd 1), t = r s, m = r + s, n = |r - s|, d = sqf(N).
  D_c:  u^2 + N t m^2 = d v^2,   u^2 - N t n^2 = d w^2   (affine, z = 1)
Claim (PROOF.md §3): <c, s0> = prod_v (L(P_v), d)_v with L = (v + w - fN)(v - w - 2ft), N = d f^2, any P_v in D_c(Q_v),
and each local term is independent of P_v.
Checks, per ratio: (1) random local points at every place in S (2, primes of 2 N t m n d, small primes) give the
same per-place terms for two different random points; (2) their product equals the pairing of r27's cassels_own;
(3) the term at p | d equals (m/p) (t/p)_4, and every other term is +1.
Usage: python3 -I verify_local.py <r27dir> COUNT SEED MAXR [composite]"""
import sys, os, random, math
from fractions import Fraction as Fr
sys.path.insert(0, sys.argv[1])
from cassels_own import factor, sqf, hilbert, padic_sqrt, is_square_p, vp, pairing as own_pairing
def loc_point(N, t, m, n, d, q, rng, prec=40, tries=20000):
    """random affine point of D_c over Q_q: choose u, solve v, w."""
    for _ in range(tries):
        k = rng.randint(-3, 4)
        u = Fr(rng.randint(-q**5, q**5)) * Fr(q)**k
        A = (u*u + N*t*m*m) / d; B = (u*u - N*t*n*n) / d
        if A == 0 or B == 0: continue
        if is_square_p(A, q) and is_square_p(B, q):
            v = padic_sqrt(A, q, prec) * rng.choice([1, -1]); w = padic_sqrt(B, q, prec) * rng.choice([1, -1])
            f = math.isqrt(N // d); L = (v + w - f*N) * (v - w - 2*f*t)
            if L == 0 or vp(L, q) > prec - 8: continue
            return u, v, w, L
    return None
def term(N, t, m, n, d, q, rng):
    P = loc_point(N, t, m, n, d, q, rng)
    if P is None: return None
    return hilbert(P[3], d, q)
def quartic(a, p):
    a %= p; assert pow(a, (p-1)//2, p) == 1
    return 1 if pow(a, (p-1)//4, p) == 1 else -1
def check(r, s, rng):
    N = r*r + s*s; t = r*s; m = r + s; n = abs(r - s); d = sqf(N)
    S = set(factor(2*N*t*m*n)) | {q for q in range(3, 60) if all(q % k for k in range(2, q))}
    res = {}
    for q in sorted(S):
        a = term(N, t, m, n, d, q, rng); b = term(N, t, m, n, d, q, rng)
        if a is None or b is None or a != b: return ('LOCALFAIL', q, a, b)
        res[q] = a
    # real place: d > 0, so the symbol (L, d)_inf = 1
    prod = 1
    for v in res.values(): prod *= v
    own = own_pairing(m, n, (N, 1), seed=1)
    pred = {}
    for p, e in factor(N).items():
        pred[p] = (quartic(2, p) ** e)
    formula_p = {p: (1 if pow(m, (p-1)//2, p) == 1 else -1) * quartic(t, p) for p in factor(d)}
    others_ok = all(v == 1 for q, v in res.items() if q not in factor(d))
    at_d_ok = all(res[p] == formula_p[p] for p in factor(d))
    pq = 1
    for v in pred.values(): pq *= v
    return ('OK' if prod == own == pq and others_ok and at_d_ok else 'FAIL', prod, own, pq, others_ok, at_d_ok,
            {q: v for q, v in res.items() if v == -1})
if __name__ == '__main__':
    COUNT, SEED, MAXR = map(int, sys.argv[2:5]); comp = len(sys.argv) > 5
    rng = random.Random(SEED); done = 0; ok = 0
    while done < COUNT:
        r = rng.randrange(1, MAXR) | 1; s = 4 * rng.randrange(1, MAXR // 4)
        if math.gcd(r, s) != 1: continue
        N = r*r + s*s; f = factor(N)
        if not all(p % 8 == 1 for p in f): continue
        if (len(f) == 1 and list(f.values())[0] == 1) == comp: continue
        if math.isqrt(N)**2 == N: continue
        out = check(r, s, rng); done += 1; ok += out[0] == 'OK'
        print(r, s, 'N=', '*'.join('%d^%d' % kv for kv in sorted(f.items())), *out, flush=True)
    print('OK', ok, 'of', done)
