# Written with Claude (an AI model). push4_twist: inadmissible k must be killed locally on EVERY fibre at the prime the
# known theorems name: k = 17 ((17/7) = -1: Lean IsMSS.isSquare_ratio_norm at 7), k = 41 ((41/31) = -1? see output),
# k = 13 and 5*17 (a prime = 5 mod 8: push_corner L1 / Lean edge_norm). Independent consistency check of the local code.
# Release 0.9.2 (R092): control: an inadmissible k is killed locally on every fibre at the primes Lean names
# (inadmissible_check_out.txt). Supports the LEDGER row "The corner law, the twisted surfaces W_k and Lemma P"
# (section "The surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, collections
sys.path.insert(0, '.')
from twist_sel import pi_of_k, fibre_T, forms_twist, taus_upto
from sel_review import local_image
from sympy import legendre_symbol, factorint
for k in [17, 41, 13, 85, 113]:
    pi = pi_of_k(k)
    lean = [l for l in (7, 31, 47) if legendre_symbol(k % l, l) == -1]
    five = [p for p in factorint(k) if p % 8 == 5]
    target = lean + five
    c = collections.Counter(); n = 0
    for r, s in taus_upto(12):
        s1, s2 = fibre_T(pi, r, s); fl = forms_twist(s1, s2, pi)
        dead = tuple(l for l in target if not local_image(fl, l)[0])
        c[dead] += 1; n += 1
    print('k', k, 'predicted killing primes', target, '| fibres', n, '| which of them have no l-adic point:', dict(c))
