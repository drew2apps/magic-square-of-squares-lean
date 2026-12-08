# Written with Claude (an AI model). rev010_B: coordinator item (b). Theorem T (push3_cong) needs rank 0 of BOTH
# F_tau^(1), F_tau^(-1) to exclude f = 1 at non-degenerate sigma; X8's step C (R3) claims EITHER suffices for points
# with rational parameter. Test: search sigma = p + iq (|p|,|q| <= B) with Z3 Z4(tau, sigma) = t1^2 tau^4 - t2^2 conj(tau)^4
# a square in Q(i) (relaxed f = 1 condition, sigma^2 = t1 + i t2), on fibres classified by (rank F^(1), rank F^(-1)).
import sys, math, json, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
def gmul(a, b): return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])
def gsq_root(z):
    # return Gaussian integer w with w^2 = z, or None
    X, Y = z; n = X*X + Y*Y; w = math.isqrt(n)
    if w*w != n: return None
    # w^2 = (c^2 + d^2)^2, c^2 - d^2 = X, 2cd = Y  -> c^2 = (w + X)/2
    for sgn in (1,):
        c2 = (w + X); 
        if c2 % 2: return None
        c2 //= 2; c = math.isqrt(c2)
        if c*c != c2: return None
        d2 = w - c2; d = math.isqrt(d2)
        if d*d != d2: return None
        for dd in (d, -d):
            if (c*c - dd*dd, 2*c*dd) == (X, Y): return (c, dd)
    return None
B = int(sys.argv[1]); R = int(sys.argv[2])
res = []
for r in range(2, R + 1):
    for s in range(1, r):
        if math.gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
        t2_ = gmul((s1, s2), (s1, s2)); tb2 = gmul((s1, -s2), (s1, -s2))   # tau^4, conj(tau)^4
        ranks = []
        for dd in (1, -1):
            E = pari.ellinit([0, dd*(a*a - b*b), 0, -a*a*b*b, 0])
            ranks.append([int(x) for x in pari.ellrank(E)[:2]])
        hits = []
        for p in range(0, B + 1):
            for q in range(-B, B + 1):
                if math.gcd(p, abs(q)) != 1: continue
                t1, t2 = p*p - q*q, 2*p*q
                if t1*t2 == 0: continue        # degenerate sigma (real/imaginary/(1+-i)Q)
                z = (t1*t1*t2_[0] - t2*t2*tb2[0], t1*t1*t2_[1] - t2*t2*tb2[1])
                if gsq_root(z) is not None or gsq_root((-z[0], -z[1])) is not None:
                    hits.append((p, q))
        rec = {'tau': [r, s], 'rank F(1)': ranks[0], 'rank F(-1)': ranks[1], 'nondeg sigma with Z3Z4 square': hits[:6], 'n': len(hits)}
        res.append(rec); print(json.dumps(rec), flush=True)
