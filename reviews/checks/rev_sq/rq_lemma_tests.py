# Written with Claude (an AI model) for this project: program of the separate AI review REV_SQ, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# REV_SQ: integer tests of Lemma I, Lemma Z and Lemma Z' (own code).
# Test A: arbitrary Gaussian primes.  For columns a, b with patterns k_a, k_b (both non-zero at row j) and
#   signs lam_a, lam_b:   D := p_j^l | lam_a*n_a + lam_b*n_b   (n = Im(alpha^2), exact integers)
#   against               P := p_j^l | F_s(B)  with m = -eps_a*k_a + eps_b*k_b (rows i != j), s = -(lam_a eps_a)(lam_b eps_b),
#   F_+ = Re(B)Im(B), F_- = (Re B - Im B)(Re B + Im B);  m = 0: P := (s == +1).
#   Lemma I + the first step of Lemma Z say D == P for l = 1 and l = 2.
#   On every positive instance the size inequalities of Z (l=1) and Z' (l=2) are checked in integers, and for l = 2
#   that p_j^2 divides a single one of the coprime factors.
import sys, itertools, random, math
sys.path.insert(0, "<workspace>/rev_sq")
from rq_core import *

def alpha(pis, k, unit=0, M0=1):
    a = (M0, 0)
    for _ in range(unit % 4): a = gmul(a, (0, 1))
    for pi, kk in zip(pis, k):
        a = gmul(a, gpow(pi, 1 + kk)); a = gmul(a, gpow(gconj(pi), 1 - kk))
    return a

def nval(pis, k, unit=0, M0=1):
    a = alpha(pis, k, unit, M0); return 2 * a[0] * a[1]          # Im(alpha^2)

def Bof(pis, others, m):
    B = (1, 0)
    for i, x in zip(others, m):
        B = gmul(B, gpow(pis[i] if x > 0 else gconj(pis[i]), abs(x)))
    return B

stats = dict(cases=0, pos1=0, pos2=0, mism=0, ineq_viol=0, twofactor=0, zero_m=0)
def check(ps, pis, j, ka, kb, la, lb):
    others = [i for i in range(3) if i != j]
    na, nb = nval(pis, ka), nval(pis, kb)
    ea, eb = ka[j], kb[j]
    m = tuple(-ea * ka[i] + eb * kb[i] for i in others); s = -(la * ea) * (lb * eb)
    p = ps[j]; prodm = 1
    for i, x in zip(others, m): prodm *= ps[i] ** abs(x)
    for l in (1, 2):
        q = p ** l
        D = (la * na + lb * nb) % q == 0
        if not any(m):
            P = (s == 1); stats["zero_m"] += 1
        else:
            B = Bof(pis, others, m)
            if s == 1: facs = [B[0], B[1]]
            else: facs = [B[0] - B[1], B[0] + B[1]]
            assert all(f != 0 for f in facs)
            P = (facs[0] * facs[1]) % q == 0
            if P:
                stats["pos%d" % l] += 1
                # size inequalities (squared / fourth powers to stay in integers)
                if s == 1 and all(x % 2 == 0 for x in m):
                    ok = q ** 4 <= 4 * prodm            # q <= sqrt2 * prod p^{|m|/4}
                    C = Bof(pis, others, tuple(x // 2 for x in m))
                    f4 = [C[0], C[1], C[0] - C[1], C[0] + C[1]]
                    if l == 2 and sum(1 for f in f4 if f % q == 0) != 1: stats["twofactor"] += 1
                elif s == 1:
                    ok = q ** 2 < prodm
                    if l == 2 and sum(1 for f in facs if f % q == 0) != 1: stats["twofactor"] += 1
                else:
                    ok = q ** 2 <= 2 * prodm
                    if l == 2 and sum(1 for f in facs if f % q == 0) != 1: stats["twofactor"] += 1
                if not ok: stats["ineq_viol"] += 1; print("INEQ VIOLATION", ps, pis, j, ka, kb, la, lb, m, s, l)
        stats["cases"] += 1
        if D != P:
            stats["mism"] += 1
            if stats["mism"] <= 5: print("MISMATCH", ps, pis, j, ka, kb, la, lb, m, s, l, D, P)

random.seed(20261224)
PR = primes1mod4(5, 100)
gp = {p: gauss_prime(p) for p in primes1mod4(5, 3000)}
pats = [k for k in itertools.product((-1, 0, 1), repeat=3)]
# A1: exhaustive, primes < 100, j = each row, conjugation choices modulo the global one
for ps in itertools.permutations(PR, 3):
    for cj in itertools.product((0, 1), repeat=2):
        pis = [gp[ps[0]]] + [gp[p] if c == 0 else gconj(gp[p]) for p, c in zip(ps[1:], cj)]
        j = random.randrange(3)
        cand = [k for k in pats if k[j] != 0]
        for ka in cand:
            for kb in cand:
                if ka == kb: continue
                lb = random.choice((1, -1))
                check(ps, pis, j, ka, kb, 1, lb)
print("A1 (exhaustive in primes < 100, random row and sign):", stats)
# A2: small modulus prime, large other primes (to produce instances modulo p^2)
big = primes1mod4(100, 3000)
for it in range(60000):
    pj = random.choice((5, 13, 17, 29)); p1, p2 = random.sample(big, 2)
    j = random.randrange(3); ps = [p1, p2]; ps.insert(j, pj)
    pis = [gp[p] if random.random() < .5 else gconj(gp[p]) for p in ps]
    cand = [k for k in pats if k[j] != 0]
    ka, kb = random.sample(cand, 2)
    check(tuple(ps), pis, j, ka, kb, random.choice((1, -1)), random.choice((1, -1)))
print("A1 + A2:", stats)

# A3: planted: choose the binomial first, then search primes that satisfy it modulo p_j^2, and confirm D.
planted = 0
for (m, s) in [((1, 0), 1), ((1, 0), -1), ((2, 0), -1), ((1, 1), 1), ((1, -1), -1), ((2, 1), 1), ((1, -2), -1), ((2, 2), 1), ((2, -2), -1)]:
    found = 0
    for pj in (5, 13, 17):
        for p1 in primes1mod4(5, 1500):
            if p1 == pj: continue
            for p2 in ((primes1mod4(5, 400)) if m[1] else [29 if pj != 29 and p1 != 29 else 37]):
                if p2 in (pj, p1): continue
                for c2 in (0, 1):
                    pis = [gp[p1], gp[p2] if c2 == 0 else gconj(gp[p2]), gp[pj]]
                    B = Bof(pis, [0, 1], m)
                    F = B[0] * B[1] if s == 1 else (B[0] - B[1]) * (B[0] + B[1])
                    if F % (pj * pj): continue
                    # realise it with columns: k_a = (0.., +1 at j), k_b with eps_b = +1: m = -k_a + k_b on the others
                    for ka in pats:
                        if ka[2] != 1: continue
                        kb = (ka[0] + m[0], ka[1] + m[1], 1)
                        if any(abs(x) > 1 for x in kb): continue
                        # s = -(la)(lb)  with eps = +1
                        la, lb = 1, -s
                        na, nb = nval(pis, ka), nval(pis, kb)
                        planted += 1; found += 1
                        if (la * na + lb * nb) % (pj * pj):
                            print("PLANTED FAIL", m, s, pj, p1, p2, ka, kb)
    print("planted binomial", m, s, ": instances modulo p^2 confirmed on integers:", found)
print("planted total:", planted)
