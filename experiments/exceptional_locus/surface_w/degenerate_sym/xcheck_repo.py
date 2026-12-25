# Written with Claude (an AI model). Tier D. Cross-check of geval.py against the repository's heights/ginf.py (2+i, 12+5i).
import sys, random, math
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from geval import Rho
import os
os.chdir('../degenerate_dm/heights')
sys.path.insert(0, os.getcwd())  # INT094: absolute (a relative '.' is cached for the first folder)
import ginf
random.seed(1)
worst = 0
for (r, s) in ((2, 1), (12, 5), (5, 4)):
    F = ginf.Fib(r, s)
    s1, s2 = int(F.s1), int(F.s2)
    R = Rho(s2/s1)
    for k in range(8):
        t = complex(random.uniform(-2, 2), random.uniform(-2, 2))
        for cn, c in (('1', 1), ('i', 1j)):
            theirs = [F.g(t, e1, e2, cn, 1) for e1 in (1, -1) for e2 in (1, -1)]
            mine = [R.g(t, c, e1, e2) for e1 in (1, -1) for e2 in (1, -1)]
            a = sorted(abs(x) for x in theirs); b = sorted(abs(x) for x in mine)
            d = max(abs(x - y) for x, y in zip(a, b)); worst = max(worst, d)
    print(r, s, s1, s2, 'max | |g|_repo - |g|_mine | so far', worst)
