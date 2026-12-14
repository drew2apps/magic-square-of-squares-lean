# Written with Claude (an AI model). Reviewer A. Which of push4_allclass's 575 boxed classes are covered by Theorem U's
# certified rho*-range, and does the box actually tested contain the box N(gamma) hhat(B) <= 2 C0*_U with
# C0*_U = sqrt(((X1 + 2 log c_h)/8)^2 + ((Xi + 2 log|ab|)/8)^2), X1, Xi the certified bounds of the rho-interval
# containing rho* (from push4_harden's adapt/rho2 records, re-aggregated in agg_check.py)?
import json, glob, math
base = '../../../experiments/exceptional_locus/surface_w/degenerate_dm/harden/rho/'
ivs = []
for f in sorted(glob.glob(base + 'adapt_*.jsonl')) + [base + 'rho2_results.jsonl']:
    for l in open(f):
        r = json.loads(l)
        if 'error' not in r and r.get('uncovered') == 0 and max(r['sup1'], r['supi']) < 11.42:
            ivs.append((r['rlo'], r['rhi'], r['sup1'], r['supi']))
def Xfor(rho):
    c = [iv for iv in ivs if iv[0] <= rho <= iv[1]]
    if not c: return None
    return min(c, key=lambda iv: max(iv[2], iv[3]))[2:]
rows = []
for f in ('../../../experiments/exceptional_locus/surface_w/degenerate_dm/allclass/box_known.jsonl', '../../../experiments/exceptional_locus/surface_w/degenerate_dm/allclass/box_other.jsonl'):
    for l in open(f):
        o = json.loads(l)
        if 'tau' not in o: continue
        r, s = o['tau']; s1, s2 = r*r - s*s, 2*r*s; ab = s1*s1 - s2*s2; ch = s1*s1 + s2*s2
        rho = min(s1, s2)/max(s1, s2)
        X = Xfor(rho)
        Rtest = max(o['bounds'].values())
        if X is None:
            rows.append((tuple(o['tau']), o['d'], rho, None, Rtest, None)); continue
        C0U = math.hypot((X[0] + 2*math.log(ch))/8, (X[1] + 2*math.log(abs(ab)))/8)
        rows.append((tuple(o['tau']), o['d'], rho, 2*C0U, Rtest, o['hhat_min']))
inI = [x for x in rows if x[3] is not None]
print('classes', len(rows), 'with rho* in [0.06, 0.891125]:', len(inI), ' outside:', len(rows) - len(inI))
cov = [x for x in inI if x[4] >= x[3]]
print('  of those, tested box radius >= 2 C0*_U:', len(cov), '; NOT covered:', len(inI) - len(cov))
for x in [x for x in inI if x[4] < x[3]][:10]: print('   not covered', x)
empty = [x for x in inI if x[5] > x[3]]
print('  classes whose generator height exceeds 2 C0*_U (box empty):', len(empty))
outs = sorted(set(round(x[2], 4) for x in rows if x[3] is None)); print('  rho* outside I (first/last):', outs[:5], outs[-5:])
