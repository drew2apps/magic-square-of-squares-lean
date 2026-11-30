#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

The analytic ranks of the six small curves y^2 = x(x - e1)(x - e2) used as zero-controls in lp_theta4_control.py
(same Selmer shape as the two target curves: full 2-torsion, PARI ellrank [0, 2, 2], root number +1).
"computed (PARI)": ellanalyticrank, floating point, not a proof.  Also printed: the value L(E,1) that the
Birch-Swinnerton-Dyer formula would need if the rank were 0 with |Sha| = 64 (the least order allowed by the
descent), namely 64 Omega c / T^2; PARI finds L(E,1) = 0 to its precision instead.

    python3 -I experiments/research-pairing/last_pair_ranks/lp_control_analytic.py        (from the repository root, about 4 minutes)
"""
import cypari2
pari = cypari2.Pari(); pari.allocatemem(3 * 10**9, silent=True)
CUR = [(8362, 5409), (-3534, 4817), (-7601, 8682), (-8371, 2190), (-8633, 9257), (-2989, 10021)]
ok = True
for e1, e2 in CUR:
    E = pari.ellminimalmodel(pari.ellinit([0, -(e1 + e2), 0, e1 * e2, 0]))
    r = pari.ellrank(E)
    ar = pari.ellanalyticrank(E)
    om = float(E.omega()[0]) * (2 if pari.sign(E.disc()) > 0 else 1)
    need = 64 * om * int(pari.elltamagawa(E)) / 16
    print('(%d, %d): conductor %s, root number %+d, ellrank [%s, %s, %s]; analytic rank %s, L\'\'(E,1) = %.1f; rank 0 with |Sha| = 64 would need L(E,1) = %.1f'
          % (e1, e2, pari.ellglobalred(E)[0], int(pari.ellrootno(E)), r[0], r[1], r[2], ar[0], float(ar[1]), need), flush=True)
    ok = ok and int(ar[0]) == 2
print('# matches' if ok else '# DIFFERS')
