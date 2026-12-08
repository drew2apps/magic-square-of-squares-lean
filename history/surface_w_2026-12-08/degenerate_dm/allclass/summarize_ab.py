# Written with Claude (an AI model). Summary of box_known.jsonl (push4_allclass step 3b). Tier D.
import json, collections, statistics
R = [json.loads(l) for l in open('box_known.jsonl')][1:]
err = [r for r in R if 'error' in r]; ok = [r for r in R if 'circle_hits' in r]
print('classes', len(R), 'errors', len(err), [ (e['tau'], e['d'], e['error'][:80]) for e in err][:5])
hits = [r for r in ok if r['circle_hits']]
nondeg = [r for r in ok if any(not h['degenerate'] for h in r['circle_hits'])]
print('classes with circle points', len(hits), ' with NON-degenerate circle points', len(nondeg))
for r in hits: print('   ', r['tau'], r['d'], 'n0', r['n0'], [(h['gamma'], h['degenerate'], h['class_ok']) for h in r['circle_hits']])
emp_s = sum(1 for r in ok if r['n_candidates']['sharp_est'] == 0); emp_b = sum(1 for r in ok if r['n_candidates']['brief_est'] == 0)
print('box empty (no lattice point at all): sharp 2C0*', emp_s, ' brief 3.72h(G)', emp_b, ' of', len(ok))
nc_b = [r['n_candidates']['brief_est'] for r in ok]; nc_s = [r['n_candidates']['sharp_est'] for r in ok]
print('candidates per class (incl. 4 torsion translates): brief max', max(nc_b), 'median', statistics.median(nc_b), ' sharp max', max(nc_s), 'median', statistics.median(nc_s))
print('total candidates tested', sum(r['n_tested'] for r in ok))
ratio = [r['hhat_min']/r['hG'] for r in ok]
print('hhat(min point)/hhat(G_e0): min', min(ratio), 'median', statistics.median(ratio), 'max', max(ratio))
print('index over Q(i) = 2 (halves):', sum(1 for r in ok if r['index_QI'] == 2))
print('BST index bound kmax: max', max(r['kmax_index_bound'] for r in ok), '(< 200 needed for saturation at all primes)')
cert = [r for r in ok if 'sharp_cert' in r['bounds']]
print('classes on the 108 certified fibres:', len(cert), [(r['tau'], r['d'], r['n_candidates']) for r in cert][:10])
big = sorted(ok, key=lambda r: -r['n_candidates']['brief_est'])[:5]
print('largest boxes:', [(r['tau'], r['d'], r['hhat_min'], r['hG'], r['n_candidates']) for r in big])
