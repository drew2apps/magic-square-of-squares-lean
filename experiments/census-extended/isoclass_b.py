"""Written by an AI model (x9k), not read by a person.
For inventory curves whose rank bound Magma's TwoPowerIsogenyDescentRankBound does not reach: the 2-power isogeny
class (PARI ellisomat) and PARI ellrank [r, R, s] (effort 1) on each member, to find the member on which PARI's bound
is attained (the curve to send to Magma's MordellWeilShaInformation).  Writes isoclass_b.json {id: [[ainv, r, R, s, ntors2], ...]}."""
import json, sys
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
C = {json.loads(l)['id']: json.loads(l) for l in open('curves.jsonl')}
ids = [int(x) for x in open(sys.argv[1]).read().split()]
out = {}
for i in ids:
    E = pari.ellminimalmodel(pari.ellinit(C[i]['ainv']))
    mem = []
    for F in pari.ellisomat(E, 0, 1)[0]:
        Fe = pari.ellinit(F); rk = pari.ellrank(Fe, 1)
        t2 = int(pari.elltors(Fe)[0])
        n2 = sum(1 for _ in range(1))
        full = len([r for r in pari.nfroots(None, pari('x^3+(%s)*x^2+(%s)*x+(%s)' % (Fe[1] + Fe[0]**2/4, Fe[3] + Fe[0]*Fe[2]/2, Fe[4] + Fe[2]**2/4)))]) == 3
        mem.append([[str(c) for c in list(F)[:5]], int(rk[0]), int(rk[1]), int(rk[2]), 4 if full else 2])
    out[i] = mem
    print(i, C[i]['claim'], [(m[1], m[2], m[3], m[4]) for m in mem], flush=True)
json.dump(out, open('isoclass_b.json', 'w'))
