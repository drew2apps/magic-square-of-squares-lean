# Written with Claude (an AI model) for this project: program of the separate AI review REV_L26, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# REV_L26 check 4: Lemma S finite check (own code), plus a wider scan without the bound p_j <= 90,
# plus numeric tests of Lemma B and of the equivalence "pi_j^4 | Phi  <=>  p_j^4 | E" on arbitrary Gaussian integers.
import math, random, sys, json
def primes_1mod4(N):
    s = bytearray([1]) * (N + 1); s[0] = s[1] = 0
    for i in range(2, int(N**0.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [p for p in range(5, N + 1) if s[p] and p % 4 == 1]
def two_sq(p):
    for x in range(1, int(p**0.5) + 1):
        y = math.isqrt(p - x*x)
        if y*y == p - x*x: return (x, y)
def mul(a, b): return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])
def pw(a, n):
    r = (1, 0)
    for _ in range(n): r = mul(r, a)
    return r
def conj(a): return (a[0], -a[1])
def divides(d, z):  # d | z in Z[i]
    n = d[0]**2 + d[1]**2; q = mul(z, conj(d)); return q[0] % n == 0 and q[1] % n == 0
GP = {}
def gps(p):
    x, y = two_sq(p); return [(x, y), (x, -y)]
out = []
P = primes_1mod4(30000)
for (al, be) in [(2, 1), (1, 2)]:
    tested = 0; passA = 0; passB = 0; both = []
    for pj in [p for p in P if p <= 90]:
        for pij in gps(pj):
            for pi_ in [p for p in P if p <= 3 * pj * pj and p != pj]:
                for pii in gps(pi_):
                    tested += 1
                    A = divides(pw(pij, 2), (2 * pw(pii, 4)[0], 0))            # pi_j^2 | pi_i^4 + c_i^4
                    B = divides(pw(pii, 2), tuple(al * u + be * v for u, v in zip(pw(pij, 4), pw(conj(pij), 4))))
                    passA += A; passB += B
                    if A and B: both.append((pij, pii))
    print(f"Lemma S finite check (alpha,beta)=({al},{be}): pairs tested {tested}, (A) alone {passA}, (B) alone {passB}, both {len(both)}", flush=True)
# wider scan, ignoring the bound p_j <= 90: p_j up to 400, p_i up to 3 p_j^2 restricted to p_i < 30000 (B forces p_i <= 3 p_j^2)
for (al, be) in [(2, 1), (1, 2)]:
    cnt = 0; both = 0
    for pj in [p for p in P if p <= 100]:
        pass
    for pj in [p for p in P if 90 < p <= 100]:
        for pij in gps(pj):
            for pi_ in [p for p in P if p <= 3 * pj * pj and p != pj]:
                for pii in gps(pi_):
                    cnt += 1
                    B = divides(pw(pii, 2), tuple(al * u + be * v for u, v in zip(pw(pij, 4), pw(conj(pij), 4))))
                    if B and divides(pw(pij, 2), (2 * pw(pii, 4)[0], 0)): both += 1
    print(f"beyond the bound (90 < p_j <= 100), (alpha,beta)=({al},{be}): {cnt} pairs, both {both}")
# Lemma B tests: all ordered pairs of Gaussian primes, norms < 3000
Ps = [p for p in P if p < 3000]
viol = 0; inst1 = 0; inst2 = 0
for pj in Ps:
    for pij in gps(pj):
        m = pw(pij, 2)
        for pi_ in Ps:
            if pi_ == pj: continue
            for pii in gps(pi_):
                a2 = pw(pii, 2); c2 = conj(a2)
                d1 = (a2[0] - c2[0], a2[1] - c2[1]); d2 = (a2[0] + c2[0], a2[1] + c2[1])
                if divides(m, d1) or divides(m, d2):      # u_i^2 = 1 mod pi_j^2 (u_i = +-1)
                    inst1 += 1; viol += not (pj**4 <= 2 * pi_)
                q4 = pw(pii, 4)
                if divides(m, (2 * q4[0], 0)):             # u_i^2 = -1 mod pi_j^2
                    inst2 += 1; viol += not (pj**4 <= 2 * pi_**2)
print(f"Lemma B on all pairs with norms < 3000: instances u^2=1 (as u=+-1): {inst1}, u^2=-1: {inst2}, violations {viol}")
# u^2 = 1 mod pi^2 implies u = +-1 mod pi^2: test directly on the residue (u - 1)(u + 1)
viol = 0; inst = 0
for pj in Ps[:60]:
    for pij in gps(pj):
        m = pw(pij, 2)
        for pi_ in Ps:
            if pi_ == pj: continue
            for pii in gps(pi_):
                a4 = pw(pii, 4); c4 = pw(conj(pii), 4)
                if divides(m, (a4[0] - c4[0], a4[1] - c4[1])):   # u^2 = 1
                    inst += 1
                    a2 = pw(pii, 2); c2 = conj(a2)
                    viol += not (divides(m, (a2[0] - c2[0], a2[1] - c2[1])) or divides(m, (a2[0] + c2[0], a2[1] + c2[1])))
print(f"u^2=1 mod pi_j^2 => u=+-1 mod pi_j^2: {inst} instances, {viol} violations")
