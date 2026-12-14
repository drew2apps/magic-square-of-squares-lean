# Written with Claude (an AI model). Tier D. push3_cong: is F_tau: y^2 = x(x - b^2)(x + a^2) isogenous (over Q, any
# twist by +-1, +-2) to push2_aprime's E_P: y^2 = x(x - s1^2)(x + s2^2)? (a_p comparison, 15 primes)
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
def curve(e1, e2): return pari.ellinit([0, -(e1 + e2), 0, e1*e2, 0])
P = [101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173]
for (r, s) in [(2, 1), (5, 2), (20, 7), (55, 52), (468, 379)]:
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
    EP = curve(s1*s1, -s2*s2)
    out = []
    for tw in (1, -1, 2, -2):
        F = curve(tw*b*b, -tw*a*a)
        out.append(all(pari.ellap(F, p) == pari.ellap(EP, p) for p in P if (2*a*b*s1*s2*(r*r + s*s)) % p))
    print((r, s), 'F^(tw) ~ E_P for tw in (1,-1,2,-2):', out)
