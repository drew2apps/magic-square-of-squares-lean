"""Written by an AI model, not read by a person.

Tables from out_71.jsonl, out_sample_0/1.jsonl, out_deg.jsonl (made by run5.py).  Run from the repository root:
    python3 -I experiments/local_laws_and_pairings/five_form_pairing/analyse.py > .../analyse.txt
Conventions as in explore4/analyse.py and z16/z16_summary.py: counts are per distinct ratio and per distinct
tuple of a ratio; a tuple is a pairing SURVIVOR if no curve kills it ("outside Sel^2" would count as not killed; the
number of such flags is printed)."""
import sys, json, collections
from math import isqrt
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
REPO = HERE.parents[2]
def load(p): return [json.loads(l) for l in open(p) if l.startswith('{')]
ok = True
def say(s, good=True):
    global ok
    ok = ok and bool(good); print(s + ('' if good else '   <-- FAILS'))
OLD = ('08', 'LU', '0L', '8U', '0U', '8L'); NEW = ('04', '84', 'L4', 'U4')
def surv(k, cvs): return not any(k[c] == 1 for c in cvs)
def stages(rows, name):
    n = len(rows); r4 = [r for r in rows if r['n4']]; r5 = [r for r in rows if r['n5']]
    t4 = sum(r['n4'] for r in rows); t5 = sum(r['n5'] for r in rows)
    ext = sum(len({tuple(t[:4]) for t, k, kn in r['t5']}) for r in rows)
    out = sum(1 for r in rows for x in r['t4'] for v in x[1].values() if v == 'outside') + \
          sum(1 for r in rows for x in r['t5'] for d in x[1:] for v in d.values() if v == 'outside')
    s4 = {(r['m'], r['n']): [tuple(t) for t, k in r['t4'] if surv(k, OLD)] for r in rows}
    old4 = {(r['m'], r['n']): {tuple(t): k for t, k in r['t4']} for r in rows}
    a = b = c = 0; ra = set(); rb = set(); rc = set(); per = collections.Counter(); sign = 0
    for r in rows:
        key = (r['m'], r['n'])
        for t, k, kn in r['t5']:
            so = tuple(t[:4]) in s4[key]; sn = surv(k, NEW); sign += any(k[cv] != kn[cv] for cv in NEW)
            for cv in NEW: per[cv] += k[cv] == 1
            if so: a += 1; ra.add(key)
            if sn: b += 1; rb.add(key)
            if so and sn: c += 1; rc.add(key)
    print('%s: %d ratios pass tier A' % (name, n))
    print('   four-form residual (bad primes): %d ratios keep a tuple, %d 4-tuples; survivors of the six old pairings: %d 4-tuples at %d ratios'
          % (len(r4), t4, sum(map(len, s4.values())), sum(1 for v in s4.values() if v)))
    print('   five-form residual (bad primes): %d ratios keep a tuple, %d 5-tuples (%d 4-tuples extend)' % (len(r5), t5, ext))
    print('   5-tuples left after the six old pairings on (d0,d8,dL,dU): %d at %d ratios' % (a, len(ra)))
    print('   5-tuples left after the four new pairings alone: %d at %d ratios;  kills per curve: %s' % (b, len(rb), dict(per)))
    print('   5-tuples left after all ten: %d at %d ratios' % (c, len(rc)))
    print('   flags "outside Sel^2": %d;  5-tuples whose new flags differ between the two signs of y: %d' % (out, sign))
    return dict(n=n, r4=len(r4), t4=t4, s4=s4, r5=len(r5), t5=t5, ext=ext, a=a, b=b, c=c, rb=rb, rc=rc, out=out, sign=sign)

# ---- the 71 ---------------------------------------------------------------------------------------------------
R = load(HERE/'out_71.jsonl')
S = stages(R, 'THE 71 (of the 937 of EXPLORATION_4)')
say('   expected (z16_ghost.txt): 71 ratios, 688 4-tuples, 0 old survivors, 29 ratios with a 5-tuple, 186 extend, 260 5-tuples: %s'
    % ((S['n'], S['t4'], sum(map(len, S['s4'].values())), S['r5'], S['ext'], S['t5']) == (71, 688, 0, 29, 186, 260)),
    (S['n'], S['t4'], sum(map(len, S['s4'].values())), S['r5'], S['ext'], S['t5']) == (71, 688, 0, 29, 186, 260))
E4 = {(r['m'], r['n']): r for f in ('out_997.jsonl', 'out_15000_0.jsonl', 'out_15000_1.jsonl')
      for r in load(REPO/'experiments'/'local_laws_and_pairings'/'explore4'/f)}
same = all(sorted((tuple(t), tuple(sorted(k.items()))) for t, k in r['t4']) ==
           sorted((tuple(t), tuple(sorted(k.items()))) for t, k in E4[(r['m'], r['n'])]['tuples']) for r in R)
