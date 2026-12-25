# Written with Claude (an AI model). rev_wildC: a q for the five-class version of C21: q = 1 mod 8, a QR mod every
# prime = 1 mod 4 up to 89, and chi_q(1+i) = +1. Then: certified pair criterion on fibres tau = q t + i, five-class
# witness at p = q and at the primes of s1 s2 with (q/p) = -1, exact good-prime pair images.
import sys, random, math
src = open('r6_fiveclass.py').read().split('for q, t in')[0]
ns = {}; exec(src, ns)
inner = ns['ns']; leg, ratcls, sqrtm1, kap, fac, pari, five_local = inner['leg'], inner['ratcls'], inner['sqrtm1'], ns['kap'], inner['fac'], inner['pari'], ns['five_local']
good_image, core = inner['good_image'], inner['core']
SM = [p for p in range(5, 90, 4) if pari.isprime(p)]
q = next(c for c in range(100001, 10**9, 8) if pari.isprime(c) and all(leg(c, p) == 1 for p in SM) and leg(1 + sqrtm1(c, 1) % c, c) == 1)
lnr = next(p for p in range(5, 10**6, 4) if pari.isprime(p) and leg(q, p) == -1)
print("q =", q, "q mod 16 =", q % 16, "least prime = 1 mod 4 non-residue:", lnr, flush=True)
got = 0
for t in range(2, 2000, 2):
    r = q*t; s1, s2 = r*r - 1, 2*r; a, b = s1 + s2, s1 - s2; N = r*r + 1
    Wp = s1**4 + 2*s1**3*s2 + 2*s1**2*s2**2 - 2*s1*s2**3 + s2**4; Wm = s1**4 - 2*s1**3*s2 + 2*s1**2*s2**2 + 2*s1*s2**3 + s2**4
    Pc = set(); dead = False
    for n in (a, b, N, Wp, Wm):
        F = pari.factor(abs(n), 10**6); part = [int(x) for x in F[0]]
        small = [x for x in part if x < 10**12 or pari.isprime(x)]
        if any(x % 4 == 1 and leg(q, x) == -1 for x in small): dead = True; break
        if len(small) < len(part):
            full = set(fac(n))
            if any(x % 4 == 1 and leg(q, x) == -1 for x in full): dead = True; break
            Pc |= full
        else: Pc |= set(small)
    if dead: continue
    Ps = set(fac(r - 1)) | set(fac(r + 1)) | set(fac(r)) - {2}
    need = sorted([q] + [p for p in Ps if p % 4 == 1 and p != q and leg(q, p) == -1])
    k0 = (kap((a, 0)), kap((b, 0)), kap((s1, s2)), kap((s1, s2)), 1)
    cands = [tuple(d * q**e for d, e in zip(k0, al)) for al in [(0,0,1,0,0), (0,0,0,1,0)]]
    res = {p: five_local(s1, s2, a, b, p, [tuple(ratcls(d, p) for d in c) for c in cands]) for p in need}
    e0 = core(a*b); kill = None; bad = Pc | Ps | {2}
    for p in range(5, 400, 4):
        if not pari.isprime(p) or p in bad: continue
        if (leg(e0, p), leg(q, p)) not in good_image(s1, s2, a, b, p): kill = p; break
    got += 1
    print(f"t={t}: q in certified B-kernel; five-class witnesses for kappa0*(1,1,q,1,1), kappa0*(1,1,1,q,1) at {need}: "
          f"{ {p: sorted(v) for p, v in res.items()} }; pair killed at good p = {kill}", flush=True)
    if got >= 3: break
