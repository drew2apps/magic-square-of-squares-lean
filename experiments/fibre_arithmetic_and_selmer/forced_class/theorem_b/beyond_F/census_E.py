# Written with Claude (an AI model), 6 December 2026 (UTC), research round r28 (source `r28_wall/beyond/census_E.py`); copied into the repository by
# INT31 for release 0.9.1; its second argument is now the programs folder (it was <r27>, which held census425.txt). Not checked by a person.
"""r28 (AI-written, unreviewed), past the prompt: the census pairs (r27 census425.txt) outside F but in group E
(every p = 5 mod 8 divides N to an even power). For each: Sel^2 membership of c and s0, both pairings, and the
extended rule own == prod_{p = 1 mod 8} (2/p)_4^e == (-1)^(s/4 + sum e_p/2 over p = 5 mod 8).
Usage: python3 -I census_E.py <repo> <r27dir>"""
import sys, os, random, math
sys.argv = sys.argv[:3] + ['0', '0', '0', 'E', os.devnull]
import importlib.util
spec = importlib.util.spec_from_file_location('bF', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'beyond_F.py'))
bF = importlib.util.module_from_spec(spec); spec.loader.exec_module(bF)
rows = [tuple(map(int, l.split()[:2])) for l in open(os.path.join(sys.argv[2], 'census425.txt')) if l.strip()]
rng = random.Random(5); cnt = {}
for m, n in rows:
    if m % 2 == 0 or n % 2 == 0: continue      # the model needs m, n odd
    a, b = (m + n) // 2, abs(m - n) // 2
    r, s = (a, b) if a % 2 else (b, a)
    N = r*r + s*s; f = bF.factor(N)
    five = {p: e for p, e in f.items() if p % 8 == 5}
    if not five or any(e % 2 for e in five.values()) or math.isqrt(N)**2 == N: continue
    R = bF.run(r, s, rng)
    tw = (-1 if s % 8 == 4 else 1) * (-1) ** sum(e // 2 for e in five.values())
    if R['c_in'] and R['s0_in']:
        k = ('own', R['own'], 'rule_ok', R['own'] == R['Q'] == tw == R['repo'] == R['localprod'])
    else: k = ('c_in', R['c_in'], 's0_in', R['s0_in'])
    cnt[k] = cnt.get(k, 0) + 1
    print(m, n, 'r', r, 's', s, R)
for k, v in sorted(cnt.items(), key=str): print('TALLY', k, v)
