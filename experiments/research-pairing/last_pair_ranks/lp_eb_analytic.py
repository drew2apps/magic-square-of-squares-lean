#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

The one classical factor on which PARI's ellrank finds no point: Eb of (627,364) = Ea of (991,263),
minimal model [0, -1, 0, -20726093229249919718240, 867584179339740364535547318393600], conductor about 10^13,
root number -1, upper bound 1.  Analytic rank by PARI's ellanalyticrank: "computed (PARI)", floating point, assumes
nothing beyond modularity; analytic rank 1 gives rank 1 (Gross-Zagier, Kolyvagin; quoted, not opened).

    python3 -I experiments/research-pairing/last_pair_ranks/lp_eb_analytic.py        (from the repository root)
"""
import cypari2
pari = cypari2.Pari(); pari.allocatemem(3 * 10**9, silent=True)
E = pari.ellinit([0, -1, 0, -20726093229249919718240, 867584179339740364535547318393600])
print('conductor', pari.ellglobalred(E)[0], 'root number', pari.ellrootno(E))
try:
    r = pari('(E)->alarm(420, ellanalyticrank(E))')(E)
    ok = int(r[0]) == 1 and abs(float(r[1])) > 1e-3
    print('analytic rank (PARI):', r[0], '; leading coefficient nonzero to 3 decimals:', abs(float(r[1])) > 1e-3, '; value rounded: %.3f' % float(r[1]))
    print('# matches' if ok else '# DIFFERS')
except Exception as ex:
    print('not finished within 420 s:', str(ex)[:60]); print('# DIFFERS')
