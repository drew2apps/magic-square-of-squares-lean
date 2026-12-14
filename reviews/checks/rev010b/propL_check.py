# Written with Claude (an AI model). rev010_B: Proposition L (push_lawAB) on random p-adic points, own sampler.
# At a Q_p-point of F_tau (C1..C4, Wt nonzero squares), e = kappa(Z1 Z2), f = kappa(Z3 Z4) in Q_p*/(+-Q_p*^2),
# kappa(z) = class of 2(w+X) (sign of w with v(w+X) minimal), computed with PARI p-adic sqrt.
# (L1) e = ab at p = 2 and odd p | s1 s2 N W ; (L2) f = 1 at p = 2 and odd p | ab N W ;
# support: v_p(e) even for odd p not | ab ; v_p(f) even for odd p not | s1 s2 ; v_p(f) odd => p = +-1 mod 8.
import sys, random, math, json
sys.path.insert(0, '.')
import mydesc, sample_local as SL
pari = mydesc.pari
def forms_W(r, s):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
    return [((a, 0), (0, b)), ((b, 0), (0, a)), ((s1, s2), (s1, -s2)), ((s1, s2), (-s1, s2)), ((1, 0), (0, 1))], (s1, s2, a, b)
def mul(c1, c2, p):
    # product of classes (v, u) in Q_p*/+-Q_p*^2
    return ((c1[0] + c2[0]) % 2, c1[1] ^ c2[1])
def sample_points(p, forms, rng, nsamp, K=40):
    pts = []
    roots = []
    if p % 4 == 1:
        io = mydesc.iota(p); M = p**K
        for (ar, ai), (br, bi) in forms:
            for sg in (1, -1):
                A = (ar + sg*io*ai) % M; B = (br + sg*io*bi) % M
                if A % p: roots.append(('A', (-B * pow(A, -1, M)) % M))
                if B % p: roots.append(('B', (-A * pow(B, -1, M)) % M))
    for _ in range(nsamp):
        u = rng.random()
        if roots and u < 0.5:
            ch, x = rng.choice(roots); m = rng.randint(1, 10)
            x = x + p**m * rng.randrange(1, p**3)
            if ch == 'B' and x % p: continue
        elif u < 0.75:
            ch, x = 'A', rng.randrange(p**K)
        elif u < 0.9:
            ch, x = 'A', rng.randrange(p**6) * p**rng.randint(0, 4) + rng.choice([0, 1, -1, 2, -2]) * p**rng.randint(0, 3)
        else:
            ch, x = 'B', p * rng.randrange(p**(K-1)) * p**rng.randint(0, 3)
        t1, t2 = (x, 1) if ch == 'A' else (1, x)
        cl = []
        for F in forms:
            X, Y = mydesc.form_val(F, t1, t2)
            c = SL.cls_sample(p, X, Y)
            if c is None or c == 'ns': cl = None; break
            cl.append(c)
        if cl: pts.append(((t1, t2), cl))
    return pts
rng = random.Random(20261208)
stats = {}
fails = []
ntau = 0
while ntau < int(sys.argv[1]) if len(sys.argv) > 1 else 40:
    r = rng.randint(2, 400); s = rng.randint(1, r - 1)
    if math.gcd(r, s) != 1 or (r - s) % 2 == 0: continue
    ntau += 1
    forms, (s1, s2, a, b) = forms_W(r, s)
    N = r*r + s*s; W = s1**8 + 14*s1**4*s2**4 + s2**8
    types = {}
    for p in mydesc.primes_of(s1): types.setdefault(p, set()).add('s1')
    for p in mydesc.primes_of(s2): types.setdefault(p, set()).add('s2')
    for p in mydesc.primes_of(N): types.setdefault(p, set()).add('N')
    for p in [q for q in mydesc.primes_of(a)]: types.setdefault(p, set()).add('a')
    for p in [q for q in mydesc.primes_of(b)]: types.setdefault(p, set()).add('b')
    Wp = [int(q) for q in pari.factor(W, 10**5)[0] if int(q) < 10**5 and pari.isprime(q)]
    for p in Wp: types.setdefault(p, set()).add('W')
    types.setdefault(2, set()).add('2')
    for p in [3, 5, 7, 11, 13, 17]:
        types.setdefault(p, set()).add('good') if p not in types else None
    abc = mydesc.rclass(abs(a*b), 2)
    for p, ty in types.items():
        if p > 3000: continue
        pts = sample_points(p, forms, rng, 1500 if p < 200 else 600)
        abcls = mydesc.rclass(abs(a*b), p)
        L1 = p == 2 or (ty & {'s1', 's2', 'N', 'W'})
        L2 = p == 2 or (ty & {'a', 'b', 'N', 'W'})
        key = '/'.join(sorted(ty)) + ('' if p == 2 else (' p%8=' + str(p % 8)))
        st = stats.setdefault(key, [0, 0, 0])
        for (t1, t2), cl in pts:
            e = mul(cl[0], cl[1], p); f = mul(cl[2], cl[3], p)
            st[0] += 1
            bad = []
            if L1 and e != abcls: bad.append('L1')
            if L2 and f != (0, 0): bad.append('L2')
            if p != 2 and not (ty & {'a', 'b'}) and e[0] != abcls[0]: bad.append('supp_e')
            if p != 2 and not (ty & {'s1', 's2'}) and f[0] != 0: bad.append('supp_f')
            if p != 2 and f[0] == 1 and p % 8 not in (1, 7): bad.append('f_odd_not_pm1mod8')
            if bad:
                st[1] += 1; fails.append(((r, s), p, sorted(ty), (t1 % p**6, t2 % p**6), bad))
        st[2] += 1
print('tau tested', ntau)
for k, v in sorted(stats.items()): print('%-28s points %6d  violations %d  (prime instances %d)' % (k, v[0], v[1], v[2]))
print('violations total', len(fails)); print(fails[:10])
