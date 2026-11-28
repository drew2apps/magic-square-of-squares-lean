"""Written by an AI model (z24), not read by a person. The character 08LU (genus 3) alone: gcd and the set of
distinct L-polynomials over good fibres, at several primes, X_exc over the y-line and X5 over the x-line."""
import sys, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9, silent=True)
T = pari('x')
for p in [int(a) for a in sys.argv[1:]]:
    for base in ('y', 'x'):
        g = None; polys = set()
        rng = range(1, p) if base == 'y' else range(p)
        for z in rng:
            x0 = pari.Mod(z * z - 1, p) / pari.Mod(2 * z, p) if base == 'y' else pari.Mod(z, p)
            f = (x0**2 + T**2) * (1 + x0**2 * T**2) * ((x0 + 1)**2 * (T - 1)**2 + (x0 - 1)**2 * (T + 1)**2) \
                * ((x0 - 1)**2 * (T - 1)**2 + (x0 + 1)**2 * (T + 1)**2)
            if pari.poldegree(f) != 8 or pari.poldisc(f) == 0:
                continue
            cp = pari.hyperellcharpoly(f); polys.add(str(cp))
            g = cp if g is None else pari.gcd(g, cp)
        print('p = %d (%d mod 8), %s-line: %d distinct L-polys; gcd = %s' % (p, p % 8, base, len(polys), pari.factor(g) if pari.poldegree(g) > 0 else 1))
