#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.
Prints the Lean data sheets (markdown) of the three routes from the verified data: X9's isog_cert_719_161.jsonl
(re-verified by verify_cert719.py), classes991.jsonl and lean_sem991_out.json (own), rank809.txt (own)."""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[1]
import json
from collections import defaultdict
rows = [json.loads(l) for l in open(str(_I16A_ROOT)+'/experiments/research-pairing/x9_plain_descent_routes/isog_cert_719_161.jsonl')]
print('### (719,161), 2-isogeny descent (closes (440,279) by `partner_forms` at (440,279))\n')
for row in rows:
    a, b = row['curve']
    print('`%s`: `y² = x(x² + (%d)x + %d)`; classes: the 32 signed squarefree divisors `d` of `%d`; '
          'good: `%s`' % ('E' if row['part'] == 'phi' else "E'", a, b, b, row['selmer']))
    g = defaultdict(list)
    for d, M in row['detail'].items(): g[str(M)].append(int(d))
    for M, ds in sorted(g.items(), key=lambda kv: (kv[0] != 'inf', len(kv[0]), kv[0])):
        test = 'real place (d < 0, a < 0, b/d < 0: the form is negative)' if M == 'inf' else \
            'no primitive (X, Z) mod %s with dX⁴ + aX²Z² + (b/d)Z⁴ a square mod %s' % (M, M)
        print('- %s (%d): `%s`' % (test, len(ds), ', '.join(str(x) for x in sorted(ds, key=lambda x: (abs(x), x)))))
    print()
print('### (991,263), full 2-descent (closes (627,364) by `partner_forms` at (627,364))\n')
cnt = defaultdict(int)
for l in open('classes991.jsonl'):
    d1, d2, p = json.loads(l); cnt[str(p)] += 1
print('`y² = x(x − 42978642333)(x + 43697445792)`; `S₁ = [2,3,7,11,13,19,263,991]`, `S₂ = [3,5,11,19,29,263,991]`; '
      '2¹⁷ = 131,072 classes; good: `(1,1), (621357,260633), (−329802,−164901), (−521266,−621357)` (the images of '
      'O, (e₂,0), (e₃,0), (0,0)); first place outside the exact local image (R, then primes in increasing order): ' +
      ', '.join('%s %d' % (k, v) for k, v in sorted(cnt.items(), key=lambda kv: (kv[0] != 'inf', int(kv[0]) if kv[0] != 'inf' else 0))))
surv = json.load(open('lean_sem991_out.json'))['survivors']
print('\n`Cert.check` semantics (`realExcluded`, `excludedAt` with every prime power ≤ 10⁴ of the primes of S): '
      '%d classes left (4 good + %d), the same set as X9\'s `lean_sem_991.json`; the %d are outside the local image only '
      'at subsets of {5, 11, 19, 29, 263, 991} (`surv991_places.py`).' % (len(surv), len(surv) - 4, len(surv) - 4))
