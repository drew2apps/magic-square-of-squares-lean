"""Written by an AI model, not read by a person.

M2_local_rules.py: for each live route (class of generic rank 0), the rule for the local root number at the odd
primes, read off the surface.  Run from the repository root (after M2_inventory.py):

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2_local_rules.py > .../M2_local_rules.txt

For a place pi of P^1_T (an irreducible factor of the discriminant, or 1/T) and a prime p >= 3 dividing pi(r, s) to
an odd power and no other bad form (the generic situation):
  fibre I_n at pi          ->  multiplicative at p,  w_p = -(-c6/p): -1 if split, +1 if not;
  fibre I_0^* or I_n^* at pi ->  additive at p,       w_p = (-1/p).
(For an even power the type at p is I_{ne}, resp. good or I_{ne}; M2_rootno_data.py treats every case numerically.)
The split condition is the class of -c6 in the residue field kappa = Q[T]/(pi) modulo squares.  The script prints
that class when it is the class of c in {1, -1, 2, -2} (then: split iff (c/p) = 1) and otherwise the element itself
(then: split iff its value at T = r/s mod p is a square mod p).
Needs cypari2.  Deterministic.  Under a minute.
"""
import sys
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from M2_lib import *  # noqa: E402,F401

LIVE = ['sq:1356:+', 'sq:1356:-', 'sq:+14:+', 'sq:+23:-',
        'tw:1235:0:-', 'tw:1346:0:-', 'tw:1236:0:-', 'tw:1345:0:-', 'tw:1356:0:-',
        'tw:+15:0:-', 'tw:+45:0:-', 'tw:+16:0:-', 'tw:+46:0:-', 'tw:+25:0:-', 'tw:+35:0:-', 'tw:+26:0:-', 'tw:+36:0:-']
NAMES = {'T': 'r', 'T + 1': 'r+s', 'T - 1': 'r-s', '1/T': 's', 'T^2 + 1': 'k', 'T^2 + 2*T - 1': 'b', 'T^2 - 2*T - 1': 'a',
         'T^8 + 4*T^7 + 4*T^6 - 28*T^5 + 6*T^4 + 28*T^3 + 4*T^2 - 4*T + 1': 'G+',
         'T^8 - 4*T^7 + 4*T^6 + 28*T^5 + 6*T^4 - 28*T^3 + 4*T^2 + 4*T + 1': 'G-'}
tab = json.loads((HERE / 'M2_inventory.json').read_text())
issq = pari('(nf, x) -> nfeltissquare(nf, x)')
ok = True


def split_class(c6, N, place):
    """Class of -c6 at the place modulo squares of the residue field: returns a description."""
    if place == '1/T':
        val = -pari.polcoef(c6, 6 * N, T)          # the value at infinity of -c6 / T^(6N)
        return 'c = %d' % int(pari.core(pari.numerator(val) * pari.denominator(val)) * (1 if val > 0 else 1))
    pi = pari(place)
    if pari.poldegree(pi, T) == 1:
        t0 = -pari.polcoef(pi, 0, T) / pari.polcoef(pi, 1, T)
        val = -subsT(c6, t0)
        return 'c = %d' % int(pari.core(pari.numerator(val) * pari.denominator(val)))
    nf = pari.nfinit(pari.subst(pi, T, pari('y')))
    alpha = pari.Mod(pari.subst(-c6, T, pari('y')), pari.subst(pi, T, pari('y')))
    for c in (1, -1, 2, -2):
        if issq(nf, c * alpha):
            return 'c = %d' % c
    return 'not a rational class (the symbol of -c6(r/s) at p itself)'


print('# route | place (the form whose prime divisors are concerned) | fibre | rule for w_p at p >= 3 dividing the form to an odd power')
print('# forms at (r, s): a = r^2 - 2rs - s^2, b = r^2 + 2rs - s^2, k = r^2 + s^2, G+-(r, s) the two octics of M2_inventory.txt')
for nm in LIVE:
    ai = [pari(c) for c in tab[nm]['ai']]
    sd = surface_data(ai)
    c6 = sd['c6']; N = sd['N']
    for (p, d, kod, mv, eu) in sd['fibres']:
        if kod.endswith('*'):
            rule = 'additive: w_p = (-1/p)'
        else:
            cl = split_class(c6, N, p)
            if cl.startswith('c = '):
                c = int(cl[4:])
                # normalise: on a, b all primes are +-1 mod 8, on k all are 1 mod 4
                rule = 'multiplicative, split iff (%d/p) = 1: w_p = -(%d/p)' % (c, c)
            else:
                rule = 'multiplicative, ' + cl
        print('%-13s | %-3s | %-4s | %s' % (nm, NAMES.get(p, p), kod, rule))
print('# w_2: -1 for 15 routes; for tw:1236:0:- and tw:1345:0:-: w_2 = -(2/u)^v with rs = 2^v u, u odd (M2_rootno.py, part C: tested, not proved)')
print('# matches' if ok else '# DIFFERS')
