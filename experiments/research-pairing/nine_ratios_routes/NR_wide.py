#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

NR_wide.py: task 5 of round 14.  The 45 ratios left with 1000 < m <= 3000 (the line "left:" printed by
scripts/second_descent/wide_open.py, copied below) against the case split of NR-1, with PARI's rank bounds only.

For each ratio the member of twice-square type is taken (the ratio itself, or its partner (m+n):(m-n) reduced).
For each of the 21 quartics Q of that member that are not even in s (the three even ones cannot be used: NR-1, part 3), case 0 (class d = squarefree part of |Q(0)|), both signs:
PARI ellrank (effort 0; the upper bound does not depend on the point search) on every curve of the 2-isogeny
class of Jac(Y^2 = +-d Q).  By the symmetry t -> 1/t (NR-1, part 4) case 0 suffices.  A ratio is

  plain      some curve of the class has upper bound 0 with s = 0 (a 2-descent without the Cassels pairing),
  pairing    upper bound 0 only with s > 0 (PARI's Cassels pairing is used),
  none       no quartic has a summand with upper bound 0 in case 0.

NOT done here: the local step (step 3 of the chain) for the twice-square member, the last step (step 8), a
second program for any rank.  So this is a classification of where the rank input exists, not a list of closures.
Deterministic: only [upper bound, s] and the torsion order are printed.  Needs cypari2.
usage (from the repository root):  python3 -I experiments/research-pairing/nine_ratios_routes/NR_wide.py [first [last]]
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from math import gcd, isqrt
import cypari2
from NR_lib import family, sqfree, weier
print("Written by an AI model, not read by a person.")

LEFT = """1015,192 1044,517 1100,141 1103,529 1107,476 1127,697 1161,560 1207,823 1219,1140 1241,313 1241,959 1305,592
1505,312 1561,73 1561,527 1583,631 1591,240 1672,1575 1687,23 1721,601 1817,1193 1831,1351 1833,344 1836,427 1871,103
1897,713 2067,644 2077,1764 2177,1489 2257,1176 2263,1409 2303,96 2337,784 2359,79 2399,2207 2400,1679 2583,1144
2624,657 2703,104 2711,1423 2775,2128 2793,424 2805,212 2807,2599 2993,1824"""

def main():
    pari = cypari2.Pari(); pari.allocatemem(10 ** 9, silent=True)
    pairs = [tuple(int(x) for x in a.split(',')) for a in LEFT.split()]
    assert len(pairs) == 45
    lo = int(sys.argv[1]) if len(sys.argv) > 1 else 0; hi = int(sys.argv[2]) if len(sys.argv) > 2 else 45
    tally = {'plain': 0, 'pairing': 0, 'none': 0}
    for (m, n) in pairs[lo:hi]:
        S = m * m + n * n
        if S % 2 == 0 and isqrt(S // 2) ** 2 == S // 2: M, N = m, n
        else:
            assert isqrt(S) ** 2 == S
            a, b = m + n, m - n; g = gcd(a, b); M, N = a // g, b // g
            S2 = M * M + N * N; assert S2 % 2 == 0 and isqrt(S2 // 2) ** 2 == S2 // 2
        best = None
        for key, (Q, r) in family(M, N).items():
            if key in ('1234', '1256', '3456'): continue     # even in s: the last step is an identity (NR-1, part 3)
            d0 = sqfree(Q[0]); dinf = sqfree(Q[4])
            for sg in (1, -1):
                ai, A = weier(Q, r, sg * d0)
                E = pari.ellinit([pari(str(c)) for c in ai]); E = pari.ellinit(pari.ellminimalmodel(E))
                rows = []
                for F in pari.ellisomat(E, 2, 1)[0]:
                    F = pari.ellinit(F); rk = pari.ellrank(F)
                    rows.append((int(rk[1]), int(rk[2]), int(pari.elltors(F)[0])))
                if min(x[0] for x in rows) == 0:
                    kind = 'plain' if any(x[0] == 0 and x[1] == 0 for x in rows) else 'pairing'
                    cand = (kind, key, sg * d0, 'classes differ' if d0 != dinf else 'classes equal', rows)
                    if best is None or (best[0] == 'pairing' and kind == 'plain'): best = cand
            if best and best[0] == 'plain': break
        kind = best[0] if best else 'none'; tally[kind] += 1
        print('(%d,%d) twice-square member (%d,%d): %s%s' % (m, n, M, N, kind,
              '' if best is None else '; quartic %s, d = %d (%s); [upper bound, s, #torsion] over the class: %s' % best[1:]), flush=True)
    print('tally over %d ratios: plain %d, pairing %d, none %d' % (hi - lo, tally['plain'], tally['pairing'], tally['none']))
    print('# matches')

main()
