# Written with Claude (an AI model), agent REV_TRACE, 23 Dec 2026.  Own implementation of Cassels' formula for the
# single pair (A, B) = ((1,k,k), (k,k,1)) on y^2 = x(x-m)(x+m), m = d s1 s2 k (index convention of Wang-Zhang §2.3 as
# fixed by rev_c4k: H_i = tangent of the conic without z_i, paired with b_i; b3 = 1).
#   <A,B> = prod_v (H1(P_v), k)_v (H2(P_v), k)_v,  H1 = z2 - z3,  H2 = m R0 z0 + R1 z1 - k R3 z3,
# R = (R0, R1, R3) a primitive rational point of z1^2 - k z3^2 + m z0^2 = 0 (PARI qfsolve), P_v in C_A(Q_v):
#   x = z1^2, x - m = k z2^2, x + m = k z3^2.  Places evaluated: every p | k (at TWO different local points, x = 0 and
#   x = (p j)^2), and every odd q with (k/q) = -1 that divides m R0 R1 R3 or is < 60 (at a local point found by search).
#   Places with k a local square (2, infinity, (k/q) = 1) are trivial by definition.  Compare with prod_{p|k} (2d/p)_4.
import sys, math, random, json, time
from math import gcd, isqrt
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
from sympy import factorint, isprime
P8 = [p for p in range(17, 1500) if isprime(p) and p % 8 == 1]
PREC = 40
def leg(a, p): a %= p; return 0 if a == 0 else (1 if pow(a, (p-1)//2, p) == 1 else -1)
def q4(a, p): a %= p; r = pow(a, (p-1)//4, p); return 1 if r == 1 else (-1 if r == p-1 else 0)
def gp_(p):
    for c in range(1, isqrt(p)+1):
        e = isqrt(p - c*c)
        if e*e == p - c*c: return (c, e)
def gmul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def padic(x, q): return pari(x) + pari(f'O({q}^{PREC})')
def psqrt(x, q, sgn):
    r = pari.sqrt(padic(x, q)); return r if sgn > 0 else -r
def hil(a, b, q): return int(pari.hilbert(a, b, q))
def localfactor(m, k, R, q, z1, sg2, sg3):
    x = z1*z1
    z2 = psqrt(pari(x - m)/k, q, sg2); z3 = psqrt(pari(x + m)/k, q, sg3)
    H1 = z2 - z3; H2 = m*R[0] + R[1]*padic(z1, q) - k*R[2]*z3
    if pari.valuation(H1, q) > PREC//2 or pari.valuation(H2, q) > PREC//2: return None
    return hil(H1, k, q)*hil(H2, k, q)
def issq_mod(a, q): a %= q; return a != 0 and pow(a, (q-1)//2, q) == 1
def pairing(m, k, ps, rng):
    M = pari.matdiagonal([m, 1, -k]); v = pari.qfsolve(M)
    R0, R1, R3 = [int(t) for t in v]; g = gcd(gcd(R0, R1), R3); R = (R0//g, R1//g, R3//g)
    assert R[1]**2 - k*R[2]**2 + m*R[0]**2 == 0
    tot = 1; facs = {}
    for p in ps:
        f1 = localfactor(m, k, R, p, 0, rng.choice([1, -1]), rng.choice([1, -1]))
        j = rng.randint(1, 50); f2 = localfactor(m, k, R, p, p*j, rng.choice([1, -1]), rng.choice([1, -1]))
        if f1 is None or f2 is None or f1 != f2: return None, dict(p=p, f1=f1, f2=f2)
        facs[p] = f1; tot *= f1
    extra = set(q for z in (m, R[0], R[1], R[2]) if z for q in factorint(abs(z)) if q > 2) | set(q for q in range(3, 60) if isprime(q))
    for q in sorted(extra):
        if k % q == 0 or leg(k, q) != -1: continue
        if m % q == 0: return None, dict(q_div_m=q)
        f = None
        for _ in range(3000):
            z1 = rng.randrange(q**4); x = z1*z1
            if x == m or x == -m: continue
            if pari.issquare(padic(pari(x - m)/k, q)) and pari.issquare(padic(pari(x + m)/k, q)):
                f = localfactor(m, k, R, q, z1, rng.choice([1, -1]), rng.choice([1, -1]))
                if f is not None: break
        if f is None: return None, dict(noq=q)
        facs[q] = f; tot *= f
    return tot, facs
def one(rng):
    nk = rng.choice([1, 1, 2, 2, 3, 4]); ps = sorted(rng.sample(P8[:30] if nk > 1 else P8, nk)); k = math.prod(ps)
    pi = (1, 0)
    for p in ps:
        c, e = gp_(p); pi = gmul(pi, (c, e) if rng.random() < 0.5 else (c, -e))
    Rr = rng.choice([5, 20, 100, 1000])
    while True:
        g = (rng.randint(-Rr, Rr), rng.randint(-Rr, Rr))
        if g != (0, 0) and gcd(*g) == 1: break
    T = gmul(pi, gmul(g, g)); h = gcd(T[0], T[1]); s1, s2 = T[0]//h, T[1]//h
    if s1*s2 == 0: return None
    smallp = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103]
    for _ in range(50):
        d = 1 if (_ == 49 or rng.random() < 0.004) else math.prod(rng.sample(smallp, rng.choice([1, 2, 3]))) * rng.choice([1, -1])
        if all(d % p and leg(d, p) == 1 for p in ps) and all(leg(k, q) == 1 for q in factorint(abs(d)) if q > 2 and (s1*s2) % q):
            break
    else: return None
    m = d*s1*s2*k
    val, info = pairing(m, k, ps, rng)
    pred = math.prod(q4(2*d, p) for p in ps)
    return dict(k=k, ps=ps, s=(s1, s2), d=d, val=val, pred=pred, info=info if val is None else
                {str(q): f for q, f in info.items() if q not in ps and f != 1})
if __name__ == '__main__':
    seed = int(sys.argv[1]); budget = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
    res = []
    while time.time() - t0 < budget:
        try: r = one(rng)
        except Exception as ex: r = dict(err=repr(ex)[:150])
        if r: res.append(r)
    ok = [r for r in res if r.get('val') is not None]
    mism = [r for r in ok if r['val'] != r['pred']]
    nontriv_off_k = [r for r in ok if r['info']]
    print(json.dumps(dict(seed=seed, tests=len(res), evaluated=len(ok), mismatches=len(mism),
          nontrivial_factor_off_k=len(nontriv_off_k), d1=sum(1 for r in ok if r['d'] == 1),
          pred_minus=sum(1 for r in ok if r['pred'] == -1), fails=[r for r in res if r.get('val') is None][:3],
          first_mism=mism[:3])))
    json.dump(res, open(f't7_{seed}.json', 'w'))
