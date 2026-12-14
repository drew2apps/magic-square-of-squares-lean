# Written with Claude (an AI model). Tier D. Level-2 classes on the genus-5 curve C5 of push_corner (Lucas form a = b):
#   1+x 1-2x 1+x / 1 1 1 / 1-x 1+2x 1-x  (e = 1):  pair b = (1, 1) so u_b = 4 (class 1); pairs d, e equal (z9, z1) =
#   (sqrt(1-x), sqrt(1+x)) with the same signs, so u_e = u_d; pair a = (sqrt(1-2x), sqrt(1+2x)).
# For each prime l = +-1 (mod 8) in [lo, hi] and each (chi(u_a), chi(u_d)) in {+-1}^2, search x in F_l with 1+-x, 1+-2x
# nonzero squares, a sign variant of pairs a and d with c_a/p and c_d nonzero squares (the point lies in V^(T),
# T = (p,1,1,1)), and u_a, u_d nonzero with these characters. Such an F_l-point lifts (Hensel; all roots simple units)
# to an l-adic point of V^(T) with level-2 tuple (chi(u_a), 1, chi(u_d), chi(u_d)).
import sys, random
sys.path.insert(0, '.')
from lev2 import two_sqrt_pi
from sympy import primerange
p = int(sys.argv[1]); lo = int(sys.argv[2]); hi = int(sys.argv[3])
X, Y = two_sqrt_pi(p)
def sqrt_mod(a, l):
    a %= l
    if a == 0: return 0
    if pow(a, (l-1)//2, l) != 1: return None
    if l % 4 == 3: return pow(a, (l+1)//4, l)
    q, s = l-1, 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while pow(z, (l-1)//2, l) != l-1: z += 1
    m, c, t, r = s, pow(z, q, l), pow(a, q, l), pow(a, (q+1)//2, l)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1: t2 = t2*t2 % l; i += 1
        b = pow(c, 1 << (m-i-1), l); m, c, t, r = i, b*b % l, t*b*b % l, r*b % l
    return r
def chi(a, l):
    a %= l
    return 0 if a == 0 else (1 if pow(a, (l-1)//2, l) == 1 else -1)
missing = []; count = 0
for l in primerange(max(lo, 7), hi + 1):
    if l % 8 not in (1, 7) or l == p: continue
    count += 1
    pinv = pow(p, l-2, l); inv2 = pow(2, l-2, l)
    need = {(1, 1), (1, -1), (-1, 1), (-1, -1)}
    rng = random.Random(l)
    for _it in range(min(4 * l, 400000)):
        x = rng.randrange(2, l - 1)
        v = [(1+x) % l, (1-x) % l, (1-2*x) % l, (1+2*x) % l]
        if any(w == 0 or chi(w, l) != 1 for w in v): continue
        z1, z9, z2, z8 = [sqrt_mod(w, l) for w in v]
        da = []
        for xx, yy in ((z2, z8), (l - z2, z8)):
            ca = (2 + xx + yy) % l
            if ca == 0 or chi(ca * pinv, l) != 1: continue
            Re = (xx + yy) * inv2 % l; Im = (yy - xx) * inv2 % l
            cp = (2 + 2 * (Re * (X*X - Y*Y) + 2 * Im * X * Y) * pinv) % l
            w = sqrt_mod(cp, l)
            if w is None or cp == 0: continue
            ua = (2 + w) % l or (2 - w) % l
            if ua: da.append(chi(ua, l))
        dd = []
        for xx, yy in ((z9, z1), (l - z9, z1)):
            cd = (2 + xx + yy) % l
            if cd == 0 or chi(cd, l) != 1: continue
            w = sqrt_mod(cd, l)
            ud = (2 + w) % l or (2 - w) % l
            if ud: dd.append(chi(ud, l))
        for a in da:
            for d in dd: need.discard((a, d))
        if not need: break
    if need: missing.append((l, sorted(need)))
print(f'p = {p}: primes l = +-1 mod 8 in [{lo}, {hi}]: {count}; with some (chi(u_a), chi(u_d)) not found on C5: {len(missing)}')
print(missing[:200])
