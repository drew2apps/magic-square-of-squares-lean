# Written with Claude (an AI model). Tier D. push3_cong: combine the filters on the joint survivors (r, p <= 1000) and
# on the 156 violations; write the final survivor list with root numbers and ranks.
# Filters: T1d = Theorem 1(d) with ellrank upper bound 0; TUN = Tunnell non-congruence (n <= 1e8 all; larger n as far as
# tunnell_big.jsonl got); TT = Theorem T (transposed curves); D1 = push2_aprime's (D1) for a class-1 side (shown
# separately: a round-2 result, not part of this prompt's filter).
import json, os, collections, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
S = json.load(open('surv_enum1000.json'))
ext = set(json.load(open('tunnell_extra.json')))
if os.path.exists('tunnell_big.jsonl'):
    for l in open('tunnell_big.jsonl'):
        d = json.loads(l)
        if d['noncongruent']: ext.add(d['n'])
dead = {}
if os.path.exists('transposed_keys_dead.json'):
    for k, v in json.load(open('transposed_keys_dead.json')): dead[tuple(k)] = v
def d1_fails(x, y):  # some prime 5 mod 8 divides x^2 - y^2 to an odd power
    F = pari.factor(x*x - y*y)
    return any(int(p) % 8 == 5 and int(e) % 2 for p, e in zip(F[0], F[1]))
d1c = {}
def d1(f):
    if f not in d1c: d1c[f] = d1_fails(*f)
    return d1c[f]
cnt = collections.Counter(); out = []; unknownT = 0
for x in S:
    tun = x['n1'] in ext or x['n2'] in ext
    k1 = (x['sigma'][0], x['sigma'][1], x['g']); k2 = (x['tau'][0], x['tau'][1], x['g2'])
    if k1 not in dead or k2 not in dead: unknownT += 1
    tt = dead.get(k1, False) or dead.get(k2, False)
    dd = (x['g'] == 1 and d1(tuple(x['tau']))) or (x['g2'] == 1 and d1(tuple(x['sigma'])))
    cnt['tunnell'] += tun; cnt['thmT'] += tt; cnt['tunnell_or_thmT'] += (tun or tt); cnt['D1'] += dd
    cnt['any_incl_D1'] += (tun or tt or dd)
    if not (tun or tt):
        out.append(x)
print('Theorem-1(d) survivors', len(S), 'keys without Theorem-T data', unknownT)
degp = [x for x in S if x['deg1'] or x['deg2']]
def ktT(x):
    return dead.get((x['sigma'][0], x['sigma'][1], x['g']), False) or dead.get((x['tau'][0], x['tau'][1], x['g2']), False)
print('pairs with a degenerate class on some side:', len(degp), ' killed by Theorem T:', sum(ktT(x) for x in degp),
      ' (on the degenerate side itself:', sum(1 for x in degp if (x['deg1'] and dead.get((x['sigma'][0], x['sigma'][1], x['g']), False)) or (x['deg2'] and dead.get((x['tau'][0], x['tau'][1], x['g2']), False))), ')')
nc1 = [x for x in S if x['g'] != 1 and x['g2'] != 1]
print('non-class-1 pairs among Theorem-1(d) survivors:', len(nc1), ' killed by Theorem T:', sum(ktT(x) for x in nc1))
print(dict(cnt))
print('survivors after Theorem 1(d) + Tunnell + Theorem T:', len(out))
c2 = collections.Counter((x['g'] == 1, x['g2'] == 1) for x in out)
print('   by (g==1, g2==1):', dict(c2))
pat = collections.Counter(tuple(sorted([x['w1'] + str(x['rk1'][1]), x['w2'] + str(x['rk2'][1])])) for x in out)
print('   by (w, ellrank upper bound):', sorted(pat.items(), key=lambda kv: -kv[1])[:12])
after_d1 = [x for x in out if not ((x['g'] == 1 and d1(tuple(x['tau']))) or (x['g2'] == 1 and d1(tuple(x['sigma']))))]
print('   ... and after also (D1) of push2_aprime:', len(after_d1), 'fibres tau involved', len({tuple(x['tau']) for x in after_d1}))
json.dump([[x['tau'], x['sigma'], x['g'], x['g2'], x['n1'], x['n2'], x['w1'], x['w2'], x['rk1'], x['rk2']] for x in out],
          open('surv_enum1000_final.json', 'w'))
print('written surv_enum1000_final.json: [tau, sigma, g, g2, n1, n2, w1, w2, [lo,hi,s]1, [lo,hi,s]2]')
