# Written with Claude (an AI model). Tier D. Search Q(i)-points of H: w^2 = (s1^2 - s2^2 x^4)(s1^2 x^4 - s2^2) with
# x = (a + b i)/(c + d i) of small height, x^4 != 0, 1, oo. These give points of Y over quadratic extensions on which
# Galois acts as tau3 (so Psi_c is not forced to vanish): informative test points for C0.
import sys, math, itertools
import cypari2
P = cypari2.Pari(); nf = P('nfinit(w^2+1)'); W = P('Mod(w, w^2+1)')
r, s, B = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
s1, s2 = r*r - s*s, 2*r*s
seen = set(); found = []
rng = range(-B, B+1)
for a, b, c, d in itertools.product(rng, rng, rng, rng):
    if (c, d) == (0, 0) or (a, b) == (0, 0): continue
    x = (a + b*W)/(c + d*W)
    key = str(x)
    if key in seen: continue
    seen.add(key)
    if x**4 == 1: continue
    hv = (s1**2 - s2**2*x**4)*(s1**2*x**4 - s2**2)
    if len(P.nfroots(nf, P('x^2') - P.lift(hv))) > 0:
        found.append(key)
print(r, s, 'H(K) points with small x (excluding x^4 = 0, 1):', found[:20], len(found))
