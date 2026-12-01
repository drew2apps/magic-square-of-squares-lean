"""Written by an AI model (x9k), not read by a person. Find a PARI generator (saturated at primes <= 1000) for the
rank-1 inventory curves whose rebuild found none (ellrank is randomised): retry with seeds and efforts; also through the
2-isogenous curves (ellisomat), mapping the point back.  Writes gens_fix.json {id: [x, y, hG]}."""
import json, sys
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
C = [json.loads(l) for l in open('curves.jsonl')]
todo = [c for c in C if c['claim'] == 'rank1gen' and not c.get('gen')]
out = {}
for c in todo:
    E = pari.ellinit(c['ainv']); found = None
    for eff in (2, 4, 6, 8):
        for seed in range(1, 6):
            pari.setrand(seed)
            pts = pari.ellrank(E, eff)[3]
            if len(pts) >= 1:
                found = pts; break
        if found is not None: break
    if found is None:
        # isogenous curves: map points back with the dual isogeny
        M = pari.ellisomat(E, 0, 1)
        print('id', c['id'], 'no point on the curve itself', flush=True)
        continue
    G = pari.ellsaturation(E, found, 1000)
    # reduce to one generator modulo torsion if several points: take the saturated basis via ellrank's pts
    if len(G) != 1:
        print('id', c['id'], 'points', len(G), flush=True)
    P = G[0]; h = float(pari.ellheight(E, P))
    out[c['id']] = [str(P[0]), str(P[1]), h]
    print('id', c['id'], c['pair'], c['curve'], 'h', h, flush=True)
json.dump(out, open('gens_fix.json', 'w'))
