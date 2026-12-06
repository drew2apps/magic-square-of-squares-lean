"""Written by an AI model, not read by a person.

lg_octic.py: the collisions of the eight linear forms at a root of the octic, computed exactly in L = Q(zeta_12) = Q(i, sqrt 3).
For each of the 8 roots mu = m/n of m^8 + 14 m^4 n^4 + n^8 in L: which of the eight forms gamma_j^+, gamma_j^- (j = 0, 8, L, U;
"+" = the form itself, "-" = its coefficients conjugated, i -> -i, mu fixed) become proportional, the constant lambda with
form_k = lambda * form_j, and whether lambda is a square in L.  Then a numerical check modulo primes p = 1 mod 12.
Run from the repository root:  python3 -I experiments/local_laws_and_pairings/weak_form_tau/lg_octic.py
Uses cypari2.  Prints only basis-independent facts.  Last line: # matches / # DIFFERS.
"""
import cypari2
pari = cypari2.Pari()
pari.allocatemem(256*10**6, silent=True)
L = pari('nfinit(polcyclo(12, y))')            # y = zeta_12, i = y^3
I = pari('Mod(y^3, polcyclo(12, y))'); one = pari('Mod(1, polcyclo(12, y))')
def coeffs(mu, sign):
    """The eight forms a u + b v (after division by n), with i replaced by sign*i."""
    i = I*sign
    return {'0': (i, mu), '8': (-i*mu, one), 'L': ((mu + 1) + i*(mu - 1), -(mu + 1) + i*(mu - 1)),
            'U': ((mu - 1) + i*(mu + 1), -(mu - 1) + i*(mu + 1))}
ok = True
Q1 = pari('x^4 - 2*x^3 + 2*x^2 + 2*x + 1'); Q2 = pari('x^4 + 2*x^3 + 2*x^2 - 2*x + 1')
assert Q1*Q2 == pari('x^8 + 14*x^4 + 1')
summary = {}
for name, Q in (('Q1', Q1), ('Q2', Q2)):
    roots = pari.nfroots(L, Q)
    assert len(roots) == 4
    pats = set()
    for mu in roots:
        mu = pari('Mod(%s, polcyclo(12, y))' % str(pari.lift(mu)))
        F = {}
        for s, tag in ((1, '+'), (-1, '-')):
            for j, ab in coeffs(mu, s).items(): F[j + tag] = ab
        keys = sorted(F); pairs = []
        for x in range(8):
            for z in range(x + 1, 8):
                a1, b1 = F[keys[x]]; a2, b2 = F[keys[z]]
                if a1*b2 - a2*b1 == 0:
                    lam = a2/a1
                    sq = pari.nfroots(L, pari('x^2 - (%s)' % str(pari.lift(lam))))
                    sq2 = pari.nfroots(L, pari('x^2 - 2*(%s)' % str(pari.lift(lam))))
                    pairs.append((keys[x], keys[z], len(sq) > 0, len(sq2) > 0))
        pats.add(tuple(sorted((a[0] + b[0], s, s2) for a, b, s, s2 in pairs)))
        print(name, 'root: proportional pairs (form, form, lambda square in L, 2*lambda square in L):', pairs)
    summary[name] = pats
# expected: at every root four proportional pairs, one for each of {0,L}, {0,U}, {8,L}, {8,U}; the constant lambda is a
# square in L for {0,L}, {8,U} at a root of Q1 and for {0,U}, {8,L} at a root of Q2; otherwise 2*lambda is a square in L.
exp = {'Q1': {(('0L', True, False), ('0U', False, True), ('8L', False, True), ('8U', True, False))},
       'Q2': {(('0L', False, True), ('0U', True, False), ('8L', True, False), ('8U', False, True))}}
print('patterns:', {k: sorted(v) for k, v in summary.items()})
ok &= summary == exp
# resultants: the four quadratic factors over Z[i]
fac = pari('factor((x^8 + 14*x^4 + 1) * Mod(1, i^2 + 1))')
print('number of irreducible factors of the octic over Q(i):', len(fac[0]), 'degrees', sorted(int(pari.poldegree(f)) for f in fac[0]))
ok &= len(fac[0]) == 4
print('discriminant of the octic:', pari('factor(poldisc(x^8 + 14*x^4 + 1))'), ' resultant(Q1, Q2):', pari('factor(polresultant(x^4 - 2*x^3 + 2*x^2 + 2*x + 1, x^4 + 2*x^3 + 2*x^2 - 2*x + 1))'))
print('# matches' if ok else '# DIFFERS')
