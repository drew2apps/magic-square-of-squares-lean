"""Written by an AI model (z47), not read by a person.
Independent check of 7G-E-4 (bounded alternatives enumerated) and of the index-prime handling, on the round-13 list:
for every OPEN non-side pattern, every alternative that is bounded (no degree identity, theta_lo > theta_hi) is
enumerated with z41's LP region (box from the feasible vertices, exact test of every prime pair with z41's
holds_int) and z47's own exact relation (Python Gaussian integers, both sigma and conj(sigma)); also reports, per
support, the primes = 1 mod 4 dividing an index and whether (HC2) covers them (r^exponent <= 10^9).
Usage: python3 -I -B z47_enum.py Z41_DIR RESIDUAL13"""
import sys, math
from fractions import Fraction as Fr
sys.path.insert(0, sys.argv[1])
import z41engine as E
from mpmath import mp, mpf, exp as mexp
rows = E.parse(sys.argv[2])
def gp(p):
    for a in range(1, int(p**0.5) + 1):
        b2 = p - a*a; b = math.isqrt(b2)
        if b*b == b2: return (a, b)
def gmul(u, v): return (u[0]*v[0] - u[1]*v[1], u[0]*v[1] + u[1]*v[0])
def gpow(u, n):
    r = (1, 0)
    for _ in range(n): r = gmul(r, u)
    return r
def rel(p, q, pi, sg, k, l, lines, eps):
    tot = 0
    for (m, n), e in zip(lines, eps):
        a = gpow(pi, 4*abs(m)); a = a if m >= 0 else (a[0], -a[1])
        b = gpow(sg, 4*abs(n)); b = b if n >= 0 else (b[0], -b[1])
        tot += e * p**(2*(k - abs(m))) * q**(2*(l - abs(n))) * gmul(a, b)[1]
    return tot
print("Written by an AI model (z47), not read by a person.")
for k, l, vecs, fam, pats in rows:
    if 'side' in fam: continue
    vt = ' '.join(f"({a}, {b})" for a, b in vecs)
    excs = None
    for eps, st in pats:
        if not st.startswith('OPEN'): continue
        base, alts, info = E.support_constraints(k, l, vecs, eps)
        if excs is None: excs = E.exceptional(info, k, l)
        h = info['q'][2]; j = info['p'][2]
        for aq in alts['q']:
            for ap in alts['p']:
                cons = base + [aq[4], ap[4]]
                if E.decide_ineq(cons) in ('empty', 'noprime'): continue
                if E.decide_ineq(cons + E.c2(k, l)) == 'empty': continue
                d1, d2 = aq[0], ap[0]
                if d1*d2 == 16*j*h or (k > j and d1*l == 4*h*(k - j)) or (l > h and d2*k == 4*j*(l - h)): continue
                lo = max(Fr(4*h, d1), Fr(l - h, k)); hi = min(Fr(d2, 4*j), Fr(l, k - j))
                if lo <= hi: continue
                fv = E.feasible_vertices(cons + E.FLOOR)
                pmax = int(mexp(max(x for x, y in fv)) * (1 + mpf(10)**-20)) + 2
                qmax = int(mexp(max(y for x, y in fv)) * (1 + mpf(10)**-20)) + 2
                pr = [r for r in E.PR if r <= max(pmax, qmax)]
                npairs = zeros = 0; c2cov = 0
                for p in pr:
                    if p > pmax: break
                    pi = gp(p)
                    for q in pr:
                        if q > qmax: break
                        if q == p or not all(E.holds_int(c, p, q) for c in cons): continue
                        npairs += 1
                        if min(p**k, q**l) <= 10**9: c2cov += 1
                        s0 = gp(q)
                        for sg in (s0, (s0[0], -s0[1])):
                            if rel(p, q, pi, sg, k, l, vecs, eps) == 0: zeros += 1
                print(f"{k} {l} | {vt} | {fam} | {eps} deg ({d1},{d2}) bounded theta in ({float(lo):.3f} > {float(hi):.3f}): box p <= {pmax}, q <= {qmax}; "
                      f"prime pairs satisfying the inequalities {npairs} (of them with min(p^k, q^l) <= 10^9: {c2cov}); relation zeros {zeros}", flush=True)
    if excs is not None and excs[0]:
        print(f"{k} {l} | {vt} | {fam} | index primes present; all covered by (HC2): {excs[1]}")
