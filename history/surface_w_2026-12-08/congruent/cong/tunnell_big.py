# Written with Claude (an AI model). Tier D. push3_cong: Tunnell's criterion (unconditional direction) for the
# survivor n with w = +1 and ellrank upper bound > 0, 10^8 < n < LIM (symmetric counting, resumable jsonl).
import json, math, os, sys, time, numpy as np
def count(N, a, b, c):  # #{(x,y,z) in Z^3: a x^2 + y^2 + c z^2 = N}, b == 1
    tot = 0
    X = np.arange(0, math.isqrt(N // a) + 1, dtype=np.int64); wx = np.where(X > 0, 2, 1)
    for z in range(0, math.isqrt(N // c) + 1):
        wz = 2 if z else 1
        rem = N - c*z*z - a*X*X
        ok = rem >= 0
        rr = rem[ok]; ww = wx[ok]
        y = np.sqrt(rr.astype(np.float64)).astype(np.int64)
        for yy in (y - 1, y, y + 1):
            hit = (yy >= 0) & (yy*yy == rr)
            tot += wz*int(np.sum(np.where(hit, ww*np.where(yy == 0, 1, 2), 0)))
    return tot
def noncong(n):
    if n % 2: return count(n, 2, 1, 8) != 2*count(n, 2, 1, 32)
    m = n // 2; return count(m, 4, 1, 8) != 2*count(m, 4, 1, 32)
if __name__ == '__main__':
    LIM = int(float(sys.argv[1]))
    assert noncong(3) and not noncong(5) and not noncong(6) and noncong(1) and noncong(2) and not noncong(7) and noncong(11) and not noncong(14)
    S = json.load(open('surv_enum1000.json'))
    C = {json.loads(l)['n']: json.loads(l) for l in open('rank_cache.jsonl')}
    ns = sorted({n for x in S for n in (x['n1'], x['n2']) if n % 8 in (1, 2, 3) and C[n]['hi'] > 0 and 10**8 < n < LIM})
    fn = 'tunnell_big.jsonl'; done = set()
    if os.path.exists(fn): done = {json.loads(l)['n'] for l in open(fn)}
    print('todo', len([n for n in ns if n not in done]), 'of', len(ns), flush=True)
    t0 = time.time()
    with open(fn, 'a') as f:
        for n in ns:
            if n in done: continue
            r = noncong(n); f.write(json.dumps({'n': n, 'noncongruent': r}) + '\n'); f.flush()
            print(n, r, round(time.time() - t0, 1), flush=True)
