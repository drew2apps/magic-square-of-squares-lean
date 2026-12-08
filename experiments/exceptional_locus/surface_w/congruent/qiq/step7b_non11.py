# Written with Claude (an AI model). Tier D. E'_1234 filter (Theorem E1234) on survivors of push3_cong's filter
# (Theorem 1(d) + Tunnell + Theorem T = our E_34): random sample of both-odd J1000 pairs + all V1500 pairs.
# Kill iff on F_tau or F_sigma: rank G^(2ef)(Q) = rank G^(-2ef)(Q) = 0 (ellrank upper bounds) and Jac D(Q(i))_tors = (Z/2)^2.
# Usage: step7_odd.py WORKER NWORKERS NSAMPLE TMAX
import sys, json, random, time
sys.path.insert(0, '.')
from qiq_lib import *
W, NW, NS, TMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
rows = []
for line in open('../../degenerate_dm/heights/survivors_after_cong.txt'):
    if line.startswith('#') or not line.strip(): continue
    t = line.split()
    rows.append(dict(set=t[0], tau=(int(t[1]), int(t[2])), sigma=(int(t[3]), int(t[4])), g=int(t[5]), g2=int(t[6]), both_odd=int(t[13])))
V = [r for r in rows if r['set'] == 'V1500']
seenV = set(); Vu = []
for r in V:
    k = (r['tau'], r['sigma'])
    if k not in seenV: seenV.add(k); Vu.append(r)
J = [r for r in rows if r['set'] == 'J1000' and r['both_odd'] == 1 and not (r['g'] == 1 and r['g2'] == 1)]
random.seed(909)
sample = random.sample(J, NS)
cache = {}
def kill_side(base, c):
    key = (base, c)
    if key not in cache:
        lo, hi, parts = rank_E1234(base, c)
        k = False
        if hi == 0:
            E = jac_quartic_Q(quartic_Q_1234(base, c))
            k = int(pari.elltors(pari.ellinit(E[:5], nfK()))[0]) == 4
        cache[key] = (lo, hi, k)
    return cache[key]
t0 = time.time()
out = open(f'step7b_non11_w{W}.jsonl', 'a')
for i, r in enumerate(sample):
    if i % NW != W: continue
    if time.time() - t0 > TMAX: break
    c = core(r['g'] * r['g2'])
    A = kill_side(r['tau'], c); B = kill_side(r['sigma'], c)
    out.write(json.dumps(dict(set=r['set'], tau=r['tau'], sigma=r['sigma'], g=r['g'], g2=r['g2'], both_odd=r['both_odd'],
                              E1234_tau=A, E1234_sig=B, kill=A[2] or B[2])) + '\n'); out.flush()
print('done', time.time() - t0)
