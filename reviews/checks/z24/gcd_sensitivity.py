"""Written by an AI model (z24), not read by a person.
Sensitivity of the Frobenius-gcd test (qcheck.py's method): on the pencil s = x/t, the factor y^2 = 1 + s^2 t^4
(j = 1728) is a twist of a constant curve by a(a^2-1), s = 2a/(a^2-1).  Over the a-line the gcd should be 1
(the twist varies: isotrivial but not constant, invisible to q); over the base w^2 = a(a^2-1) it is constant,
so restricted to the a with a(a^2-1) a nonzero square mod p the gcd must be the constant polynomial."""
import cypari2
pari = cypari2.Pari()
x = pari('x')
for p in (43, 41, 53, 61, 73, 89):
    g_all = None; g_sq = None; nall = nsq = 0
    for a in range(p):
        d = (a * a - 1) % p
        if d == 0 or a == 0:
            continue
        s = pari.Mod(2 * a, p) / pari.Mod(a * a - 1, p)
        f = (1 + s**2 * x**4)
        if pari.poldisc(f) == 0:
            continue
        cp = pari.hyperellcharpoly(f)
        nall += 1
        g_all = cp if g_all is None else pari.gcd(g_all, cp)
        if pari.issquare(pari.Mod(a * (a * a - 1), p)):
            nsq += 1
            g_sq = cp if g_sq is None else pari.gcd(g_sq, cp)
    print('p = %d: gcd over all %d good a: %s;  over the %d a with a(a^2-1) a square: %s' % (p, nall, g_all, nsq, g_sq))
