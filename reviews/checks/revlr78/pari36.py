# REV-LR78: independent PARI checks for the 36 classes (ellrank on the census curve and on the Lean descent curve,
# torsion, conductor, 2-Selmer dimension C = r2 + s + T).
import json, sys, time, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9); pari.default('parisizemax', 8*10**9)
cert = json.load(open(sys.argv[1]))
res = {}
for k, v in sorted(cert.items(), key=lambda kv: kv[1]['m']):
    m, n, e2, e3 = v['m'], v['n'], v['e2'], v['e3']
    t0 = time.time()
    Ec = pari.ellinit([0, m**4 + n**4, 0, m**4 * n**4, 0])
    El = pari.ellinit([0, -(e2 + e3), 0, e2 * e3, 0])
    rc = pari.ellrank(Ec); rl = pari.ellrank(El)
    T = len(pari.elltors(Ec)[1])
    Tl = len(pari.elltors(El)[1])
    N = int(pari.ellglobalred(Ec)[0])
    iso = None
    if (e2, e3) != (-m**4, -n**4):
        P, Q = (m*m + n*n)**2, (m*m - n*n)**2
        iso = sorted((e2, e3)) == sorted((P, Q))
        rc_iso = None
    r = dict(rank_census=[int(x) for x in rc[:3]], rank_lean=[int(x) for x in rl[:3]], ntors_census=int(pari.elltors(Ec)[0]),
             tors_gens_census=T, ntors_lean=int(pari.elltors(El)[0]), conductor=N,
             sel2dim_lean=int(rl[1]) + int(rl[2]) + 2, ngood=v['ngood'], ntor=v['ntor'], nreps=v['nreps'], iso_ok=iso,
             secs=round(time.time() - t0, 1))
    res[k] = r
    print(k, r, flush=True)
json.dump(res, open(sys.argv[2], 'w'), indent=1)
print('DONE')
