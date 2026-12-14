# Written with Claude (an AI model). rev010_B: re-run 30 fibres each of W_5233 and W_1513 with own descent (mydesc.py),
# compare with the authors' census lines (read-only).
import json, random, sys, time
sys.path.insert(0, '.')
import mydesc
D = '../../../experiments/exceptional_locus/surface_w/corner_law/twist/'
files = {5233: ['census_k5233_r40.jsonl', 'census_k5233_r41_100.jsonl', 'census_k5233_r101_300.jsonl'],
         1513: ['census_k1513_r60.jsonl']}
random.seed(20261208)
def resultant_primes(s1, s2, p0, q0, bound=5000):
    forms = mydesc.fibre_forms(s1, s2, p0, q0)
    Cs = []
    for (ar, ai), (br, bi) in forms:
        Cs.append((ar*ar + ai*ai, 2*(ar*br + ai*bi), br*br + bi*bi))
    ps = set()
    for i in range(5):
        for j in range(i+1, 5):
            a1, b1, c1 = Cs[i]; a2, b2, c2 = Cs[j]
            R = (a1*c2 - a2*c1)**2 - (a1*b2 - a2*b1)*(b1*c2 - b2*c1)
            if R == 0: continue
            for p in mydesc.pari.primes(int(mydesc.pari.primepi(bound))):
                p = int(p)
                if R % p == 0: ps.add(p)
    return sorted(ps)
out = open(sys.argv[1], 'w')
for k, fl in files.items():
    rows = []
    for f in fl:
        for line in open(D + f):
            rows.append(json.loads(line))
    loc = [x for x in rows if x['insol']]
    glo = [x for x in rows if not x['insol']]
    assert all(x['nsel'] == 0 for x in rows)
    pick = random.sample(loc, 15) + random.sample(glo, 15)
    for x in pick:
        (p0, q0), (s1, s2) = x['pi'], x['s']
        t0 = time.time()
        R = mydesc.selmer(s1, s2, p0, q0, good_bound=200, bad_bound=3000)
        extra = None
        if R['sel']:
            # add the pairwise-resultant primes <= 5000 (as the authors did) and good primes < 400
            rp = resultant_primes(s1, s2, p0, q0)
            forms = mydesc.fibre_forms(s1, s2, p0, q0)
            sel = R['sel']; used = []
            for l in rp + [int(p) for p in mydesc.pari.primes(int(mydesc.pari.primepi(400)))]:
                if l in R['primes']: continue
                im, u = mydesc.local_image(l, forms)
                if u: continue
                sel = [t for t in sel if tuple(mydesc.rclass(d, l) for d in t) in im]
                used.append(l)
                if not sel: break
            extra = {'added': used, 'left': sel}
        rec = {'k': k, 'tau': x['tau'], 's': x['s'], 'theirs_insol': x['insol'], 'mine_insol': R['insol'],
               'mine_sel_bad+200': len(R['sel']), 'extra': extra, 'undet': R['undet'], 'secs': round(time.time() - t0, 2)}
        out.write(json.dumps(rec) + '\n'); out.flush()
        print(json.dumps(rec), flush=True)
