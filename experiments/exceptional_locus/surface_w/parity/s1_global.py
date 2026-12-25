# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# S1: the global identity w(M4a+)w(M4a-)w(M6+)w(M6-) = -1 on random large tau (full ellrootno; factoring by PARI).
# Written with Claude (an AI model), agent RANKSTONES. Tier D.
import random, math, time, sys, signal
sys.path.insert(0, 'inputs')
from cf46 import curves, pari
class TO(Exception): pass
def h(a, b): raise TO()
signal.signal(signal.SIGALRM, h)
random.seed(int(sys.argv[1])); lo, hi, tl = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
t0 = time.time(); n = 0; bad = []; cnt = {}; skip = 0
while time.time() - t0 < tl:
    R = random.randrange(lo, hi); S = random.randrange(1, R)
    if (R - S) % 2 == 0 or math.gcd(R, S) != 1: continue
    signal.alarm(20)
    try:
        C = curves(R, S); W = 1; no = 0
        for E in C.values():
            w = int(pari.ellrootno(E)); W *= w; no += (w == -1)
    except TO: skip += 1; continue
    finally: signal.alarm(0)
    n += 1; cnt[no] = cnt.get(no, 0) + 1
    if W != -1: bad.append((R, S))
    print(R, S, W, no, flush=True)
print(f'r in [{lo},{hi}): fibres {n}, odd-twist counts {cnt}, violations {bad}, timeouts {skip}, {round(time.time()-t0)} s', flush=True)
