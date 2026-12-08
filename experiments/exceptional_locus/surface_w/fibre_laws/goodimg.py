# Written with Claude (an AI model). Pair image at a GOOD prime p (p odd, not dividing s1 s2 a b N W) from the
# F_p points of the smooth model (fibre product of the five conics w_j^2 = C_j over P^1): at x with all C_j(x) != 0
# the class of w_j + X_j is its residue symbol (sign of w_j chosen with w_j + X_j != 0 mod p); at a branch point of
# conic j (C_j(x) = 0) the class is that of X_j (w_j is small on that residue disc). Returns the set of relative
# pairs (chi(e/e0), chi(f)) in {0,1}^2 (0 = residue). For p = 3 mod 4 everything is trivial modulo +-.
import sys
from math import gcd

def forms(r, s):
    s1, s2 = r*r - s*s, 2*r*s
    return s1, s2, [((s1+s2), 0, 0, (s1-s2)), ((s1-s2), 0, 0, (s1+s2)), (s1, s1, s2, -s2), (s1, -s1, s2, s2), (1, 0, 0, 1)]

def chi(u, p):
    u %= p
    return 0 if pow(u, (p-1)//2, p) == 1 else 1

def sqrt_tab(p):
    T = {}
    for w in range(p): T.setdefault(w*w % p, w)
    return T

def good_pair_image(r, s, p, T=None):
    s1, s2, fs = forms(r, s)
    if T is None: T = sqrt_tab(p)
    e0 = abs((s1+s2)*(s1-s2))
    ce0 = chi(e0, p)
    img = set()
    pts = [(x, 1) for x in range(p)] + [(1, 0)]
    for (t1, t2) in pts:
        cl = []
        ok = True
        for (A, B, C, D) in fs:
            X = (A*t1 + B*t2) % p; Y = (C*t1 + D*t2) % p
            Nn = (X*X + Y*Y) % p
            if Nn == 0:
                if X == 0: ok = False; break   # cannot happen at a good prime
                cl.append(chi(X, p)); continue
            if Nn not in T: ok = False; break
            w = T[Nn]
            z = (w + X) % p
            if z == 0: z = (-w + X) % p
            cl.append(chi(z, p))
        if not ok: continue
        img.add(((cl[0] ^ cl[1] ^ ce0), cl[2] ^ cl[3]))
    return img

def is_good(r, s, p):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1+s2, s1-s2; N = r*r + s*s
    W = s1**8 + 14*s1**4*s2**4 + s2**8
    return all(v % p for v in (2, s1, s2, a, b, N, W))

if __name__ == '__main__':
    r, s = int(sys.argv[1]), int(sys.argv[2])
    for p in range(5, int(sys.argv[3]), 4):
        if all(p % k for k in range(2, int(p**.5)+1)) and is_good(r, s, p):
            print(p, sorted(good_pair_image(r, s, p)))
