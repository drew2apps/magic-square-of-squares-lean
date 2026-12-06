"""Written by an AI model, not read by a person.

How the curves of Halbeisen-Hungerbuehler (J. Number Theory 233 (2022), arXiv:2101.08163) and of
Halbeisen-Hungerbuehler-Shamsi Zargar (arXiv:2405.12989) relate to the repository's E_08, E_LU and E+, E-.

  Gamma_{a,b}     : y^2 = x^3 + (a^2 + b^2) x^2 + a^2 b^2 x = x (x + a^2)(x + b^2),   a^2 + b^2 a square
  Gamma_{a^h,b^h} : the same with a^h, b^h (h = 2, 3 here)
  E_08            : y^2 = x (x - A^2)(x - C^2),   E_LU : y^2 = x (x - B^2)(x - C^2),   (A, B, C) = (m^2-n^2, 2mn, m^2+n^2)
  E+ (E-)         : y^2 = (X + 2S^3)(X^2 + 16 m^2 n^2 (m+n)^2 X + 16 m^2 n^2 (m+n)^4 S^2), S = m^2 + n^2 (E-: n -> -n)
                    (UNIFORM_RANK.md, section 1)
  W_{a,b}         : y^2 = x (x - a^2)(x + b^2)   (the shape of Z. Wang, arXiv:1703.05909, and Wang-Zhang,
                    arXiv:2303.05058, who assume 2(a^2 + b^2) a square)

Three tests for each pair of curves (X, Y), at each of the ratios below:
  "isomorphic"       : equal minimal models (PARI ellminimalmodel);
  "twist"            : equal j-invariants (then Y is a quadratic twist of X, since j is not 0 or 1728 here);
  "isogenous up to twist excluded" : a prime p < 3000 of good reduction for both with a_p(X)^2 != a_p(Y)^2.  Isogenous
                       curves have equal a_p at every good prime and a quadratic twist changes a_p by a sign, so one
                       such prime proves that Y is not isogenous over Q to X or to any quadratic twist of X.
The first two are exact; the third is a proof of a negative only (when no such prime is found the script says
"not excluded", which proves nothing).  Exact identities checked first (integers): E_08 is W_{B,A} and E_LU is W_{A,B}
after a translation of x, and E_LU is the twist of E_08 by -1.

Run from the repository root:   python3 -I experiments/local_laws_and_pairings/note4/prior_art_curves.py     (about 2 s)
Output: prior_art_curves.txt.  Nothing printed depends on a choice made by PARI (minimal models are unique)."""
import cypari2
from math import gcd
pari = cypari2.Pari()

def E3(r1, r2, r3):
    """y^2 = (x - r1)(x - r2)(x - r3)"""
    return pari.ellinit([0, -(r1 + r2 + r3), 0, r1 * r2 + r1 * r3 + r2 * r3, -r1 * r2 * r3])

def Eplus(m, n):
    S = m * m + n * n
    q1, q0 = 16 * m * m * n * n * (m + n) ** 2, 16 * m * m * n * n * (m + n) ** 4 * S * S
    e = 2 * S ** 3
    return pari.ellinit([0, q1 + e, 0, q0 + e * q1, e * q0])

def minimal(E):
    M = pari.ellminimalmodel(E)
    return tuple(int(M[i]) for i in range(5))

def relation(X, Y):
    if minimal(X) == minimal(Y):
        return 'isomorphic'
    if X.j() == Y.j():
        return 'twist'
    dX, dY = int(pari.ellminimalmodel(X).disc()), int(pari.ellminimalmodel(Y).disc())
    for p in pari.primes(430):                       # the primes below 3000
        p = int(p)
        if p > 3 and dX % p and dY % p:
            if int(pari.ellap(X, p)) ** 2 != int(pari.ellap(Y, p)) ** 2:
                return 'not isogenous, also not up to twist (p = %d)' % p
    return 'not excluded'

ratios = [(2, 1), (3, 2), (4, 1), (4, 3), (5, 2), (7, 4), (8, 1), (12, 5), (15, 8), (465, 416)]
ok = True
# exact identities
for (m, n) in ratios:
    A, B, C = m * m - n * n, 2 * m * n, m * m + n * n
    E08, ELU = E3(0, A * A, C * C), E3(0, B * B, C * C)
    W_BA, W_AB = E3(0, B * B, -A * A), E3(0, A * A, -B * B)
    tw = E3(0, -A * A, -C * C)                        # twist of E_08 by -1: y^2 = x (x + A^2)(x + C^2)
    ok &= minimal(E08) == minimal(W_BA) and minimal(ELU) == minimal(W_AB) and minimal(ELU) == minimal(tw)
print('E_08 = W_{B,A}, E_LU = W_{A,B}, E_LU = twist of E_08 by -1: at all', len(ratios), 'ratios:', bool(ok))

