# Written with Claude (an AI model). Consistency of the bad-prime criterion (lawcrit.py, table + Legendre symbols)
# with the disc computations of classify.py (exact local images at bad primes <= 5000, primes with undetermined discs
# dropped): same primes on both sides; table = upper bound means disc-forced whenever criterion-forced.
import sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
import lawcrit as L
for fn in sys.argv[1:]:
    D = json.load(open(fn))['res']
    agree = both_dirs = viol = 0; diff = []
    for k, v in D.items():
        r, s = map(int, k.split(','))
        drop = set(int(p) for p in v['und'])
        for law5 in (True, False):
            C = L.crit(r, s, law5=law5, pmax=5000, drop=drop)
            cA, cB = C['kA'] == 0, C['kB'] == 0
            dA = {c[0] for c in v['alive_bad']} == {v['tA']}; dB = {c[1] for c in v['alive_bad']} == {1}
            if (cA and not dA) or (cB and not dB): viol += 1; print('VIOLATION', k, law5, cA, dA, cB, dB)
            if law5:
                if (cA, cB) == (dA, dB): agree += 1
                else: diff.append((k, (cA, cB), (dA, dB)))
    print(fn, 'fibres', len(D), 'criterion (law at 5 if 25 does not divide) = disc result:', agree, 'violations (criterion forces, disc does not):', viol, 'disc stronger:', diff)
