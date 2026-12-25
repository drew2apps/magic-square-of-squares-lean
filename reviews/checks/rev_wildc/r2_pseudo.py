# Written with Claude (an AI model). rev_wildC: reviewer's own re-check of wildC's C21 (pseudosquare) mechanism.
# Fibres tau = q t + i (t even), q prime = 1 mod 8 and a QR mod the primes = 1 mod 4 in SM.
# (i) certified Prop-L criterion for g_B = q (full factorizations, every prime certified by isprime);
# (ii) lower bound at the bad primes that need it (p = q, and p = 1 mod 4 | s1 s2 with (q/p) = -1): p-adic sampling
#      for a Q_p-point of F_tau with pair class (e0, q);
# (iii) exact good-prime pair images (P^1(F_p) points, one vanishing component allowed) for p = 1 mod 4 up to PMAX.
import sys, math, random
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
random.seed(1223)
SM = [int(x) for x in sys.argv[1].split(',')]; TMAX = int(sys.argv[2]); PMAX = int(sys.argv[3]); NEED = int(sys.argv[4])
QMIN = int(sys.argv[5]) if len(sys.argv) > 5 else 17
def leg(a, p): a %= p; return 0 if a == 0 else (1 if pow(a, (p-1)//2, p) == 1 else -1)
def fac(n):
    n = abs(int(n)); F = pari.factor(n); ps = [int(x) for x in F[0]]; es = [int(x) for x in F[1]]
    assert all(pari.isprime(x) for x in ps); return dict(zip(ps, es))
def core(n):
    return math.prod(p for p, e in fac(n).items() if e % 2) if abs(n) > 1 else 1
q = next(c for c in range(QMIN, 10**9, 8) if c % 8 == 1 and pari.isprime(c) and all(leg(c, p) == 1 for p in SM))
lnr = next(p for p in range(5, 10**6, 4) if pari.isprime(p) and leg(q, p) == -1)
print("q =", q, " least prime = 1 mod 4 with (q/p) = -1:", lnr, flush=True)
def sqrtm1(p, K):
    # sqrt(-1) mod p^K
    g = next(g for g in range(2, p) if pow(g, (p-1)//2, p) == p-1); x = pow(g, (p-1)//4, p); m = p
    for _ in range(K):
        m2 = m*p if m < p**K else m
        x = (x - (x*x + 1) * pow(2*x, -1, m2)) % m2; m = m2
        if m >= p**K: break
    while pow(x, 2, p**K) != p**K - 1:
        x = (x - (x*x + 1) * pow(2*x, -1, p**K)) % p**K
    return x
def val(x, p, K):
    if x % p**K == 0: return K
    v = 0
    while x % p == 0: x //= p; v += 1
    return v
def cls(x, p, K):  # class in Q_p*/Q_p*^2 (p = 1 mod 4): (v mod 2, chi(unit)), None if not determined
    x %= p**K
    v = val(x, p, K)
    if v >= K - 2: return None
    return (v % 2, leg(x // p**v, p))
def ratcls(c, p):
    v = 0; c = abs(c)
    while c % p == 0: c //= p; v += 1
    return (v % 2, leg(c, p))
def comps(x, y, s1, s2, a, b, io, M):
    # components (+ only) of Z1..Z5 at (t1:t2) = (x:y) under i -> io; products give C_j via (+)(-)
    Zp = [(a*x + io*b*y), (b*x + io*a*y), (x*(s1 + io*s2) + y*(s1 - io*s2)), (x*(s1 + io*s2) - y*(s1 - io*s2)), (x + io*y)]
    Zm = [(a*x - io*b*y), (b*x - io*a*y), (x*(s1 - io*s2) + y*(s1 + io*s2)), (x*(s1 - io*s2) - y*(s1 + io*s2)), (x - io*y)]
    return [z % M for z in Zp], [z % M for z in Zm]
def local_has(s1, s2, a, b, p, target, tries=40000, K=24):
    # search a Q_p point (x:y), x, y in Z_p not both in pZ_p, with all C_j squares and (e, f) classes = target
    M = p**K; io = sqrtm1(p, K)
    roots = [0]
    for (A_, B_) in [(a, io*b), (a, -io*b), (b, io*a), (b, -io*a), (s1+io*s2, s1-io*s2), (s1-io*s2, s1+io*s2),
                     (s1+io*s2, -(s1-io*s2)), (s1-io*s2, -(s1+io*s2)), (1, io), (1, -io)]:
        if A_ % p: roots.append((-B_ * pow(A_, -1, M)) % M)   # root of A x + B = 0 (y = 1)
    for k in range(tries):
        if k % 5 == 0:
            x, y = random.randrange(M), 1
            if random.random() < 0.2: x, y = 1, p * random.randrange(M // p)
        else:
            x0 = random.choice(roots); j = random.randint(1, 6); x, y = (x0 + p**j * random.randrange(M)) % M, 1
        Zp, Zm = comps(x, y, s1, s2, a, b, io, M)
        Cs = [cls(u * w, p, K) for u, w in zip(Zp, Zm)]
        if any(c is None or c[0] == 1 or c[1] == -1 for c in Cs): continue
        e = cls(Zp[0] * Zp[1], p, K); f = cls(Zp[2] * Zp[3], p, K)
        if e is None or f is None: continue
        if (e, f) == target: return (x, y)
    return None
def good_image(s1, s2, a, b, p):
    io = sqrtm1(p, 1) % p; img = set()
    for x in list(range(p)) + ['inf']:
        X, Y = (1, 0) if x == 'inf' else (x, 1)
        Zp, Zm = comps(X, Y, s1, s2, a, b, io, p)
        nz = [(u, w) for u, w in zip(Zp, Zm)]
        zero = [j for j, (u, w) in enumerate(nz) if u * w % p == 0]
        if len(zero) > 1: continue
        if any(leg(u * w, p) != 1 for j, (u, w) in enumerate(nz) if j not in zero): continue
        pick = [u if u % p else w for (u, w) in nz]
        img.add((leg(pick[0] * pick[1], p), leg(pick[2] * pick[3], p)))
    return img
got = 0; tried = 0
for t in range(2, TMAX, 2):
    r, s = q * t, 1; s1, s2 = r*r - 1, 2*r; a, b = s1 + s2, s1 - s2; N = r*r + 1
    Wp = s1**4 + 2*s1**3*s2 + 2*s1**2*s2**2 - 2*s1*s2**3 + s2**4; Wm = s1**4 - 2*s1**3*s2 + 2*s1**2*s2**2 + 2*s1*s2**3 + s2**4
    assert Wp * Wm == s1**8 + 14*s1**4*s2**4 + s2**8
    tried += 1
    Pc = set(); dead = False
    for n in (a, b, N, Wp, Wm):
        F = pari.factor(abs(n), 10**6); part = [int(x) for x in F[0]]
        small = [x for x in part if x < 10**12 or pari.isprime(x)]
        if any(x % 4 == 1 and leg(q, x) == -1 for x in small): dead = True; break
        Pc |= set(small)
        if len(small) < len(part): Pc |= set(fac(n))
        if any(x % 4 == 1 and leg(q, x) == -1 for x in Pc): dead = True; break
    if dead: continue
    conds = sorted(p for p in Pc if p % 4 == 1)
    Ps = set(fac(r - 1)) | set(fac(r + 1)) | set(fac(r)) - {2}
    if not all(leg(q, p) == 1 for p in conds): continue
    law5 = (5 in Ps) and leg(q, 5) == 1 or (5 not in Ps)
    got += 1
    e0 = core(a * b)
    # (ii) bad primes needing a witness
    need = sorted([q] + [p for p in Ps if p % 4 == 1 and p != q and leg(q, p) == -1])
    loc = {}
    for p in need:
        target = (ratcls(e0, p), ratcls(q, p))
        loc[p] = local_has(s1, s2, a, b, p, target) is not None
    # (iii) good primes
    bad = Pc | Ps | {2}
    kill = None; checked = []
    for p in range(5, PMAX, 4):
        if not pari.isprime(p) or p in bad: continue
        img = good_image(s1, s2, a, b, p)
        assert (leg(e0, p), 1) in img, ("degenerate class missing", t, p)
        if (leg(e0, p), leg(q, p)) not in img: kill = p; break
        checked.append(p)
    print(f"t={t}: q in B-kernel (certified, {len(conds)} condition primes; law at 5 ok: {law5}); "
          f"local witness for (e0,q) at {need}: {loc}; killed at good p = {kill} (largest survived: {max(checked) if checked else None})", flush=True)
    if got >= NEED: break
print("tried", tried, "fibres; q in the certified B-kernel on", got)