names = ['Gamma_{A,B}', 'Gamma_{A^2,B^2}', 'Gamma_{A^3,B^3}']
ours = ['E_08', 'E_LU', 'E+', 'E-']
table = {}
for (m, n) in ratios:
    A, B, C = m * m - n * n, 2 * m * n, m * m + n * n
    G = {'Gamma_{A,B}': E3(0, -A * A, -B * B), 'Gamma_{A^2,B^2}': E3(0, -A ** 4, -B ** 4),
         'Gamma_{A^3,B^3}': E3(0, -A ** 6, -B ** 6)}
    O = {'E_08': E3(0, A * A, C * C), 'E_LU': E3(0, B * B, C * C), 'E+': Eplus(m, n), 'E-': Eplus(m, -n)}
    for g in names:
        for o in ours:
            r = relation(G[g], O[o])
            table.setdefault((g, o), []).append(r.split(' (p')[0])
    # the 2-torsion: E+, E- have one rational point of order 2, the others three
    ok &= all(len(pari.nfroots(None, pari.elldivpol(O[o], 2))) == 3 for o in ('E_08', 'E_LU'))
    ok &= all(len(pari.nfroots(None, pari.elldivpol(G[g], 2))) == 3 for g in names)
    ok &= all(len(pari.nfroots(None, pari.elldivpol(O[o], 2))) == 1 for o in ('E+', 'E-'))
for g in names:
    for o in ours:
        vals = table[(g, o)]
        kinds = sorted(set(vals))
        print('%-16s against %-4s: %s  (%d of %d ratios)' % (g, o, ' / '.join(kinds), vals.count(kinds[0]), len(vals)))
        ok &= kinds == ['not isogenous, also not up to twist']
print('E+ and E- have exactly one rational point of order 2 at every ratio tested; E_08, E_LU, Gamma have three.')

# The census curve Y^2 = X (X + m^4)(X + n^4) (LEDGER.md, "rank E(Q) = 0 in Lean with bad places") is the quotient of
# E_08 by (0, 0): the 2-isogenous curve of y^2 = x (x - A^2)(x - C^2) is y^2 = x (x + (C-A)^2)(x + (C+A)^2), and
# C - A = 2 n^2, C + A = 2 m^2.  When (m, n) is itself a Pythagorean pair (ratio of square type) it is, by definition,
# Gamma_{a^2,b^2} of Halbeisen-Hungerbuehler with (a, b) = (m, n).  Checked here: same isogeny class (PARI ellisomat,
# which lists the class), and torsion Z/2 x Z/8 at the square-type ratios.
def in_class(X, Y):
    L = pari.ellisomat(X, 0, 1)[0]          # flag 1: the curves only, as [a4, a6]
    mY = minimal(Y)
    return any(minimal(pari.ellinit(c)) == mY for c in L)
all_ratios = ratios + [(24, 7), (21, 20)]
cnt = 0
for (m, n) in all_ratios:
    A, B, C = m * m - n * n, 2 * m * n, m * m + n * n
    cens = E3(0, -m ** 4, -n ** 4)
    quot = E3(0, -(C - A) ** 2, -(C + A) ** 2)
    good = minimal(cens) == minimal(quot) and in_class(E3(0, A * A, C * C), cens)
    cnt += good
print('Y^2 = X(X + m^4)(X + n^4) is the quotient of E_08 by (0,0) and lies in the isogeny class of E_08:', cnt, 'of',
      len(all_ratios), 'ratios')
ok &= cnt == len(all_ratios)
sq = [(m, n) for (m, n) in all_ratios if pari.issquare(m * m + n * n)]
tors = [tuple(int(x) for x in pari.elltors(E3(0, -m ** 4, -n ** 4))[1]) for (m, n) in sq]
print('square-type ratios among them:', sq, '; torsion of Gamma_{m^2,n^2} there:', tors)
ok &= all(t == (8, 2) for t in tors) and len(sq) == 5
# at the square-type ratios, Gamma_{m,n} and Gamma_{m^3,n^3} against E_08, E_LU, E+, E-
res = {}
for (m, n) in sq:
    A, B, C = m * m - n * n, 2 * m * n, m * m + n * n
    O = {'E_08': E3(0, A * A, C * C), 'E_LU': E3(0, B * B, C * C), 'E+': Eplus(m, n), 'E-': Eplus(m, -n)}
    for h in (1, 3):
        g = E3(0, -m ** (2 * h), -n ** (2 * h))
        for o in ours:
            res.setdefault((h, o), set()).add(relation(g, O[o]).split(' (p')[0])
for (h, o), v in sorted(res.items()):
    print('Gamma_{m^%d,n^%d} against %-4s at the %d square-type ratios: %s' % (h, h, o, len(sq), ' / '.join(sorted(v))))
    ok &= v == {'not isogenous, also not up to twist'}
print('# matches' if ok else '# DIFFERS')
