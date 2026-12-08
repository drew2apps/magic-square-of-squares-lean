# Written with Claude (an AI model). Tier D. Tally of the residual-class classification (classify.py + pass2.py
# [+ an optional higher-effort pass2 file for small r]); writes a table of every residual class.
# Usage: tally.py cls2.json [cls2_extra.json] out.txt
import sys, json
main = json.load(open(sys.argv[1]))
extra = json.load(open(sys.argv[2])) if len(sys.argv) > 3 else {}
out = open(sys.argv[-1], 'w')
def pr(*a):
    print(*a); print(*a, file=out)
pr('# Written with Claude (an AI model). Tier D. Residual classes (lawcrit kernels, no law at 5), r <= 150.')
pr('# columns: r,s  side  d  case  E-rank[r1,r2] s(Sha[2]/2Sha[4]) r2min(isogeny class) #pts  proof/witness')
rng = [(2, 50), (51, 100), (101, 150)]
cnt = {}; proof = {}
for key, ent in sorted(main.items(), key=lambda kv: tuple(map(int, kv[0].split(',')))):
    r, s = map(int, key.split(','))
    for which, v in ent.items():
        vx = extra.get(key, {}).get(which)
        for k, x in enumerate(v['res']):
            case = x['case']
            if case == '?' and vx is not None and vx['res'][k]['case'] != '?':
                x = vx['res'][k]; case = x['case']; v = vx
            how = x.get('how', '')
            if case == 'ii' and not how:
                how = 'rank 0 (ellrank r2 = 0, s = %d)' % v['s'] if v['r2'] == 0 else 'rank %d = r2, points saturated' % v['r2']
            if case == 'i' and not how: how = 'point found on E'
            if case == 'i-tors': how = 'torsion class (e = 1 for A; x = +-1)'
            R = next(i for i, (a, b) in enumerate(rng) if a <= r <= b)
            cnt[(which, R, case)] = cnt.get((which, R, case), 0) + 1
            if case in ('ii',): proof[(which, how.split(',')[0])] = proof.get((which, how.split(',')[0]), 0) + 1
            pr(f"{key:>8} {which} {x['d']:>10} {case:>6} [{v['r1']},{v['r2']}] s={v['s']} r2min={v.get('r2min', '-')} pts={v.get('npts2', v['npts'])} {how}")
pr('\n# counts by side, r-range, case')
for which in 'AB':
    for R, (a, b) in enumerate(rng):
        row = {c: cnt.get((which, R, c), 0) for c in ('i-tors', 'i', 'ii', '?')}
        tot = sum(row.values())
        pr(f"{which} r in [{a},{b}]: total {tot}; " + '; '.join(f"{c} {n}" for c, n in row.items()))
    tot = {c: sum(cnt.get((which, R, c), 0) for R in range(3)) for c in ('i-tors', 'i', 'ii', '?')}
    pr(f"{which} all r <= 150: " + '; '.join(f"{c} {n}" for c, n in tot.items()))
pr('\n# proof types of case (ii)')
for k, n in sorted(proof.items()): pr(k, n)
