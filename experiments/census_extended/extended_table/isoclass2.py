"""Written by an AI model (x9k), not read by a person. As isoclass.py, for the curves where no member attained the
bound: PARI ellrank at efforts 0, 1, 2 with seeds 1..4 on every member; keeps the least upper bound R per member."""
import json, sys
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
C = {json.loads(l)['id']: json.loads(l) for l in open('curves.jsonl')}
iso = json.load(open('isoclass.json'))
ids = json.load(open('iso_pick.json'))['none']
out = {}
for i in ids:
    mem = iso[str(i)]; res = []
    for m in mem:
        Fe = pari.ellinit([pari(x) for x in m[0]]); best = None
        for eff in (0, 1, 2):
            for seed in (1, 2, 3, 4):
                pari.setrand(seed); rk = pari.ellrank(Fe, eff)
                R = int(rk[1])
                if best is None or R < best[1]: best = (int(rk[0]), R, int(rk[2]), eff, seed)
        res.append([m[0], best[0], best[1], best[2], m[4], best[3], best[4]])
    out[i] = res
    print(i, C[i]['claim'], [(r[1], r[2], r[3], r[4], r[5], r[6]) for r in res], flush=True)
json.dump(out, open('isoclass2.json', 'w'))
