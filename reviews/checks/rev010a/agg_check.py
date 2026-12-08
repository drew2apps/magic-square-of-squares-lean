# Written with Claude (an AI model). Reviewer A. Independent re-aggregation of push4_harden's rho-interval records:
# coverage of [0.06, 0.891125] by records with uncovered == 0, no error, max(sup1, supi) < 11.42; gaps; worst bounds.
import json, glob
base = '../../../experiments/exceptional_locus/surface_w/degenerate_dm/harden/rho/'
recs = []; bad = []
for f in sorted(glob.glob(base + 'adapt_*.jsonl')) + [base + 'rho2_results.jsonl']:
    for l in open(f):
        r = json.loads(l)
        good = ('error' not in r) and r.get('uncovered') == 0 and max(r['sup1'], r['supi']) < 11.42
        (recs if good else bad).append((r['rlo'], r['rhi'], r.get('sup1'), r.get('supi'), f.split('/')[-1], r.get('nfail'), r.get('nbox')))
recs.sort()
x = 0.06; gaps = []; used = []
while x < 0.891125 - 1e-15:
    cands = [r for r in recs if r[0] <= x + 1e-15 and r[1] > x + 1e-15]
    if not cands:
        nxt = min([r[0] for r in recs if r[0] > x] or [1.0]); gaps.append((x, nxt)); x = nxt; continue
    best = max(cands, key=lambda r: r[1]); used.append(best); x = best[1]
print('intervals used', len(used), 'gaps', gaps)
print('max sup1', max(u[2] for u in used), 'max supi', max(u[3] for u in used))
print('top 5 sup1:', sorted(((round(u[2], 3), round(u[0], 5), round(u[1], 5), u[4]) for u in used), reverse=True)[:5])
print('rejected records:', len(bad)); 
for b in bad[:12]: print('  ', b)
# widths
ws = sorted(u[1] - u[0] for u in used); print('widths min/max', ws[0], ws[-1])
