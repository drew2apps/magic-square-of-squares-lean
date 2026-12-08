# Written with Claude (an AI model). Tier D. Smallest both-odd, D1-passing survivors (by max(r, p)) with all 8 mixed
# E_jk of root number -1 over Q(i): kill-test candidates.
import sys, json
sys.path.insert(0, '.')
from qiq_lib import *
rows = []
for line in open('../../degenerate_dm/heights/survivors_after_cong.txt'):
    if line.startswith('#') or not line.strip(): continue
    t = line.split()
    if t[0] == 'J1000' and t[13] == '1' and t[14] == '0' and (t[1], t[2]) != (t[3], t[4]) and int(t[1]) > int(t[3]) - 10**9:
        rows.append(((int(t[1]), int(t[2])), (int(t[3]), int(t[4]))))
rows = sorted(set(tuple(sorted(r)) for r in rows), key=lambda r: max(r[0][0], r[1][0]))
nf = nfK(); found = []
for tau, sig in rows[:400]:
    ws = []
    for base, other in ((tau, sig), (sig, tau)):
        k = kappas_gcd(base, other)
        for (j, kk) in [(1,3),(1,4),(2,3),(2,4)]:
            _, (A, B) = curve_jk(base, j, kk, core(k[j-1]*k[kk-1]))
            ws.append(int(pari.ellrootno(pari.ellinit([0, A, 0, B, 0], nf))))
    if all(w == -1 for w in ws):
        found.append((tau, sig)); print('all-odd mixed:', tau, sig, flush=True)
        if len(found) >= 6: break
print('scanned up to', len(rows[:400]), 'pairs; found', found)
