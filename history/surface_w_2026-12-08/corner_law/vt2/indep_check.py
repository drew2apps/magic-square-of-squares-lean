# Written with Claude (an AI model). Tier D. Independent re-computation of the level-2 classes, to test lev2.level2:
# Gaussian arithmetic over Q_l (pairs (re, im)), eta_k from the roots, w = sqrt(N(1+eta)), mu = (1+eta)/w, check
# mu^2 = eta (exactly, to precision), u = N(1 + mu); for pair a, eta' = eta_a * conj(pi)^2 / p, check c(eta') = c_a p
# mod squares, mu_a^2 = eta', u_a = N(1 + mu_a). Points: random l-adic points from the samplers of img_l.py.
import sys, random
sys.path.insert(0, '.')
sys.path.insert(0, '../corner')
import cypari2
from lev2 import level2, two_sqrt_pi, cls, magic_ok
from img_l import lucas_point, PREC
from odd_point import build
pari = cypari2.Pari()
def gm(a, b): return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])
def gN(a): return a[0]**2 + a[1]**2
def small(x, l): return x == 0 or int(pari.valuation(x, l)) >= PREC - 15
p = int(sys.argv[1]); X, Y = two_sqrt_pi(p)
tot = agree = 0
for l in [int(x) for x in sys.argv[2].split(',')]:
    random.seed(l); n = 0
    for it in range(4000):
        if l % 4 == 1 and it % 2 == 0:
            O = pari(f"O({l}^{PREC+10})")
            va, vb = random.randint(-4, 4), random.randint(-4, 4)
            if va + vb == 0 or va - vb == 0: continue
            try: z = build(l, pari(l)**va*(random.randint(1, l**8) + O), pari(l)**vb*(random.randint(1, l**8) + O))
            except Exception: continue
        else:
            vs = [-4, -2, 0, 0, 1]
            sd = pari(l)**random.choice(vs)*(random.randint(1, l**10) + pari(f"O({l}^{PREC})"))
            se = pari(l)**random.choice(vs)*(random.randint(1, l**10) + pari(f"O({l}^{PREC})"))
            z = lucas_point(l, sd, se)
        if z is None: continue
        z = tuple(w + pari(f"O({l}^{PREC})") for w in z)
        if not magic_ok(z, l, PREC): continue
        L = level2(z, l, p, (X, Y))
        if not L: continue
        z1, z2, z3, z4, z5, z6, z7, z8, z9 = z
        pairs = [(z2, z8), (z4, z6), (z9, z1), (z7, z3)]
        mine = []
        ok = True
        for k, (x, y) in enumerate(pairs):
            opts = set()
            for xx, yy in ((x, y), (-x, y)):
                eta = ((xx + yy)/2, (yy - xx)/2)
                assert small(gN(eta) - 1, l)
                if k == 0:
                    pc = (pari(X), pari(-Y)); e2 = gm(gm(eta, pc), pc); eta = (e2[0]/p, e2[1]/p)
                g = (1 + eta[0], eta[1]); c = gN(g)
                if c == 0 or not pari.issquare(c): continue
                if k == 0 and not pari.issquare(c * (2 + xx + yy) * p): ok = False
                if k > 0 and not pari.issquare(2 + xx + yy): continue
                w = pari.sqrt(c); mu = (g[0]/w, g[1]/w)
                m2 = gm(mu, mu)
                if not (small(m2[0] - eta[0], l) and small(m2[1] - eta[1], l)): ok = False
                u = gN((1 + mu[0], mu[1]))
                if u == 0 or small(u, l): u = gN((1 - mu[0], -mu[1]))
                opts.add(cls(u, l))
            mine.append(sorted(opts))
        mineset = set((a, b, d, e) for a in mine[0] for b in mine[1] for d in mine[2] for e in mine[3])
        tot += 1; n += 1
        if ok and mineset == set(L): agree += 1
        elif tot - agree <= 5: print('  DISAGREE at l =', l, 'lev2:', sorted(L), 'indep:', sorted(mineset), 'ok', ok)
        if n >= 150: break
    print('l =', l, 'points compared:', n, flush=True)
print('total', tot, 'agree', agree)
