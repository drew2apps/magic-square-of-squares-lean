# Written with Claude (an AI model): a program of the separate AI review REV-L, 6 December 2026 (UTC), of the forced-class
# research rounds r30-r33; copied by INT31 (release 0.9.1); REV-B's cas.py is now read from ../revb. Not checked by a person.
# REV-L: Rédei classes s_delta = (delta, 1, delta) on E' of the odd member (r32 R2.md).
# For tier-A odd-odd classes (m, n odd, N = (m^2+n^2)/2 = 1 mod 8, P5, N not a square), with r odd, s = 0 mod 4:
#  - for each delta | d, delta not in {1, d}: is s_delta everywhere locally soluble (REV-B's search)?
#  - Prop R3: at each odd p with v_p(t) odd and (delta/p) = -1, a local point of D_{s_delta} at p must NOT exist.
#  - Theorem R + Lemma H: where c and s_delta are ELS, compare REV-B's pairing <c, s_delta> with formula (R):
#      prod_v (L(P_v), delta)_v (N_K(z0 xi_v - z xi0), delta)_v,  L = (v + w - fNz)(v - w - 2ftz),
#      xi0 = m f sqrt(d) (m + f sqrt(d)) conj(beta), z0 = 2w, N(beta) = 2 w^2   (exact check u0^2 - d v0^2 = alpha z0^2).
import sys, random, math, json
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'revb'))
from cas import pari, sqf, els, pairing, Eprime, find_X_on_cover, local_point, conic_point, factor_primes, vp
rng = random.Random(int(sys.argv[1])); LO, HI, count = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
out = open(sys.argv[5], 'w'); want_R = len(sys.argv) > 6 and 'R' in sys.argv[6]
multi_only = len(sys.argv) > 6 and 'M' in sys.argv[6]
def leg(a, p): return 1 if pow(a % p, (p - 1)//2, p) == 1 else -1
def fac(x): return {int(p): int(e) for p, e in zip(*pari.factor(x))} if x > 1 else {}
def hil(x, y, p):
    return int(pari.hilbert(x, y, p))
def formula_R(m, n, r, s, N, d, f, delta, theta, c):
    t = r*s; alpha = -N*t*m*m
    x, y, w = conic_point(1, -d, -2)
    A, B = m*f*f*d, m*m*f
    u0, v0, z0 = A*x - B*d*y, B*x - A*y, 2*w
    assert u0*u0 - d*v0*v0 == alpha*z0*z0, 'Lemma H identity fails'
    S = {2} | set(factor_primes(2*m*n*N*t*(m*m - n*n)*d*f)) | set(int(q) for q in pari.primes(15))
    for z_ in (x, y, w, u0, v0, z0):
        if z_: S |= set(factor_primes(abs(z_)))
    prec = 80
    total = 1; cons = True
    for v in [0] + sorted(S):
        vals = []
        for k in range(2):
            for attempt in range(40):
                X, P = local_point(theta, c, v, rng, prec)
                if P is None: return None, 'no local point at %d' % v
                U, V, W = P[0], P[1], P[2]; Z = 4 * P[3]
                Lval = (V + W - f*N*Z) * (V - W - 2*f*t*Z)
                Nval = (z0*U - Z*u0)**2 - d*(z0*V - Z*v0)**2
                if v == 0:
                    if abs(float(Lval)) < 1e-40 or abs(float(Nval)) < 1e-40: continue
                    sL = 1 if Lval > 0 else -1; sN = 1 if Nval > 0 else -1
                    vals.append(hil(sL, delta, 0) * hil(sN, delta, 0)); break
                if Lval == 0 or Nval == 0: continue
                if int(pari.padicprec(Lval, v)) - int(pari.valuation(Lval, v)) < 6: continue
                if int(pari.padicprec(Nval, v)) - int(pari.valuation(Nval, v)) < 6: continue
                vals.append(hil(Lval, delta, v) * hil(Nval, delta, v)); break
            else:
                return None, 'bad points at %d' % v
        if len(set(vals)) != 1: cons = False
        total *= vals[0]
    return total, cons
got = 0; tries = 0
while got < count and tries < 10**7:
    tries += 1
    m = rng.randrange(LO, HI) | 1; n = rng.randrange(1, m) | 1
    if math.gcd(m, n) != 1 or m == n: continue
    N = (m*m + n*n)//2
    if N % 8 != 1 or math.isqrt(N)**2 == N: continue
    F = fac(N)
    if any(k % 2 for p, k in F.items() if p % 8 == 5): continue
    d = 1
    for p, k in F.items():
        if k % 2: d *= p
    f = math.isqrt(N // d)
    if multi_only and sum(1 for p in F if F[p] % 2) < 2: continue
    r, s = (m + n)//2, (m - n)//2
    if r % 2 == 0: r, s = s, r
    s = abs(s); t = r*s
    dp = sorted(p for p in F if F[p] % 2)
    row = {'m': m, 'n': n, 'N': N, 'd': d, 'omega_d': len(dp)}
    row['Podd_t'] = [p for p, k in fac(t).items() if k % 2 and p > 2]
    theta = Eprime(m, n); c = (1, d, d)
    deltas = []
    for mask in range(1, 2**len(dp) - 1):
        dl = 1
        for i, p in enumerate(dp):
            if mask >> i & 1: dl *= p
        deltas.append(dl)
    row['deltas'] = []
    for dl in deltas:
        sd = (dl, 1, dl)
        ok, bad = els(theta, sd, rng)
        rec = {'delta': dl, 'els': ok, 'bad': bad}
        r3 = [p for p in row['Podd_t'] if leg(dl, p) == -1]
        rec['r3_primes'] = r3
        rec['r3_point_found'] = [p for p in r3 if find_X_on_cover(theta, sd, p, rng, tries=20000) is not None]
        if ok and want_R:
            ref, info = pairing(theta, c, sd, rng)
            fr, cons = formula_R(m, n, r, s, N, d, f, dl, theta, c)
            rec['pair_ref'] = ref; rec['pair_R'] = fr; rec['R_consistent'] = cons
            rec['pred_R2'] = None
        row['deltas'].append(rec)
    row['some_sdelta_els'] = any(x['els'] for x in row['deltas'])
    out.write(json.dumps(row) + '\n'); out.flush(); got += 1
print('done', got, tries)
