# Written with Claude (an AI model), 5 December 2026 (UTC), research round r27 (source `r27/item2/check_normform.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""compare the pairing with qfsolve conic points and with the norm-equation points (same local points code)."""
import sys, random, math
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cassels_own as CO, normform as NF
repo = sys.argv[1]; sys.path.insert(0, repo + '/scripts/census/g1_full')
import rank_second as RS
import compare as CMP   # for the Tonelli patch and law
tot = agree = 0
for (m, n) in [tuple(map(int, t.split(':'))) for t in sys.argv[2:]]:
    es = [-2*(m*m+n*n)*m*m*n*n, -2*(m*m+n*n)*m**4, -2*(m*m+n*n)*n**4]
    bad, loc, sel, kum, enc, places = RS.full_selmer2(es, random.Random(1))
    span = {tuple(s) for s in sel}   # basis only: the pairing is linear in s
    r1 = {s: CO.pairing(m, n, s, seed=3) for s in span}
    if CO.sqf(2*(m*m+n*n)) == 1: print(m, n, 'd = 1: class trivial, skipped'); continue
    S2 = NF.install(CO.Setup(m, n))
    if S2 is None: print(m, n, 'norm eq insoluble'); continue
    CO._SC[(m, n)] = S2
    r2 = {s: CO.pairing(m, n, s, seed=4) for s in span}
    for s in span:
        tot += 1; agree += r1[s] == r2[s]
    print(m, n, len(span), sum(r1[s] == r2[s] for s in span), sorted(set(r1.values())), flush=True)
print('total', tot, 'agree', agree)
