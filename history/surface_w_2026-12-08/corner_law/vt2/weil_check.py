# Written with Claude (an AI model). Tier D. Numerical sanity check of the Weil step of Finding 4: exact counts over F_l
# of the affine part of D1 (points of C5 with 1+-x, 1+-2x nonzero squares, signs of the four roots, and w_a, w_d with
# w_a^2 = c(eta'), w_d^2 = c_d nonzero) and the character sums S(f) = sum chi(f) over these points for f = u_a, u_d,
# u_a u_d. Compare |#D1 - l| with 2*25*sqrt(l) and |S(f)| with 2*(57 + 25)*sqrt(l) (+ bad points).
import sys
sys.path.insert(0, '.')
from lev2 import two_sqrt_pi

def chi(a, l):
    a %= l
    return 0 if a == 0 else (1 if pow(a, (l-1)//2, l) == 1 else -1)
def sqrt_mod(a, l):
    a %= l
    if a == 0: return 0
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
p = int(sys.argv[1]); X, Y = two_sqrt_pi(p)
for l in [int(x) for x in sys.argv[2].split(',')]:
    pinv = pow(p, l-2, l); inv2 = pow(2, l-2, l)
    nD1 = 0; S = {'u_a': 0, 'u_d': 0, 'u_a u_d': 0}
    for x in range(l):
        v = [(1+x) % l, (1-x) % l, (1-2*x) % l, (1+2*x) % l]
        if any(w == 0 or chi(w, l) != 1 for w in v): continue
        r1, r9, r2, r8 = [sqrt_mod(w, l) for w in v]
        for s1 in (1, -1):
            for s9 in (1, -1):
                for s2 in (1, -1):
                    for s8 in (1, -1):
                        z1, z9, z2, z8 = s1*r1 % l, s9*r9 % l, s2*r2 % l, s8*r8 % l
                        Re = (z2 + z8) * inv2 % l; Im = (z8 - z2) * inv2 % l
                        cp = (2 + 2 * (Re * (X*X - Y*Y) + 2 * Im * X * Y) * pinv) % l
                        cd = (2 + z9 + z1) % l
                        if cp == 0 or cd == 0 or chi(cp, l) != 1 or chi(cd, l) != 1: continue
                        wa, wd = sqrt_mod(cp, l), sqrt_mod(cd, l)
                        for ta in (1, -1):
                            for td in (1, -1):
                                ua = (2 + ta*wa) % l; ud = (2 + td*wd) % l
                                nD1 += 1
                                S['u_a'] += chi(ua, l); S['u_d'] += chi(ud, l); S['u_a u_d'] += chi(ua*ud, l)
    import math
    print(f'l={l}: #D1 affine good points = {nD1} (l = {l}; bound 50 sqrt l = {50*math.sqrt(l):.0f}); character sums', S,
          f'(bound 164 sqrt l = {164*math.sqrt(l):.0f})', flush=True)
