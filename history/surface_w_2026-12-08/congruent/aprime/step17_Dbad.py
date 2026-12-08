# Written with Claude (an AI model). Tier D. Uniform bad-prime conditions from the descent lemma (Z1(sigma), Z2(sigma)
# in Q(i)^2 at every point of S2(Q)):
#   (D1) for every prime p = 1 mod 4 with v_p(s1) odd: (s2/p) = 1;   (D2) for every p = 1 mod 4 with v_p(s2) odd: (s1/p) = 1.
# Proof: p | s1 gives Z1 = s2 conj(sigma)^2 + s1 sigma^2; with v_p(s1) odd the component valuations force the class of
# s2 (see report). Counts on T' (r <= 300), and the p-adic test (step16) at the other bad primes p = 1 mod 4 <= 20000.
import sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
from step16_badprimes import solvable
leg = lambda a, p: pow(a % p, (p - 1)//2, p) == 1
def vp(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
C = json.load(open('step5_certs_300.json'))
surv = []; killed = {}
for k in C:
    r, s = map(int, k.split(','))
    s1, s2 = r*r - s*s, 2*r*s
    why = None
    for p in [int(q) for q in pari.factor(s1)[0]]:
        if p % 4 == 1 and vp(s1, p) % 2 and not leg(s2, p): why = ('D1', p); break
    if not why:
        for p in [int(q) for q in pari.factor(s2)[0]]:
            if p % 4 == 1 and vp(s2, p) % 2 and not leg(s1, p): why = ('D2', p); break
    if why: killed[k] = why
    else: surv.append(k)
print(f"T' (r <= 300): {len(C)} fibres; killed by (D1)/(D2): {len(killed)}; survivors: {len(surv)}", flush=True)
# p-adic test at the remaining bad primes p = 1 mod 4 (primes of s1 s2 with even valuation, of ab, N, W) for survivors
surv2 = []
for k in surv:
    r, s = map(int, k.split(','))
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s; W = s1**8 + 14*s1**4*s2**4 + s2**8
    bad = sorted({int(q) for n in (s1, s2, a, b, N, W) for q in pari.factor(abs(n))[0] if int(q) % 4 == 1})
    res = None
    for p in bad:
        if p > 20000: continue
        ok, maybe = solvable(r, s, p, K=6 if p < 100 else (4 if p < 2000 else 3))
        if not ok and not maybe: res = p; break
    if res: killed[k] = ('padic', res)
    else: surv2.append(k)
    print(k, 'p-adic kill at', res, flush=True)
print(f"after p-adic test at bad primes p = 1 mod 4 <= 20000: survivors {len(surv2)}: {surv2}")
json.dump(dict(killed=killed, survivors=surv2), open('step17_Dbad.json', 'w'))