say('   control: the six old flags of every 4-tuple equal EXPLORATION_4\'s out_*.jsonl at all 71 ratios: %s' % same, same)
Z5 = {(r['m'], r['n']): r for r in load(REPO/'reviews'/'checks'/'z16'/'out937.jsonl')}
same5 = all(sorted(tuple(t) for t, k, kn in r['t5']) == sorted(map(tuple, Z5[(r['m'], r['n'])]['t5'])) for r in R)
say('   control: the 5-tuples equal the reviewer\'s out937.jsonl at all 71 ratios: %s' % same5, same5)
rec = sum(1 for r in R for (t, k), (t2, k2) in zip(r['t4'], r['t4r']) for cv in OLD if k[cv] != k2[cv])
nrec = sum(6*len(r['t4']) for r in R)
say('   cross-check of the recipe of five.py on the six old curves (own base points and constants): %d of %d flags differ from pipeline.py\'s classes'
    % (rec, nrec), rec == 0)
say('   no flag "outside", no dependence on the sign of y: %s' % (S['out'] == 0 and S['sign'] == 0), S['out'] == 0 and S['sign'] == 0)
print('   per ratio with a 5-tuple (n4 / n5 / left after old six / left after new four alone / left after all; dims of Sel^2 on E_c1, E_c2):')
for r in R:
    if not r['n5']: continue
    key = (r['m'], r['n'])
    so = sum(1 for t, k, kn in r['t5'] if tuple(t[:4]) in S['s4'][key]); sn = [t for t, k, kn in r['t5'] if surv(k, NEW)]
    print('      %-14s %3d %3d %3d %3d %3d   %d %d' % ('(%d,%d)' % key, r['n4'], r['n5'], so, len(sn), sum(1 for t, k, kn in r['t5'] if surv(k, NEW) and tuple(t[:4]) in S['s4'][key]), r['dims']['04'], r['dims']['L4'])
          + (('   new-alone survivors: %s' % sn) if sn and len(sn) <= 4 else ''))

# ---- the sample beyond 15000 ----------------------------------------------------------------------------------
print()
R2 = load(HERE/'out_sample_0.jsonl') + load(HERE/'out_sample_1.jsonl')
say('sample: %d records, errors %d, all pass tier A and are non-degenerate: %s' % (len(R2), sum('error' in r for r in R2),
    all(r.get('tierA') and not r.get('deg') for r in R2)), len(R2) == 800 and not any('error' in r for r in R2))
S2 = stages(R2, 'SAMPLE m >= 15001 (first 800 tier-A passers, sample.py)')
for r in sorted(R2, key=lambda r: (r['m'], r['n'])):
    if r['n4'] or r['n5']:
        key = (r['m'], r['n'])
        print('      (%d,%d): n4 %d, old survivors %d; n5 %d, left after new alone %d, after all %d' % (key + (r['n4'], len(S2['s4'][key]), r['n5'],
              sum(1 for t, k, kn in r['t5'] if surv(k, NEW)), sum(1 for t, k, kn in r['t5'] if surv(k, NEW) and tuple(t[:4]) in S2['s4'][key]))))

# ---- degenerate controls --------------------------------------------------------------------------------------
print()
import five as V
R3 = load(HERE/'out_deg.jsonl'); nk = miss = killed = other = otherkilled = 0; left = collections.Counter()
for r in R3:
    m, n = r['m'], r['n']; C = m*m + n*n; F5 = V.forms5(m, n)
    pts = ([(1, 1), (-1, 1)] if isqrt(C)**2 == C else []) + ([(0, 1), (1, 0)] if isqrt(2*C)**2 == 2*C else [])
    known = {tuple(V.TD.cls_of((a[0]*u + b[0]*v, a[1]*u + b[1]*v)) for a, b in F5) for u, v in pts}
    o4 = {tuple(t): k for t, k in r['t4']}; t5 = {tuple(t): (k, kn) for t, k, kn in r['t5']}
    for t in known:
        nk += 1
        if t not in t5 or t[:4] not in o4: miss += 1; continue
        if any(v != 0 for v in o4[t[:4]].values()) or any(v != 0 for d in t5[t] for v in d.values()): killed += 1
    for t, (k, kn) in t5.items():
        if t not in known:
            kk = (not surv(k, NEW)) or (not surv(o4[t[:4]], OLD)); other += 1; otherkilled += kk
            if not kk: left[(m, n)] += 1
say('DEGENERATE CONTROLS: %d ratios (errors %d), %d tuples of degenerate solutions: missing from the residual set %d; killed or outside on one of the ten curves (either sign) %d'
    % (len(R3), sum('error' in r for r in R3), nk, miss, killed), miss == 0 and killed == 0 and nk >= 160)
print('   other 5-tuples at these ratios: %d, of which killed by one of the ten: %d; not killed, per ratio: %s' % (other, otherkilled, dict(sorted(left.items()))))
rec = sum(1 for r in R3 for (t, k), (t2, k2) in zip(r['t4'], r['t4r']) for cv in OLD if k[cv] != k2[cv])
say('   recipe against pipeline.py on the six old curves at these ratios: %d of %d flags differ' % (rec, sum(6*len(r['t4']) for r in R3)), rec == 0)
print('# matches' if ok else '# DIFFERS')
