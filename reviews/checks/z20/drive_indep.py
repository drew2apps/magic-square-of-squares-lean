"""Written by an AI model (reviewer z20), not read by a person. Usage: python3 -I drive_indep.py out.jsonl (19 s).
Driver: random coprime ratios within H2 (and some controls outside), not the
pilot's, run through z20_pairing.run; one JSON line per curve."""
import sys, random, json, time, math
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import z20_pairing as Z
rng = random.Random(20261128)
jobs = []
def ok(m, n):
    return math.gcd(m, n) == 1 and m > n > 0 and not (m % 2 == 0 and n % 2 == 0)
def h2(m, n, cv):
    A, B, C = Z.triple(m, n, cv)
    return (A % 2 == 0) or (C - A) % 32 == 0 or (C + A) % 32 == 0
cats = {'rand2000': 30, 'rand20000': 20, 'v5': 10, 'ctrl': 6}
seen = set()
while sum(1 for j in jobs if j[3] == 'rand2000') < cats['rand2000']:
    m = rng.randint(3, 2000); n = rng.randint(1, m - 1)
    if ok(m, n) and (m, n) not in seen and h2(m, n, '08') and h2(m, n, 'LU'):
        seen.add((m, n)); jobs.append((m, n, '08', 'rand2000')); jobs.append((m, n, 'LU', 'rand2000'))
while sum(1 for j in jobs if j[3] == 'rand20000') < cats['rand20000']:
    m = rng.randint(2001, 20000); n = rng.randint(1, m - 1)
    if ok(m, n) and (m, n) not in seen and h2(m, n, '08') and h2(m, n, 'LU'):
        seen.add((m, n)); jobs.append((m, n, '08', 'rand20000')); jobs.append((m, n, 'LU', 'rand20000'))
while sum(1 for j in jobs if j[3] == 'v5') < cats['v5']:
    m = rng.randint(3, 3000); n = rng.randint(1, m - 1)
    if not ok(m, n): continue
    for cv in ('08', 'LU'):
        A, B, C = Z.triple(m, n, cv)
        if A % 2 and (((C - A) % 32 == 0 and (C - A) % 64) or ((C + A) % 32 == 0 and (C + A) % 64)):
            if (m, n, cv) not in seen:
                seen.add((m, n, cv)); jobs.append((m, n, cv, 'v5'))
while sum(1 for j in jobs if j[3] == 'ctrl') < cats['ctrl']:
    m = rng.randint(3, 3000); n = rng.randint(1, m - 1)
    if not ok(m, n): continue
    for cv in ('08', 'LU'):
        if not h2(m, n, cv) and (m, n, cv) not in seen:
            seen.add((m, n, cv)); jobs.append((m, n, cv, 'ctrl'))
out = open(sys.argv[1], 'w')
for (m, n, cv, cat) in jobs:
    t = time.time()
    try:
        r = Z.run(m, n, cv, seed=3)
    except Exception as e:
        r = dict(m=m, n=n, cv=cv, error=repr(e))
    r['cat'] = cat
    print(m, n, cv, cat, round(time.time() - t, 1), 's', file=sys.stderr)
    out.write(json.dumps(r) + '\n'); out.flush()
out.close()
import collections
tot = collections.Counter()
for l in open(sys.argv[1]):
    r = json.loads(l); k = 'h2' if r['h2'] else 'ctrl'
    tot[k] += 1; tot[k + '_agree'] += r['agree12']; tot[k + '_dis'] += r['dis12']; tot[k + '_undec'] += r['undec']
    tot[k + '_sp'] += r['sp_ok']; tot[k + '_th_agree'] += r['th']['agree']; tot[k + '_th_dis'] += r['th']['dis']
print(dict(sorted(tot.items())))
ok = (tot['h2'] == 60 and tot['h2_dis'] == 0 and tot['h2_undec'] == 0 and tot['h2_sp'] == 60 and tot['h2_th_dis'] == 0
      and tot['h2_agree'] == 23152 and tot['ctrl_agree'] == tot['ctrl_dis'] == 1172 and tot['ctrl_th_dis'] == 0)
print('# matches' if ok else '# DIFFERS')
