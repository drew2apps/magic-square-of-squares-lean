# Written with Claude (an AI model). Tier D. Sanity check of the mechanism behind (D1): its proof uses only
# Z1(sigma) = s1 sigma^2 + s2 conj(sigma)^2 in Q(i)^2 (sigma primitive). So the genus-one curve
# {sigma : Z1(sigma) in Q(i)^2} must have NO rational point when some p = 1 mod 4 with v_p(s1) odd has (s2/p) = -1,
# and may have points otherwise. Search sigma = p + iq, gcd = 1, |p|, |q| <= H.
import sys
from math import gcd, isqrt
import cypari2
pari = cypari2.Pari()
def issq(n): return n >= 0 and isqrt(n)**2 == n
def gsq(x, y):
    if x == 0 and y == 0: return True
    w2 = x*x + y*y; w = isqrt(w2)
    if w*w != w2: return False
    v = 2*(w + x) if w + x else 2*(x - w)
    return issq(abs(v))
def vp(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
H = 150; res = []
from math import gcd as g
cnt_pred_none = cnt_viol = cnt_pts = 0
for r in range(2, 23):
    for s in range(1, r):
        if g(r, s) != 1 or (r - s) % 2 == 0: continue
        s1, s2 = r*r - s*s, 2*r*s
        d1fail = any(int(p) % 4 == 1 and vp(s1, int(p)) % 2 and pow(s2 % int(p), (int(p) - 1)//2, int(p)) != 1 for p in pari.factor(s1)[0])
        found = []
        for p in range(-H, H + 1):
            for q in range(0, H + 1):
                if g(abs(p), q) != 1 or (p == 0 and q == 0): continue
                X = p*p - q*q; Y = 2*p*q       # sigma^2 = X + iY, conj(sigma)^2 = X - iY
                Zx, Zy = (s1 + s2)*X, (s1 - s2)*Y
                if gsq(Zx, Zy): found.append((p, q)); break
            if found: break
        cnt_pred_none += d1fail; cnt_pts += bool(found)
        if d1fail and found: cnt_viol += 1; res.append(((r, s), found[0]))
print(f'tau with r < 23: (D1) predicts no point on {cnt_pred_none}; points found on {cnt_pts} fibres; violations {cnt_viol} {res[:3]}')
