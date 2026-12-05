"""Written by an AI model (g2), not read by a person.
EVIDENCE.  Post-process sextic_k3 hits over F_p: rebuild phi, factor every l_c o phi over F_p, odd points (with
t = infinity), b = total degree of distinct odd irreducible factors, r = affine F_2 rank of the u_c (over the factor
basis = over Fbar_p), genus 1 + 2^(r-2)(b-4) (rational Gamma, phi birational: checked in C).  Dedup by the image
curve (the 3x7 coefficient row space of phi up to reparametrisation is not canonical; we dedup by the multiset of
(b, r, X_0) and by the reduced row echelon form of phi's coefficient matrix after normalising t -> all of PGL2 is
too costly; keep all).  usage: post.py p c1 c2 c3 < hits"""
import sys, itertools
from sage.all__sagemath_singular import GF, PolynomialRing, matrix
p = int(sys.argv[1]); cb = [int(x) for x in sys.argv[2:5]]
F = GF(p); R = PolynomialRing(F, 't'); t = R.gen()
nu = next(x for x in range(2, p) if all((y * y) % p != x for y in range(1, p)))
L = [[1, a // 3 - 1, a % 3 - 1] for a in range(9)]
M = matrix(F, [L[c] for c in cb]); Mi = M.inverse()
def cubic(k):
    q = []
    for i in range(4): q.append(k % p); k //= p
    return q
reps = []
reps.append([0, p - 1, 1, 0]); reps.append([(-nu) % p, 0, 1, 0])
for a, b in itertools.product(range(p), range(p)):
    if all((x**3 + a * x + b) % p for x in range(p)): reps.append([b, a, 0, 1]); break
reps.append([0, 1, 0, 0]); reps.append([1, 0, 0, 0])
def sq(q, kap):
    f = [0] * 7
    for i in range(4):
        for j in range(4): f[i + j] += q[i] * q[j]
    return [kap * x % p for x in f]
def affine_rank(vecs):
    v0 = vecs[0]; rows = [v ^ v0 for v in vecs[1:]]; rows = [r for r in rows if r]; rank = 0
    while rows:
        piv = max(rows); rank += 1; hb = piv.bit_length() - 1
        rows = [r ^ piv if (r >> hb) & 1 else r for r in rows if r != piv]; rows = [r for r in rows if r]
    return rank
from collections import Counter
stats = Counter(); low = []
for line in sys.stdin:
    r_, k2, e2, k3, e3, mask = [int(x) for x in line.split()]
    A = [sq(reps[r_], 1), sq(cubic(k2), e2), sq(cubic(k3), e3)]
    Ap = [sum(F(A[k][i]) * t**i for i in range(7)) for k in range(3)]
    phi = [sum(Mi[s, k] * Ap[k] for k in range(3)) for s in range(3)]
    factors = []; u = []
    for c in range(9):
        f = sum(F(L[c][s]) * phi[s] for s in range(3))
        mask_c = 0
        if f == 0: mask_c = None; u.append(None); continue
        if (6 - f.degree()) % 2:
            if 'inf' not in factors: factors.append('inf')
            mask_c |= 1 << factors.index('inf')
        for g, e in f.factor():
            if e % 2:
                if g not in factors: factors.append(g)
                mask_c |= 1 << factors.index(g)
        u.append(mask_c)
    if None in u: stats['cell line'] += 1; continue
    b = sum(1 if g == 'inf' else g.degree() for g in factors)
    rr = affine_rank(u)
    g = 1 + 2 ** rr * (b - 4) / 4
    x0 = sum(1 for m in u if m == 0)
    stats[(b, rr, g, x0)] += 1
    if g <= 4: low.append((line.strip(), b, rr, g))
print('p=%d basis %s: %d curves; (b, r, genus, |X0|) counts:' % (p, cb, sum(stats.values())))
for k, v in sorted(stats.items(), key=lambda kv: (str(kv[0]))): print('   ', k, v)
print('genus <= 4 hits:', len(low))
for x in low[:20]: print('   ', x)
