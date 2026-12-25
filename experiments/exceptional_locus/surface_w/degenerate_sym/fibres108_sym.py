# Written with Claude (an AI model). Tier D. Symbolic bounds (Lemmas SR / G / LR) on the 108 certified fibres.
import sys, json, math
sys.path.insert(0, '.')
from flint import arb
import smallrho as S, largerho as L, general as Gn
rows = [json.loads(l) for l in open('fibres108.jsonl')]
out = []
for row in rows:
    rho = row['rho']; r_, s_ = map(int, row['tau'].replace('i', '').split('+'))
    ch = (r_*r_ + s_*s_)**2
    Lc = math.log(ch); k1 = 5*math.sqrt(2); k8 = 145*math.sqrt(2)
    thr1 = (k1 - 2)*Lc - k1*math.log(2); thr8 = (k8 - 2)*Lc - k8*math.log(2)
    if rho <= 0.1:
        b = S.bounds(rho); B1, Bi, how = b['1']['B'], b['i']['B'], 'SR'
    elif rho >= 0.891125:
        b = L.bounds(rho, 0.25); B1, Bi, how = float(b['1'].upper()), float(b['i'].upper()), 'LR'
    else:
        best = None
        for r in (0.1, 0.18, 0.25):
            try:
                b = Gn.bounds(rho, r); v = (float(b['1'].upper()), float(b['i'].upper()))
                best = v if best is None else (min(best[0], v[0]), min(best[1], v[1]))
            except (AssertionError, ValueError):
                pass
        B1, Bi, how = best[0], best[1], 'G'
    ok = B1 >= row['sampled_1'] and Bi >= row['sampled_i']
    out.append((rho, row['tau'], how, B1, Bi, row['X1_cert'], row['Xi_cert'], row['sampled_1'], row['sampled_i'], thr1, thr8, ok))
out.sort()
print('rho tau lemma B1 Bi | X1cert Xicert | sampled1 sampledi | thr(5/2) thr(72.5) | B>=sampled')
for o in out:
    print('%.4f %s %s %.3f %.3f | %.3f %.3f | %.3f %.3f | %.2f %.1f | %s' % o)
print('all B >= sampled:', all(o[-1] for o in out))
print('max(B1,Bi) < thr(5/2): ', sum(1 for o in out if max(o[3], o[4]) < o[9]), 'of', len(out), '; < thr(72.5):', sum(1 for o in out if max(o[3], o[4]) < o[10]))
for how in ('SR', 'G', 'LR'):
    sub = [o for o in out if o[2] == how]
    if sub: print(how, len(sub), 'fibres; min margin vs thr(5/2): %.3f; vs thr(72.5): %.1f' % (min(o[9] - max(o[3], o[4]) for o in sub), min(o[10] - max(o[3], o[4]) for o in sub)))
