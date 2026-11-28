"""Written by an AI model (z23), not read by a person.
Theorem E against the repository's residual-tuple code at larger heights: random coprime H2 non-exceptional ratios
with 10^4 <= m <= MMAX at which my Cand is empty on a side; the residual four-form set at the bad primes
(experiments/referee_z16/z16_five.residual, five=False) must be empty. Also a control group with Cand non-empty on
both sides (residual sets may or may not be empty there; every residual tuple must have its deltas in Cand).
usage: python3 -I z23_Eresid.py N SEED MMAX"""
import sys, os, random, math, collections, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import z23lib as Z
sys.path.insert(0, Z.REPO + '/experiments/referee_z16')
import z16_five as R
N = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); MMAX = int(sys.argv[3])
c = collections.Counter(); bad = []; t0 = time.time()
while c['E ratios'] < N or c['control ratios'] < N // 2:
    m = rng.randrange(10**4, MMAX); n = rng.randrange(1, m)
    if math.gcd(m, n) != 1 or not Z.h2(m, n) or Z.exceptional(m, n): continue
    K, KP = Z.cand(m, n), Z.cand(*Z.partner(m, n))
    E = (not K) or (not KP)
    if E and c['E ratios'] >= N: continue
    if not E and c['control ratios'] >= N // 2: continue
    T = R.residual(m, n, five=False)
    if E:
        c['E ratios'] += 1; c['E ratios with empty residual set'] += not T
        if T: bad.append((m, n, len(T)))
    else:
        c['control ratios'] += 1; c['control: residual tuples'] += len(T); c['control: ratios with tuples'] += bool(T)
        for t in T:
            ok = Z.sqf(m*n*t[0]*t[1]) in K and Z.sqf((m*m - n*n)*t[2]*t[3]) in KP
            c['control: tuples with deltas in Cand'] += ok
            if not ok: bad.append((m, n, t))
print(dict(c), 'time %.0f s' % (time.time() - t0)); print('failures', bad[:5])
print('# matches' if not bad else '# DIFFERS')
