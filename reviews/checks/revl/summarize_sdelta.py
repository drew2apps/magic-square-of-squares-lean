# Written with Claude (an AI model): a program of the separate AI review REV-L, 6 December 2026 (UTC), of the forced-class
# research rounds r30-r33; copied by INT31 (release 0.9.1), unchanged below these two lines. Not checked by a person.
import json, sys
from collections import Counter
def load(f): return [json.loads(l) for l in open(f)]
print('--- Theorem R / Lemma H / R3 on classes with omega(d) >= 2 ---')
R = load('sd_multi_R.jsonl') + load('sd_multi_R2.jsonl')
D = [x for r in R for x in r['deltas']]; E = [x for x in D if x['els']]
P = [x for x in E if 'pair_ref' in x]
print('rows', len(R), 'max m', max(r['m'] for r in R), 'deltas', len(D), 's_delta ELS', len(E),
      'rows with some ELS s_delta', sum(r['some_sdelta_els'] for r in R))
print('formula (R) == REV-B pairing:', sum(x['pair_R'] == x['pair_ref'] for x in P), 'of', len(P),
      '; value -1:', sum(x['pair_ref'] == -1 for x in P), '; (R) local terms point-independent:', sum(x['R_consistent'] is True for x in P))
print('R3: (row, delta) with a prime p | t, v_p(t) odd, (delta/p) = -1:', sum(1 for x in D if x['r3_primes']),
      '; of these ELS:', sum(1 for x in D if x['r3_primes'] and x['els']),
      '; local point found at such p:', sum(1 for x in D if x['r3_point_found']))
print('ELS s_delta with no R3 prime:', sum(1 for x in E if not x['r3_primes']), 'of', len(E))
print('--- Theorem S: share of tier-A odd-member classes with a nontrivial ELS s_delta, by height ---')
for f in sys.argv[1:]:
    S = load(f)
    tot = len(S); multi = sum(1 for r in S if r['omega_d'] >= 2); some = sum(r['some_sdelta_els'] for r in S)
    w = sum(len(r['Podd_t']) for r in S) / tot
    print(f, 'classes', tot, 'm range', min(r['m'] for r in S), max(r['m'] for r in S), 'omega(d)>=2:', multi,
          'some s_delta ELS:', some, '(%.3f)' % (some / tot), 'mean omega_odd(t) %.2f' % w,
          'mean omega(d) %.2f' % (sum(r['omega_d'] for r in S) / tot))
