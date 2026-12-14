# Written with Claude (an AI model). Tier D. Kill-test scan on both-odd J1000 survivors of push3_cong: root numbers over
# Q(i) of the 4 mixed E_jk on each fibre; count configurations where all 8 have w = -1 (then, if Sha is finite, all have
# odd hence positive rank; E_12 has rank 2 rank_Q E_n >= 2 under parity on both-odd pairs).
import sys, json, random, time
sys.path.insert(0, '.')
from qiq_lib import *
from collections import Counter
NS = int(sys.argv[1])
rows = []
for line in open('../../degenerate_dm/heights/survivors_after_cong.txt'):
    if line.startswith('#') or not line.strip(): continue
    t = line.split()
    if t[0] == 'J1000' and t[13] == '1' and t[14] == '0' and (t[1], t[2]) != (t[3], t[4]):
        rows.append(((int(t[1]), int(t[2])), (int(t[3]), int(t[4])), int(t[5]), int(t[6])))
random.seed(77)
smp = random.sample(rows, NS)
nf = nfK()
cache = {}
def wmix(base, j, k, c):
    key = (base, j, k, c)
    if key not in cache:
        _, (A, B) = curve_jk(base, j, k, c)
        cache[key] = int(pari.ellrootno(pari.ellinit([0, A, 0, B, 0], nf)))
    return cache[key]
def w34(base, f):
    T = fibre_data(*base); a, b = T['a'], T['b']
    return [int(pari.ellrootno(pari.ellinit([0, t*(b*b - a*a), 0, -t*t*a*a*b*b, 0]))) for t in (f, -f)]
cnt = Counter(); allm = []
for tau, sig, g, g2 in smp:
    ws = []; w34s = []
    for base, other in ((tau, sig), (sig, tau)):
        k = kappas_gcd(base, other)
        ws += [wmix(base, j, kk, core(k[j-1]*k[kk-1])) for (j, kk) in [(1,3),(1,4),(2,3),(2,4)]]
        w34s.append(w34(base, core(k[2]*k[3])))
    nminus = sum(1 for w in ws if w == -1)
    cnt[nminus] += 1
    if nminus == 8: allm.append(dict(tau=tau, sigma=sig, g=g, g2=g2, w34=w34s))
print('both-odd J1000 sample', NS, ': number of the 8 mixed E_jk with w = -1 ->', sorted(cnt.items()))
print('configurations with all 8 mixed w = -1:', len(allm))
for a in allm[:10]: print(' ', a)
json.dump(dict(counts=sorted(cnt.items()), allminus=allm), open('step12b_kill_scan_D1.json', 'w'))
