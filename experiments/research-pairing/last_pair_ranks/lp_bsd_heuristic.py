#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

A HEURISTIC, not a result: what the Birch-Swinnerton-Dyer formula would require of the two isogeny classes of
E(14, +d) and E(23, -d) of (627,364) (d = 521266) under each hypothesis, rank 0 or rank 2.  Nothing is proved and
no L-value is computed (conductors 10^28, 10^29: out of reach here).  "computed (PARI)", floating point.

    python3 -I experiments/research-pairing/last_pair_ranks/lp_bsd_heuristic.py       (from the repository root, seconds)

For each curve E of a class: Omega (the real period, times the number of real components), the Tamagawa product c,
the torsion order T.  BSD:  rank 0:  L(E, 1)       = Omega c |Sha| / T^2
                            rank 2:  L''(E, 1) / 2 = Omega c |Sha| Reg / T^2
L is the same for the four curves of a class, so Omega c |Sha| (Reg) / T^2 is too.  Printed: Omega c / T^2 for each
curve; under rank 0, the value of L(E,1) forced by the lower bound for |Sha(F)| read off the descents on the curve F
with full 2-torsion (64 = |(Z/4)^2 x (Z/2)^2| from dim Sel^2 = 6 and a Cassels-Tate pairing of rank 2; 256 if also
Theta_4 = 0, which makes the two surviving classes divisible by 4); under rank 2, Reg |Sha| for the assumed values
L''(1)/2 = 1 and 100, and the height sqrt(Reg) of two generators of equal height at right angles (|Sha| = 1).
PARI's height is twice Silverman's; the heights of LP.md are PARI's.
"""
import cypari2, math
pari = cypari2.Pari(); pari.allocatemem(10**9, silent=True)
C = {'E(14,+d)[627,364]': ([0, 1, 0, 2886129688298164378106722684590591, 148998179056972314020148649018293041677827927734271], 64),
     'E(23,-d)[627,364]': ([0, 1, 0, -9021844464060727080567249465409409, -1065536839977348440557569074642072134560212252985729], 256)}
ok = True
for k, (ai, shaF) in C.items():
    E = pari.ellinit(ai)
    cls = sorted((pari.ellminimalmodel(pari.ellinit(F)) for F in pari.ellisomat(E, 0, 1)[0]), key=lambda F: [int(F[i]) for i in range(5)])
    print('%s: conductor about 10^%d, log N = %.1f' % (k, len(str(pari.ellglobalred(E)[0])) - 1, math.log(float(pari.ellglobalred(E)[0]))))
    vals = {}
    for F in cls:
        om = float(F.omega()[0]) * (2 if pari.sign(F.disc()) > 0 else 1)
        c = int(pari.elltamagawa(F)); T = int(pari.elltors(F)[0])
        full = len(pari.elltors(F)[1]) == 2
        v = om * c / T**2; vals[full] = v if full else vals.get(full, v)
        print('  %s torsion %s: Omega = %.3e, Tamagawa product %d, T = %d: Omega c / T^2 = %.3e%s'
              % ([int(F[i]) for i in range(5)], pari.elltors(F)[1], om, c, T, v, '   <- F (full 2-torsion)' if full else ''))
    vF = vals[True]
    print('  rank 0 would need L(E,1) = Omega c |Sha(F)| / T^2 >= %.3e x %d = %.3e   (|Sha(F)| >= %d, see the docstring)' % (vF, shaF, vF * shaF, shaF))
    for Ls in (1.0, 100.0):
        reg = Ls / vF
        print('  rank 2 with L\'\'(E,1)/2 = %g: Reg(F) |Sha(F)| = %.3e; two generators of equal height at right angles, |Sha| = 1: height about %.0f (PARI normalisation)'
              % (Ls, reg, math.sqrt(reg)))
    ok = ok and vF > 0
print('# matches' if ok else '# DIFFERS')
