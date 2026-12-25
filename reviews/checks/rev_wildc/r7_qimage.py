# Written with Claude (an AI model). rev_wildC: the five-class local image at p = q on the C21 fibres, restricted to
# points whose pair class f has odd q-valuation; which of the 16 candidates kappa * (q^al1..q^al5)
# (al1 = al2, al3 + al4 odd; kappa in {kappa0, kappa0'}) are realized. Also chi_q(1+i) and q mod 16.
import sys, random, math
src = open('r6_fiveclass.py').read().split('for q, t in')[0]
ns = {}; exec(src, ns)
cls, ratcls, comps, sqrtm1, kap, leg = ns['cls'], ns['ratcls'], ns['comps'], ns['sqrtm1'], ns['kap'], ns['leg']
random.seed(99)
def image_at(s1, s2, a, b, p, tries, K=24):
    M = p**K; io = sqrtm1(p, K); seen = {}
    roots = [0]
    for (A_, B_) in [(a, io*b), (a, -io*b), (b, io*a), (b, -io*a), (s1+io*s2, s1-io*s2), (s1-io*s2, s1+io*s2),
                     (s1+io*s2, -(s1-io*s2)), (s1-io*s2, -(s1+io*s2)), (1, io), (1, -io)]:
        if A_ % p: roots.append((-B_ * pow(A_, -1, M)) % M)
    for k in range(tries):
        if k % 5 == 0:
            x, y = random.randrange(M), 1
            if random.random() < 0.2: x, y = 1, p * random.randrange(M // p)
        else:
            x0 = random.choice(roots); j = random.randint(1, 7); x, y = (x0 + p**j * random.randrange(M)) % M, 1
        Zp, Zm = comps(x, y, s1, s2, a, b, io, M)
        Cs = [cls(u * w, p, K) for u, w in zip(Zp, Zm)]
        if any(c is None or c[0] == 1 or c[1] == -1 for c in Cs): continue
        cl = tuple(cls(z, p, K) for z in Zp)
        if None in cl: continue
        seen[cl] = seen.get(cl, 0) + 1
    return seen
for q, t in [(1889, 124), (130841, 170), (130841, 598)]:
    r = q*t; s1, s2 = r*r - 1, 2*r; a, b = s1 + s2, s1 - s2
    io = sqrtm1(q, 1) % q
    k0 = (kap((a, 0)), kap((b, 0)), kap((s1, s2)), kap((s1, s2)), 1)
    k0p = (kap((0, 2*b)), kap((0, 2*a)), kap((2*s1, -2*s2)), kap((-2*s1, 2*s2)), kap((0, 2)))
    seen = image_at(s1, s2, a, b, q, 150000)
    odd_f = {c for c in seen if (c[2][0] + c[3][0]) % 2 == 1}
    cands = []
    for base, nm in ((k0, "k0"), (k0p, "k0'")):
        for al in [(0,0,1,0,0), (0,0,0,1,0), (0,0,1,0,1), (0,0,0,1,1), (1,1,1,0,0), (1,1,0,1,0), (1,1,1,0,1), (1,1,0,1,1)]:
            c = tuple(d * q**e for d, e in zip(base, al)); cands.append((nm + str(al), tuple(ratcls(d, q) for d in c)))
    hit = [nm for nm, tg in cands if tg in seen]
    print(f"q={q} (q mod 16 = {q % 16}, chi_q(1+i) = {leg(1 + io, q)}) t={t}: {len(seen)} local five-classes seen, "
          f"{len(odd_f)} with odd v_q(f): {sorted(odd_f)}; base classes at q: k0 {tuple(ratcls(d, q) for d in k0)}, "
          f"k0' {tuple(ratcls(d, q) for d in k0p)}; candidates realized: {hit if hit else 'NONE'}", flush=True)
