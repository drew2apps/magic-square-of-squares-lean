# Written by an AI model, not read by a person.
"""End-to-end control of hgm.solve_M with planted solutions: for a random cofactor M, prime q, exponent l, three
random distinct lines (two with n = l) and random signs, weight the third line by the rational number lambda that
makes the relation hold; require q not dividing numerator or denominator of lambda (then the q-adic steps are
unchanged) and that the weighted relation is not an identity; solve_M with that weight must return the plant.
Also: brute force over small M, q, l with weights 1 (no relation holds) against solve_M.
Run from the repository root: python3 -I experiments/research-pairing/hourglass_fixed_cofactor/control_m.py"""
import sys, os, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hgm import *
random.seed(2026112811)
MS = [5, 13, 17, 25, 29, 37, 41, 65, 85, 125, 145, 169, 185, 205, 221, 325, 425, 1105]
QS = [5, 13, 17, 29, 37, 41, 53, 61]
n = 0; good = 0; kinds = {}
def run_plant(M, fac, Ws, q, sg, l, i, j, s, t, n3, e3, key):
    global n, good
    x1 = gmul(Ws[i], gpow(sg, 4*l))[1]; x2 = gmul(Ws[j], gpow(sg, 4*l))[1]
    x3 = q**(2*(l-n3)) * gmul(Ws[t], gpow(sg, 4*n3))[1]
    if x3 == 0 or x1 + s*x2 == 0: return
    lam = Fr(-(x1 + s*x2), e3*x3)
    if lam.numerator % q == 0 or lam.denominator % q == 0: return
    sols, st = solve_M(M, fac, coef3=(lam.numerator, lam.denominator))
    if st['zero']: return      # weighted relation degenerate for some triple; skip this plant
    def same(sol):
        if sol['q'] != q or sol['l'] != l or sol.get('sigma') != sg: return False
        L = sol['lines']
        if n3 == l:
            return L[2] == (Ws[t], l) and sol['eps'][2] == e3 and sol['eps'][1] == s \
                   and sorted([L[0], L[1]]) == sorted([(Ws[i], l), (Ws[j], l)])
        return L == [(Ws[i], l), (Ws[j], l), (Ws[t], n3)] and sol['eps'] == (1, s, e3)
    hit = any(same(sol) for sol in sols)
    kinds.setdefault(key, [0, 0]); kinds[key][0] += 1; kinds[key][1] += hit
    n += 1; good += hit
    if not hit: print("MISSED", M, q, sg, l, Ws[i], Ws[j], s, Ws[t], n3, e3, lam)
# plants of type A: all three lines with n = l
while n < 300:
    M = random.choice(MS); q = random.choice(QS)
    if M % q == 0: continue
    l = random.choice((1, 2, 3)); fac = eligible(M)
    Ws = sorted(set(canon(gmul(w, w)) for w in reps(fac)))
    if len(Ws) < 3: continue
    sg = random.choice((gauss_prime(q), gconj(gauss_prime(q))))
    i, j, t = random.sample(range(len(Ws)), 3)
    if i > j: i, j = j, i
    run_plant(M, fac, Ws, q, sg, l, i, j, random.choice((1, -1)), t, l, random.choice((1, -1)), 'A (all n = l)')
# plants of type B: need conj(sigma)^(2h) | W_i + s W_j; search the pairs that have this
nA = n
MB = [M for M in range(5, 6000) if eligible(M)]
while n < nA + 300:
    M = random.choice(MB); fac = eligible(M)
    ws = reps(fac); Ws = sorted(set(canon(gmul(w, w)) for w in ws))
    found = []
    for i in range(len(Ws)):
        for j in range(i+1, len(Ws)):
            for s in (1, -1):
                kap = (Ws[i][0] + s*Ws[j][0], Ws[i][1] + s*Ws[j][1])
                for q in QS + [73, 89, 97, 101]:
                    if M % q == 0 or gnorm(kap) % q**2: continue
                    for sg in (gauss_prime(q), gconj(gauss_prime(q))):
                        h = 0
                        while gdivexact(kap, gpow(gconj(sg), 2*(h+1))) is not None: h += 1
                        if h: found.append((i, j, s, q, sg, h))
    if not found: continue
    i, j, s, q, sg, hmax = random.choice(found)
    h = random.randint(1, hmax); n3 = random.choice((0, 0, 1, 2)); l = h + n3
    t = random.randrange(len(Ws))
    run_plant(M, fac, Ws, q, sg, l, i, j, s, t, n3, random.choice((1, -1)), 'B n3 = 0' if n3 == 0 else 'B 0 < n3 < l')
print("planted", n, "found", good)
for kk in sorted(kinds): print("  ", kk, kinds[kk])
# brute force with weights 1
zero = 0; cases = 0; alg = 0
for M in MS:
    fac = eligible(M); Ws = sorted(set(canon(gmul(w, w)) for w in reps(fac)))
    sols, st = solve_M(M, fac); alg += len(sols)
    for q in QS:
        if M % q == 0: continue
        for sg in (gauss_prime(q), gconj(gauss_prime(q))):
            for l in (0, 1, 2, 3):
                lines = [(W, nn) for W in Ws for nn in range(l+1)]
                xs = [q**(2*(l-nn)) * gmul(W, gpow(sg, 4*nn))[1] for (W, nn) in lines]
                xs = sorted(set(abs(x) for x in xs if x != 0)); S = set(xs)
                for a in range(len(xs)):
                    for b in range(a+1, len(xs)):
                        cases += 1
                        if xs[a] + xs[b] in S: zero += 1
print("brute force: pairs of deviations", cases, "with a third equal to their sum:", zero, "; solve_M solutions:", alg)
print("# matches" if good == n and n >= 600 and zero == 0 and alg == 0 else "# DIFFERS")
