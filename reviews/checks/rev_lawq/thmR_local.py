# Written with Claude (an AI model). rev_lawq: own local test of Theorem R (and of lemmas (a)-(d)).
# Fibre T = pi tau^2/g = s1 + i s2 of W_k. Local points: integer (t1, t2), primitive, at which all five forms
# C1..C4, C5 = k(t1^2+t2^2) are l-adic squares (so (t1:t2) is literally a Q_l-point). f-class at the point:
# Z3 Z4 = X + iY, w = sqrt_l(C3 C4), f = class of 2(w + X) in Q_l*/(+-Q_l*^2).
# Lemma checks: (a) l = 2: f in +-Q_2*^2; (b,c) odd l | s1^2+s2^2: f in Q_l*^2; (d) odd q | s1 s2: v_q(f) odd => (2/q) = 1.
# Falsifier search: global odd squarefree f supported on primes q | s1 s2, realised (by sampled local points) at 2,
# at every odd l | k N and at every q | f, with prod_{p|k}(f/p)_4 = -1 (Theorem R says impossible). Sound: sampled
# points are genuine local points, so "realised" is never a false positive.
import sys, math, random, json, itertools
import cypari2
from sympy import factorint
sys.path.insert(0, '<workspace>/conductor/next/rev_lawq')
from rlib import gauss_pi, prim, quart, leg, core, gmul
pari = cypari2.Pari()
seed = int(sys.argv[1]); NF = int(sys.argv[2]); NS = int(sys.argv[3]); out = sys.argv[4]
random.seed(seed)
KS = [17, 41, 97, 977, 2753, 1241, 1513, 73, 89, 113, 697, 5233]

def is_lsq(n, l):
    if n == 0: return False
    v = 0
    while n % l == 0: n //= l; v += 1
    if v % 2: return False
    if l == 2: return n % 8 == 1
    return pow(n % l, (l-1)//2, l) == 1

def fclass(X, CC, l, M=40):
    """class of 2(w + X), w = l-adic sqrt of CC (CC an l-adic square); returns (v mod 2, unit class) with unit class
    in {1, nonres} for odd l (as +1/-1) and in Z/8 units mod +-1 (1 or 3) for l = 2"""
    w = pari('sqrt(%d + O(%d^%d))' % (CC, l, M))
    z = 2*(w + X)
    if z == 0:
        z = 2*(-w + X)
    v = int(pari.valuation(z, l))
    u = z / pari(l)**v
    ui = int(pari.lift(u)) if l != 2 else int(pari.lift(u)) % 8
    if l == 2:
        cl = ui % 8
        cl = 1 if cl in (1, 7) else 3      # mod +-1: {1,7} ~ 1, {3,5} ~ 3
        return (v % 2, cl)
    if l % 4 == 3: return (v % 2, 1)
    return (v % 2, 1 if pow(ui % l, (l-1)//2, l) == 1 else -1)

def fclass_of_int(f, l):
    v = 0; n = f
    while n % l == 0: n //= l; v += 1
    if l == 2:
        cl = n % 8; return (v % 2, 1 if cl in (1, 7) else 3)
    if l % 4 == 3: return (v % 2, 1)
    return (v % 2, 1 if pow(n % l, (l-1)//2, l) == 1 else -1)

def local_classes(s1, s2, k, l, NS, M=6):
    mod = l**M
    seen = set(); npts = 0
    for _ in range(NS):
        t1 = random.randrange(mod); t2 = random.randrange(mod)
        if t1 % l == 0 and t2 % l == 0: continue
        a, b = s1 + s2, s1 - s2
        C = [a*a*t1*t1 + b*b*t2*t2, b*b*t1*t1 + a*a*t2*t2, s1*s1*(t1+t2)**2 + s2*s2*(t1-t2)**2,
             s1*s1*(t1-t2)**2 + s2*s2*(t1+t2)**2, k*(t1*t1 + t2*t2)]
        if not all(is_lsq(c, l) for c in C): continue
        npts += 1
        X3, Y3 = s1*(t1+t2), s2*(t1-t2); X4, Y4 = s1*(t1-t2), s2*(t1+t2)
        X = X3*X4 - Y3*Y4
        seen.add(fclass(X, C[2]*C[3], l))
    return seen, npts

fo = open(out, 'w'); tot = {'fibres': 0, 'lemma_viol': 0, 'admissible_f': 0, 'falsifiers': 0, 'odd_vq_seen': 0}
for it in range(NF):
    k = random.choice(KS); P = sorted(factorint(k)); pi = gauss_pi(k)
    while True:
        r = random.randint(2, 60); s = random.randint(-r, r)
        if math.gcd(r, s) == 1 and (r - s) % 2: break
    s1, s2 = prim(gmul(pi, gmul((r, s), (r, s))))
    N2 = (s1*s1 + s2*s2)//k; Nn = math.isqrt(N2); assert Nn*Nn == N2
    Lkn = sorted(set(factorint(k)) | set(factorint(Nn)))
    Q = sorted(q for q in factorint(abs(s1*s2)) if q > 2)
    rec = {'k': k, 'tau': (r, s), 'T': (s1, s2), 'viol': []}
    loc = {}
    c2, n2 = local_classes(s1, s2, k, 2, NS, 9)
    loc[2] = c2
    if any(c != (0, 1) for c in c2): rec['viol'].append(('a', 2, sorted(c2)))
    for l in Lkn:
        cl, nl = local_classes(s1, s2, k, l, NS, 4)
        loc[l] = cl
        if any(c != (0, 1) for c in cl): rec['viol'].append(('bc', l, sorted(cl)))
    for q in Q:
        cq, nq = local_classes(s1, s2, k, q, NS, 4)
        loc[q] = cq
        if any(c[0] == 1 for c in cq):
            tot['odd_vq_seen'] += 1
            if leg(2, q) != 1: rec['viol'].append(('d', q, sorted(cq)))
    # falsifier search over global f supported on Q
    adm = []
    for rr in range(0, min(len(Q), 4) + 1):
        for qs in itertools.combinations(Q, rr):
            f = 1
            for q in qs: f *= q
            ok = all(fclass_of_int(f, l) in loc[l] for l in [2] + Lkn) and all(fclass_of_int(f, q) in loc[q] for q in qs)
            if ok:
                if any(f % p == 0 or leg(f, p) != 1 for p in P):
                    rec['viol'].append(('leg', f)); continue
                Qf = 1
                for p in P: Qf *= quart(f, p)
                adm.append((f, Qf))
                if Qf != 1: rec['viol'].append(('FALSIFIER', f))
    rec['adm'] = adm
    tot['fibres'] += 1; tot['lemma_viol'] += sum(1 for v in rec['viol'] if v[0] in ('a', 'bc', 'd', 'leg'))
    tot['admissible_f'] += len(adm); tot['falsifiers'] += sum(1 for v in rec['viol'] if v[0] == 'FALSIFIER')
    fo.write(json.dumps(rec) + '\n'); fo.flush()
print('seed', seed, tot)
