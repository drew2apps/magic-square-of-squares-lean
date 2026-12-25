# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Falsifier (i) for B1, larger box: sigma = p + qi, |p|, |q| <= B, gcd(p, q) = 1, with z = b^2 sigma^4 + a^2 conj(sigma)^4
# equal to 2 * (a square in Z[i]) (i.e. (b^2 U^4 + a^2 V^4)/2 = Z3*conj(Z4) a square: class f = 1, a real point of D_f).
# Sieve: z/2 must be a square mod split primes (both embeddings i -> +-sqrt(-1)); survivors checked exactly.
# Written with Claude (an AI model), agent B1, 23 Dec 2026. Tier D.
import sys, math, numpy as np
from math import isqrt, gcd
def gsq(z):
    a, b = z; n = a*a + b*b
    if n == 0: return True
    rn = isqrt(n)
    if rn*rn != n: return False
    al2 = rn + a
    if al2 % 2: return False
    al2 //= 2; al = isqrt(al2)
    if al*al != al2: return False
    be2 = rn - al2; be = isqrt(be2)
    if be*be != be2: return False
    return 2*al*be == abs(b)
def gmul(z, w): return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])
PR = [p for p in range(10**4, 10**4 + 4000) if p % 4 == 1 and all(p % d for d in range(2, isqrt(p)+1))][:24]
def run(r, s, B):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
    P = np.arange(-B, B+1, dtype=np.int64); Q = np.arange(0, B+1, dtype=np.int64)
    pp, qq = np.meshgrid(P, Q, indexing='ij'); pp = pp.ravel(); qq = qq.ravel()
    keep = np.ones(pp.shape, bool)
    for p in PR:
        j = pow(2, (p-1)//4, p)
        for g in range(2, p):
            jj = pow(g, (p-1)//4, p)
            if jj*jj % p == p-1: j = jj; break
        for ii in (j, p - j):
            sg = (pp % p + ii*(qq % p)) % p; sb = (pp % p - ii*(qq % p)) % p
            s4 = sg*sg % p; s4 = s4*s4 % p; b4 = sb*sb % p; b4 = b4*b4 % p
            z = ((b*b % p)*s4 + (a*a % p)*b4) % p
            z = z*pow(2, p-2, p) % p
            # Euler criterion z^((p-1)/2) via repeated squaring (vectorized)
            e = (p-1)//2; res = np.ones_like(z); base = z.copy()
            while e:
                if e & 1: res = res*base % p
                base = base*base % p; e >>= 1
            keep &= (res != p-1)
        pp = pp[keep]; qq = qq[keep]; keep = keep[keep]
        if len(pp) < 1000: break
    hits = []
    for k in range(len(pp)):
        p_, q_ = int(pp[k]), int(qq[k])
        if (p_ == 0 and q_ == 0) or gcd(abs(p_), q_) != 1: continue
        sig = (p_, q_); sb = (p_, -q_)
        s4 = gmul(gmul(sig, sig), gmul(sig, sig)); b4 = gmul(gmul(sb, sb), gmul(sb, sb))
        z = (b*b*s4[0] + a*a*b4[0], b*b*s4[1] + a*a*b4[1])
        if z[0] % 2 or z[1] % 2: continue
        z2 = (z[0]//2, z[1]//2)
        if gsq(z2): hits.append((p_, q_, p_*q_ == 0 or abs(p_) == abs(q_)))
    return hits
if __name__ == '__main__':
    B = int(sys.argv[1])
    for arg in sys.argv[2:]:
        r, s = map(int, arg.split('+'))
        h = run(r, s, B)
        print(f"tau={r}+{s}i B={B}: real points of class f=1: {len(h)}; non-degenerate: {[x for x in h if not x[2]][:10]}", flush=True)
