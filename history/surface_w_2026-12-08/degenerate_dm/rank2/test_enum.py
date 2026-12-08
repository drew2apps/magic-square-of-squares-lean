# Written with Claude (an AI model). Tier D. Validate enum2 against brute force on |delta|_inf <= box.
import sys, json, time
sys.path.insert(0, '.')
from enum2 import *
setprec(60)
box = int(sys.argv[1]); Mf = json.loads(sys.argv[2]); Cb = P(sys.argv[3])
M = [[P(str(x)) for x in row] for row in Mf]
t0 = time.time(); S1, npts, K = enumerate_shells(M, Cb, 10); t1 = time.time()
S1b = {v for v in S1 if max(abs(x) for x in v) <= box}
# brute force has float tolerance; recheck at high precision
S2 = brute(M, Cb, box); t2 = time.time()
S2 = {v for v in S2 if abs(Bval(M, (v[0] + v[1]*P('I'), v[2] + v[3]*P('I')))) <= Cb}
print(json.dumps(dict(box=box, K=K, enum_total=len(S1), enum_in_box=len(S1b), brute=len(S2), identical=(S1b == S2),
                      only_enum=sorted(S1b - S2)[:5], only_brute=sorted(S2 - S1b)[:5], t_enum=t1-t0, t_brute=t2-t1)))
