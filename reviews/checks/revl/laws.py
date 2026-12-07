# Written with Claude (an AI model): a program of the separate AI review REV-L, 6 December 2026 (UTC), of the forced-class
# research rounds r30-r33; copied by INT31 (release 0.9.1); REV-B's cas.py is now read from ../revb. Not checked by a person.
# REV-L driver (own sampling; pairing and local-point code = REV-B's cas.py, imported read-only).
# Groups:
#  BP : odd-odd m:n, N=(m^2+n^2)/2 not a square, (E1) every p=5 mod 8 | N to even power, at least one such p,
#       and (E2) (d/p)=1 for all of them.  Checks Lemma A' (s0=(d,1,d) ELS) and Theorem B' sign.
#  BPX: as BP but (E2) fails for some p (control: s0 ELS observed; not claimed by A').
#  OP : opposite parity, 4 | mn, (P5) on N=m^2+n^2, N not a square. Checks O1 (c ELS), O3 (s0' ELS <=> crit),
#       and Theorem OP sign <c,s0'> = (-1)^{sum_{p=5(8)} v_p(N)/2} when s0' ELS. Biased to have p=5 mod 8 | N.
import sys, random, math, json, time
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'revb'))
from cas import pari, sqf, els, pairing, Eprime
grp = sys.argv[1]; seed = int(sys.argv[2]); count = int(sys.argv[3]); out = sys.argv[4]
MMAX = int(sys.argv[5]) if len(sys.argv) > 5 else 600
rng = random.Random(seed)
def fac(x): return {int(p): int(e) for p, e in zip(*pari.factor(x))} if x > 1 else {}
def leg(a, p): return 1 if pow(a % p, (p - 1)//2, p) == 1 else -1
f = open(out, 'w'); done = 0; tries = 0; t0 = time.time()
while done < count and tries < 10**7:
    tries += 1
    m = rng.randrange(3, MMAX); n = rng.randrange(1, m)
    if math.gcd(m, n) != 1: continue
    if grp in ('BP', 'BPX'):
        if (m - n) % 2: continue
        N = (m*m + n*n)//2
    else:
        if (m - n) % 2 == 0 or (m*n) % 4: continue
        N = m*m + n*n
    if math.isqrt(N)**2 == N: continue
    F = fac(N)
    five = {p: k for p, k in F.items() if p % 8 == 5}
    if any(k % 2 for k in five.values()): continue
    d = 1
    for p, k in F.items():
        if k % 2: d *= p
    if grp in ('BP', 'BPX'):
        if not five: continue
        e2 = all(leg(d, p) == 1 for p in five)
        if (grp == 'BP') != e2: continue
    elif grp == 'OP2':
        if not five or sum(k//2 for k in five.values()) % 2: continue
    else:
        if not five and rng.random() < 0.7: continue   # bias towards p = 5 mod 8 present
    th = Eprime(m, n); b = m*m + n*n; sb = sqf(2*b)
    c = (1, sb, sb)
    row = {'g': grp, 'm': m, 'n': n, 'N': N, 'd': d, 'five': five}
    ok_c, badv = els(th, c, rng); row['c_els'] = ok_c
    if grp in ('BP', 'BPX'):
        r_, s_ = (m + n)//2, (m - n)//2
        if r_ % 2 == 0: r_, s_ = s_, r_
        s_ = abs(s_)
        s0 = (d, 1, d)
        row['s'] = s_
        row['s0_els'], row['s0_bad'] = els(th, s0, rng)
        row['pred'] = (-1)**((s_//4 + sum(k//2 for k in five.values())) % 2) if s_ % 4 == 0 else None
        if ok_c and row['s0_els']:
            v, info = pairing(th, c, s0, rng); row['pair'] = v
            row['consistent'] = info['consistent'] if isinstance(info, dict) else info
    else:
        s0p = (sqf(2*d), 1, sqf(2*d))
        row['crit'] = all(leg(2*d, p) == 1 for p in five)
        row['s0p_els'], row['s0p_bad'] = els(th, s0p, rng)
        row['pred'] = (-1)**(sum(k//2 for k in five.values()) % 2)
        if ok_c and row['s0p_els']:
            v, info = pairing(th, c, s0p, rng); row['pair'] = v
            row['consistent'] = info['consistent'] if isinstance(info, dict) else info
    f.write(json.dumps(row) + '\n'); f.flush(); done += 1
print('done', done, 'tries', tries, 'secs', int(time.time() - t0))
