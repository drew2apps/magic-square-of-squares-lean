# Written with Claude (an AI model). Tier D. Check a global level-2 tuple u = (u_a, u_b, u_d, u_e) for T = (p,1,1,1)
# at every place: 2, p, the primes of u, and every prime l <= B. At each place the target is the local class tuple of
# u; a witness is an explicit local point of V^(T) with that level-2 tuple:
#   l = 1, 7 mod 8 or 3, 5 mod 8, l not dividing u: smooth F_l-point (random (s_d, s_e); Hensel lift; u_k units);
#   fallback and l | 2 p u: the l-adic samplers of img_l.py / img_p.py (points rebuilt, eight line sums checked).
import sys, random, json
sys.path.insert(0, '.')
sys.path.insert(0, '../corner')
from sympy import primerange, legendre_symbol as Lg, factorint
from lev2 import two_sqrt_pi
from img_l import full_image
p = int(sys.argv[1]); u = tuple(int(x) for x in sys.argv[2].split(',')); B = int(sys.argv[3])
lo = int(sys.argv[4]) if len(sys.argv) > 4 else 2
XY = two_sqrt_pi(p)
supp = sorted(set(q for x in u for q in factorint(x)))

def gcls(x, l):
    if l == 2: return str(x % 8)
    v = 0; w = x
    while w % l == 0: w //= l; v += 1
    if l % 8 in (3, 5) and l != p: return 'p' if v % 2 else '1'
    chi = Lg(w % l, l)
    return ('p' if v % 2 else '') + ('e' if chi == -1 else '') or '1'

def fl_random(l, want, tries):
    """random smooth F_l-points; want = tuple of '1'/'e' (Legendre of u_k; all '1' when 2 is a non-square)."""
    X, Y = XY
    sq = {}
    for x in range(1, l): sq.setdefault(x*x % l, x)
    two_sq = (2 in sq)
    pinv = pow(p, l-2, l); inv2 = pow(2, l-2, l); tp = p % l; tpinv = pow(tp, l-2, l)
    def chi(a): a %= l; return 0 if a == 0 else (1 if a in sq else -1)
    rnd = random.Random(l)
    for _ in range(tries):
        sd = rnd.randrange(l); se = rnd.randrange(l)
        sa, sb = (sd + se) % l, (sd - se) % l
        vals = [(1+sd) % l, (1-sd) % l, (1+se) % l, (1-se) % l, (1+sa) % l, (1-sa) % l, (1+sb) % l, (1-sb) % l]
        if any(v == 0 or v not in sq for v in vals): continue
        z1, z9, z3, z7, z8, z2, z6, z4 = [sq[v] for v in vals]
        pairs = [(z2, z8), (z4, z6), (z9, z1), (z7, z3)]
        ok = True; choice = []
        for k, (x, y) in enumerate(pairs):
            got = None
            for sgn, (xx, yy) in ((1, (x, y)), (-1, (l - x, y))):
                c = (2 + xx + yy) % l
                if c == 0: continue
                if chi(c * (tpinv if k == 0 else 1)) != 1: continue
                if k == 0:
                    Re = (xx + yy) * inv2 % l; Im = (yy - xx) * inv2 % l
                    cp = (2 + 2 * (Re * (X*X - Y*Y) + 2 * Im * X * Y) * pinv) % l
                    if cp == 0 or cp not in sq: continue
                    w = sq[cp]
                else:
                    w = sq[c]
                uu = (2 + w) % l
                if uu == 0: uu = (2 - w) % l
                if uu == 0: continue
                cl = ('1' if chi(uu) == 1 else 'e') if two_sq else '1'
                if cl == want[k]: got = sgn; break
            if got is None: ok = False; break
            choice.append(got)
        if ok: return ('F_l point', sd, se, tuple(choice))
    return None

res = {}; missing = []; nontriv = 0
places = sorted(set([2] + [l for l in primerange(3, B + 1)] + supp + [p]))
places = [l for l in places if l >= lo]
for l in places:
    tgt = tuple(gcls(x, l) for x in u)
    if l == p:
        from img_p import run
        img, n, bad, notT, rows = run(p, 400, seed=7)
        # translate target at p: classes in Q_p*/squares
        w = ('image at p (split model points, Finding 1)', len(img)) if tgt in img else None
    elif l in supp or l == 2:
        img, st = full_image(l, p, 3000, seed=l, stop_at=tgt)
        w = (('l-adic point',) + tuple(str(x) for x in img[tgt])) if tgt in img else None
    else:
        want = tuple('e' if 'e' in c else '1' for c in tgt)
        w = fl_random(l, want, 400000 if l < 3000 else 200000)
        if w is None:
            img, st = full_image(l, p, 1500, seed=l, stop_at=tgt)
            w = (('l-adic point',) + tuple(str(x) for x in img[tgt])) if tgt in img else None
    if tgt != ('1', '1', '1', '1'): nontriv += 1
    res[l] = {'target': tgt, 'witness': w}
    if w is None: missing.append((l, tgt))
    if w is None or l in supp or l <= 2 or l == p:
        print(l, l % 16, 'target', ','.join(tgt), '->', w, flush=True)
print(f'u = {u}, primes of u {supp}; places checked: {len(places)} (2, p, primes of u, all l <= {B}); nontrivial targets {nontriv}; without witness: {missing}')
json.dump({str(k): v for k, v in res.items()}, open(f'check_u_{p}_{"_".join(map(str, u))}_{B}.json', 'w'), default=str)
