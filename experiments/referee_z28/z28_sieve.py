"""Written by an AI model (z28), not read by a person.
Review z28. Run from this directory:  python3 -I z28_sieve.py   (about 30 s; cypari2). Q = 10^6, K = 12 fixed.
Conditional sieve search for e = p^k q (l = 1), using Theorem S2 (shapes + first step), which I re-derived:
any solution has p^{2g} | Re or Im of sigma^{2u} with g >= 1, u in {1, 2} (2b: u = 1, 2a: u = 2), so
p^2 divides Re(sigma^2), Im(sigma^2) or Re(sigma^4) (Im(sigma^4) = 2 Re Im). For each prime q = 1 mod 4 up to Q,
factor these, take the primes p = 1 mod 4 with p^2 | one of them, and for k = 1..K test the FULL x-set of
e = p^k q (all 3k+1 deviations, computed from all representations of 2e^2 via the Gaussian formula) for x1 + x2 = x3.
Conditional on Theorem S2(b): not an unconditional search.
"""
import sys, bisect, time
import cypari2
pari = cypari2.Pari()
pari.allocatemem(4*10**8)
Q, K = 10**6, 12
def gm(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def gpw(a, n):
    r = (1, 0)
    for _ in range(n): r = gm(r, a)
    return r
QF = pari('Qfb(1,0,1)')
def gprime(p):
    s = pari.qfbsolve(QF, p); return (abs(int(s[0])), abs(int(s[1])))
def xs(pi, si, k, l):
    pb = (pi[0], -pi[1]); sb = (si[0], -si[1])
    out = []
    P = [gpw(pi, j) for j in range(2*k+1)]; PB = [gpw(pb, j) for j in range(2*k+1)]
    S = [gpw(si, j) for j in range(2*l+1)]; SB = [gpw(sb, j) for j in range(2*l+1)]
    for a in range(0, k+1):
        for b in range(-l, l+1):
            if a == 0 and b <= 0: continue
            G = gm(gm(P[k+a], PB[k-a]), gm(S[l+b], SB[l-b]))
            out.append(abs(gm(G, G)[1]))
    return sorted(out)
t0 = time.time()
nq = 0; ncand = 0; ntests = 0; hits = []
qs = [int(q) for q in pari.primes([5, Q]) if int(q) % 4 == 1]
for q in qs:
    nq += 1
    si = gprime(q)
    s2 = gm(si, si); s4 = gm(s2, s2)
    cands = set()
    for Y in (s2[0], s2[1], s4[0]):
        Y = abs(Y)
        if Y < 25: continue
        fa = pari.factor(Y)
        for i in range(len(fa[0])):
            pp, ee = int(fa[0][i]), int(fa[1][i])
            if pp % 4 == 1 and ee >= 2 and pp != q:
                cands.add(pp)
    for p in sorted(cands):
        ncand += 1
        pi = gprime(p)
        for k in range(1, K+1):
            X = xs(pi, si, k, 1); St = set(X); ntests += 1
            for i in range(len(X)):
                for j in range(i, len(X)):
                    if X[i] + X[j] in St:
                        hits.append((p, q, k, X[i], X[j]))
print('Q = %d: %d primes q; %d candidate pairs (p, q); %d centre roots p^k q tested (k <= %d); hits: %s'
      % (Q, nq, ncand, ntests, K, hits))
print('# matches' if not hits and (nq, ncand, ntests) == (39175, 10201, 122412) else '# DIFFERS')
