# Written with Claude (an AI model). rev_wildC: five-class version of C21 at the only primes where it is not automatic.
# Global candidate tuples (d1..d5) = kappa0 * (1, 1, q^al, q^be, q^ga), al + be odd (so d3 d4 = q * d3d4(kappa0)),
# for both degenerate base tuples kappa0 (sigma = 1 and sigma = 1 + i). At every prime where q is a local square the
# candidate equals the base locally (realized by a degenerate point). So only p = q and the primes p = 1 mod 4 of s1 s2
# with (q/p) = -1 need a witness: search Q_p-points whose five component classes equal the candidate's.
import sys, random, math
src = open('r2_pseudo.py').read().split('got = 0; tried = 0')[0]
src = src.replace("SM = [int(x) for x in sys.argv[1].split(',')]; TMAX = int(sys.argv[2]); PMAX = int(sys.argv[3]); NEED = int(sys.argv[4])", "SM=[5]")
src = src.replace("QMIN = int(sys.argv[5]) if len(sys.argv) > 5 else 17", "QMIN=17")
ns = {}; exec(src, ns)
leg, cls, ratcls, comps, sqrtm1, fac = ns['leg'], ns['cls'], ns['ratcls'], ns['comps'], ns['sqrtm1'], ns['fac']
random.seed(77)
def kap(z):  # kappa of a Gaussian integer z = (x, y) with square norm: core(gcd) * (1 or 2)
    x, y = z; g = math.gcd(x, y); c = math.prod(p for p, e in fac(g).items() if e % 2) if g > 1 else 1
    return c * (2 if (x // g) % 2 == 0 else 1)
def five_local(s1, s2, a, b, p, targets, tries=60000, K=24):
    M = p**K; io = sqrtm1(p, K); found = set()
    roots = [0]
    for (A_, B_) in [(a, io*b), (a, -io*b), (b, io*a), (b, -io*a), (s1+io*s2, s1-io*s2), (s1-io*s2, s1+io*s2),
                     (s1+io*s2, -(s1-io*s2)), (s1-io*s2, -(s1+io*s2)), (1, io), (1, -io)]:
        if A_ % p: roots.append((-B_ * pow(A_, -1, M)) % M)
    for k in range(tries):
        if k % 5 == 0:
            x, y = random.randrange(M), 1
            if random.random() < 0.2: x, y = 1, p * random.randrange(M // p)
        else:
            x0 = random.choice(roots); j = random.randint(1, 6); x, y = (x0 + p**j * random.randrange(M)) % M, 1
        Zp, Zm = comps(x, y, s1, s2, a, b, io, M)
        Cs = [cls(u * w, p, K) for u, w in zip(Zp, Zm)]
        if any(c is None or c[0] == 1 or c[1] == -1 for c in Cs): continue
        cl = tuple(cls(z, p, K) for z in Zp)
        if None in cl: continue
        for i, tg in enumerate(targets):
            if cl == tg: found.add(i)
        if len(found) == len(targets): break
    return found
for q, t in [(1889, 124), (1889, 288), (130841, 170), (130841, 598)]:
    r = q*t; s1, s2 = r*r - 1, 2*r; a, b = s1 + s2, s1 - s2
    # degenerate five-tuples: sigma = 1 -> Z = (a, b, tau^2, tau^2, 1); sigma = 1+i -> (2ib, 2ia, 2 conj tau^2, -2 conj tau^2, 2i)
    k0 = (kap((a, 0)), kap((b, 0)), kap((s1, s2)), kap((s1, s2)), 1)
    k0p = (kap((0, 2*b)), kap((0, 2*a)), kap((2*s1, -2*s2)), kap((-2*s1, 2*s2)), kap((0, 2)))
    Ps = set(fac(r - 1)) | set(fac(r + 1)) | set(fac(r)) - {2}
    need = sorted([q] + [p for p in Ps if p % 4 == 1 and p != q and leg(q, p) == -1])
    cands = []
    for base, nm in ((k0, "k0"), (k0p, "k0'")):
        for al, be, ga in [(1,0,0), (0,1,0), (1,0,1), (0,1,1)]:
            cands.append((nm + f"*(1,1,q^{al},q^{be},q^{ga})", tuple(d * q**e for d, e in zip(base, (0, 0, al, be, ga)))))
    res = {}
    for p in need:
        targets = [tuple(ratcls(d, p) for d in c) for _, c in cands]
        res[p] = five_local(s1, s2, a, b, p, targets)
    ok_all = [cands[i][0] for i in range(len(cands)) if all(i in res[p] for p in need)]
    print(f"q={q} t={t}: base k0 = {k0}, k0' = {k0p}; primes needing a witness {need}; "
          f"candidates realized at all of them: {ok_all if ok_all else 'NONE'}; per prime: { {p: sorted(v) for p, v in res.items()} }", flush=True)
