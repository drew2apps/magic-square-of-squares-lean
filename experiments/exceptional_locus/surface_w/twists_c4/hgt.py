# Written with Claude (an AI model), agent C4K. h(P1') on E'_k vs L = log(k N^2) (and vs W's F5 bound L/2 - log 2).
import sys, math; sys.path.insert(0, '.')
from ct import *
for k in [1, 17, 977, 5233, 50881]:
    pi = pi_of_k(k); mn, mx = 9, -9
    for (r, s, s1, s2) in fibres(k, 2, 14, 1):
        a, b = s1+s2, s1-s2; N = math.isqrt((s1*s1+s2*s2)//k); assert k*N*N == s1*s1+s2*s2
        E = pari.ellinit([0, 0, 0, pari(a*b*k)**2/4, 0]); P = [pari(k*b*b)/2, pari(k*k*b*b*N)/2]
        h = float(pari.ellheight(E, P)); L = math.log(k*N*N); d = h - (L/2 - math.log(2))
        mn, mx = min(mn, d), max(mx, d)
    print(k, 'h(P1\') - (L/2 - log2) in', round(mn, 4), round(mx, 4))
