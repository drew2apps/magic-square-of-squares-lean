# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# wildC: mechanism check for a law-B falsifier sketch. q = prime = 1 (mod 8), a quadratic residue modulo every prime
# = 1 (mod 4) in SM; fibres tau = q t + i (t even). Claim (argued): when the primes = 1 (mod 4) of a b N W impose no
# condition (by reciprocity they cannot, if a, b, N, W are prime), q lies in the B-kernel, and the pair (g_A, f) = (1, q)
# survives every good prime p with (q/p) = 1 (pattern (0,0) is always in the image). So the good prime needed is at
# least the least p = 1 (mod 4), good, with (q/p) = -1. Prints, per fibre: q in B-span?, primes of N,a,b prime?, the
# killing prime of (1, q), and the least non-residue prime.
import sys, math
sys.dont_write_bytecode = True; sys.path.insert(0, '.')
from a2lawBlib import *
SM = [5, 13, 17, 29, 37, 41, 53, 61, 73, 89]
q = None
for c in range(10**5 + 1, 10**8, 8):
    if all(leg(c, p) for p in SM) and pari.isprime(c): q = c; break
print("q =", q, flush=True)
tabs = {}; got = 0; tried = 0
for t in range(2, 4000, 2):
    r, s = q*t, 1
    if math.gcd(r, s) != 1: continue
    tried += 1
    A, B = kernels(r, s)
    if q not in set(span(B)): continue
    got += 1
    s1, s2 = r*r - 1, 2*r; a, b = s1 + s2, s1 - s2; N = r*r + 1
    primeflags = [bool(pari.isprime(x)) for x in (abs(a), abs(b), N)]
    kill = None; lnr = None
    for p in range(5, 3000, 4):
        if not pari.isprime(p) or not is_good(r, s, p): continue
        if lnr is None and not leg(q, p): lnr = p
        if p not in tabs: tabs[p] = sqrt_tab(p)
        img = good_pair_image(r, s, p, tabs[p])
        if (chi(1, p), chi(q, p)) not in img: kill = p; break
    print(f"t = {t}: dim B {len(B)}; a, b, N prime: {primeflags}; (1, q) killed at {kill}; least good non-residue {lnr}", flush=True)
    if got >= 8: break
print("tried", tried, "fibres with q in the B-span:", got)
