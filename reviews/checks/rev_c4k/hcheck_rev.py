# Written with Claude (an AI model), reviewer rev_c4k. (1) PARI's ellheight normalisation vs Chan's hhat = lim h(nP)/n^2;
# (2) Lemma B3: hhat(P1) >= L - 2 log 2 on random W_k fibres (own fibre generator), P1 = (k^2N^2, 2k^2 N s1 s2) on
# y^2 = x^3 - (abk)^2 x, minimal twist; also hhat(P1') = hhat(P1)/2 on E'_k: y^2 = x^3 + (abk/2)^2 x.
import sys, random, math; import cypari2; pari = cypari2.Pari(); pari.allocatemem(10**9, silent=True)
from math import gcd, log
E = pari.ellinit([0, 0, 0, -36, 0]); P = [-3, 9]
Q = P
for n in range(6): Q = pari.elladd(E, Q, Q)
x = Q[0]; hx = math.log(max(abs(int(pari.numerator(x))), abs(int(pari.denominator(x)))))
print('PARI ellheight', float(pari.ellheight(E, P)), ' h(2^6 P)/4^6 =', hx/4**6)
def gmul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def gprime(p):
    for a in range(1, int(p**0.5)+1):
        b = int(round((p-a*a)**0.5))
        if b*b == p - a*a: return (a, b) if b % 4 == 0 else (b, a)
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); rmax = int(sys.argv[3])
ks = [int(t) for t in sys.argv[4].split(',')]
worst = {}
for k in ks:
    ps = [int(p) for p in pari.factor(k)[0]]
    cnt = 0
    while cnt < n:
        pi = (1, 0)
        for p in ps:
            g = gprime(p); pi = gmul(pi, g if rng.random() < .5 else (g[0], -g[1]))
        r = rng.randint(2, rmax); s = rng.randint(-r+1, r-1)
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        T = gmul(pi, gmul((r, s), (r, s))); g = gcd(T[0], T[1]); s1, s2 = T[0]//g, T[1]//g
        if s1 % 2 == 0: s1, s2 = s2, s1      # s1 odd
        if s2 % 4: continue
        cnt += 1
        N2 = (s1*s1 + s2*s2)//k; assert N2*k == s1*s1 + s2*s2
        N = math.isqrt(N2); assert N*N == N2
        a, b = s1 + s2, s1 - s2; L = log(k*N2)
        Eabk = pari.ellinit([0, 0, 0, -(a*b*k)**2, 0]); P1 = [k*k*N2, 2*k*k*N*s1*s2]
        assert pari.ellisoncurve(Eabk, P1)
        h1 = float(pari.ellheight(Eabk, P1))
        Ep = pari.ellinit([0, 0, 0, pari((a*b*k)**2)/4, 0]); P1p = [pari(k*b*b)/2, pari(k*k*b*b*N)/2]
        assert pari.ellisoncurve(Ep, P1p)
        h1p = float(pari.ellheight(Ep, P1p))
        d = h1 - (L - 2*log(2))
        key = k
        worst.setdefault(key, [1e9, 0, 0]); w = worst[key]
        w[0] = min(w[0], d); w[1] = max(w[1], abs(h1 - 2*h1p)/h1); w[2] += 1
for k, w in worst.items(): print('k', k, 'fibres', w[2], 'min hhat(P1) - (L - 2log2) =', round(w[0], 4), 'max rel |hhat(P1) - 2hhat(P1\')| =', w[1])
