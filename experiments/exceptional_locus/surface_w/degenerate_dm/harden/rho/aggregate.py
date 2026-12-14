# Written with Claude (an AI model). push4_harden C: merge the certified rho-intervals (adapt_*.jsonl, rho2_results.jsonl)
# into contiguous ranges; report max certified sup|g^(1)|, sup|g^(i)| and the F9-type threshold check (< 11.42).
# Release 0.9.2 (R092): merges the certified rho-intervals into the covered interval [0.06, 0.891125] (aggregate.log).
# Supports the LEDGER row "Theorem 108 and Theorem 108-rho" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import json, glob, math
recs = []
for f in sorted(glob.glob('adapt_*.jsonl')) + ['rho2_results.jsonl']:
    for l in open(f):
        r = json.loads(l)
        if r.get('ok', r.get('uncovered') == 0 and 'error' not in r) and 'error' not in r and r.get('uncovered') == 0:
            recs.append((r['rlo'], r['rhi'], r['sup1'], r['supi'], f))
recs.sort()
ranges = []
for lo, hi, s1, si, f in recs:
    if ranges and lo <= ranges[-1][1] + 1e-12:
        R = ranges[-1]; R[1] = max(R[1], hi); R[2] = max(R[2], s1); R[3] = max(R[3], si); R[4] += 1
    else:
        ranges.append([lo, hi, s1, si, 1])
print('-- all accepted (0 uncovered) intervals:')
for lo, hi, s1, si, n in ranges:
    print(f'certified rho in [{lo:.6f}, {hi:.6f}]  ({n} intervals): sup|g^(1)| <= {s1:.4f}, sup|g^(i)| <= {si:.4f};'
          f'  max < 11.42: {max(s1, si) < 11.42};  2log((1+rho)/(1-rho)) at the top = {2*math.log((1+hi)/(1-hi)):.4f}')

# ranges usable for the uniform corollary: only intervals with max(sup1, supi) < 11.42
good = []
for lo, hi, s1, si, f in recs:
    if max(s1, si) >= 11.42: continue
    if good and lo <= good[-1][1] + 1e-12:
        G = good[-1]; G[1] = max(G[1], hi); G[2] = max(G[2], s1); G[3] = max(G[3], si)
    else:
        good.append([lo, hi, s1, si])
print('-- ranges with every interval below 11.42 (usable for the uniform corollary):')
for lo, hi, s1, si in good:
    print(f'   [{lo:.6f}, {hi:.6f}]: sup|g^(1)| <= {s1:.4f}, sup|g^(i)| <= {si:.4f}')
