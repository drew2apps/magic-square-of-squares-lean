"""Written by an AI model (z24), not read by a person.
Second implementation of the trace test, at other primes than qcheck.py, own forms from the prose:
X_exc fibred over the y-line (x = (y^2-1)/(2y)), fibre over y0 = (Z/2)^5-cover of the t-line with forms
F0 = x^2+t^2, F8 = 1+x^2 t^2, L, U (as in XEXC_GEOMETRY.md section 1) and 2(t^2+1).
For each of the 26 characters of positive genus: gcd over all good y0 in F_p of the L-polynomials."""
import itertools, sys, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9, silent=True)
T = pari('x')
def forms(x0):
    return {'0': x0**2 + T**2, '8': 1 + x0**2 * T**2,
            'L': (x0 + 1)**2 * (T - 1)**2 + (x0 - 1)**2 * (T + 1)**2,
            'U': (x0 - 1)**2 * (T - 1)**2 + (x0 + 1)**2 * (T + 1)**2,
            't': 2 * (T**2 + 1)}
chars = [S for r in range(2, 6) for S in itertools.combinations('08LUt', r)]
assert len(chars) == 26
for p in [int(a) for a in sys.argv[1:]]:
    res = {}
    for S in chars:
        g = None; used = 0
        for y0 in range(1, p):
            x0 = pari.Mod(y0 * y0 - 1, p) / pari.Mod(2 * y0, p)
            F = forms(x0)
            f = pari.Mod(1, p)
            for j in S:
                f = f * F[j]
            if pari.poldegree(f) != 2 * len(S) or pari.poldisc(f) == 0:
                continue
            cp = pari.hyperellcharpoly(f); used += 1
            g = cp if g is None else pari.gcd(g, cp)
            if pari.poldegree(g) == 0:
                break
        res[S] = (int(pari.poldegree(g)), used)
    bad = [S for S, (d, _) in res.items() if d > 0]
    print('p = %d: characters with gcd of positive degree: %s' % (p, [''.join(S) for S in bad]))
