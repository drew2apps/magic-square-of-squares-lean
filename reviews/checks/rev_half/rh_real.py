# Written with Claude (an AI model) for this project: program of the separate AI review REV_HALF, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# Written with Claude (an AI model)
# REV_HALF real-data test: every M = p q r <= BOUND (distinct primes 1 mod 4), C(M) by brute force,
# every ordered pair / triple of signed elements at every prime of M.
import sys, itertools, time
import numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, '<workspace>/rev_half')
import rh_core as C
from rh_gauss import *
BOUND = int(sys.argv[1]) if len(sys.argv) > 1 else 300000
P = primes_1mod4(5, BOUND // 65 + 1)
TS = {p: two_squares(p) for p in P}
Ms = []
for a in range(len(P)):
    for b in range(a + 1, len(P)):
        if P[a] * P[b] * P[b] > BOUND * 4 and P[a] * P[b] * (P[b] + 4) > BOUND: break
        for c in range(b + 1, len(P)):
            if P[a] * P[b] * P[c] > BOUND: break
            Ms.append((P[a] * P[b] * P[c], (P[a], P[b], P[c])))
Ms.sort()
pats = [k for k in itertools.product((-1, 0, 1), repeat=3) if any(k)]
def brute(M):
    B = np.arange(1, int(M / 2 ** 0.5) + 2, dtype=np.int64)
    A2 = M * M - B * B
    A = np.rint(np.sqrt(A2.astype(np.float64))).astype(np.int64)
    ok = (A * A == A2) & (A > B)
    return sorted(int(2 * a * b) for a, b in zip(A[ok], B[ok]))
t0 = time.time()
st = dict(M=0, brute_bad=0, pair_tests=0, pair_hyp=0, pair_concl=0, pair_mism=0, pair_exact_bad=0, pair_bound_bad=0,
          hyp_at_5mod8=0, triple_inst=0, triple_bound_evals=0, triple_bound_bad=0, triple_m_zero=0, bin_tests=0, bin_hyp=0, bin_mism=0)
minratio = None; examples = []
for M, ps in Ms:
    pis = [TS[p] for p in ps]
    nk = {}
    for k in pats:
        a = (1, 0)
        for j in range(3):
            a = gmul(a, gmul(gpow(pis[j], 1 + k[j]), gpow(gconj(pis[j]), 1 - k[j])))
        nk[k] = gmul(a, a)[1]
    CM = sorted({abs(v) for v in nk.values()})
    st['M'] += 1
    if CM != brute(M) or len(CM) != 13: st['brute_bad'] += 1
    for j in range(3):
        pj = ps[j]; mod = pj * pj
        r = root_i(pis[j], 2)
        rho = [u_res(pis[i], r, mod) if i != j else 1 for i in range(3)]
        Sj = [k for k in pats if k[j] != 0]
        tau = {}
        for k in Sj:
            eps = k[j]; v = -eps
            for i in range(3):
                if i != j and k[i]: v = v * pow(rho[i], -eps * k[i], mod) % mod
            tau[k] = v % mod
        nm = {k: nk[k] % mod for k in Sj}
        half_pos = {}
        for k1 in Sj:
            for kd in Sj:
                if kd == k1 or kd == tuple(-x for x in k1): continue
                st['pair_tests'] += 1
                hyp = (nm[kd] - 2 * nm[k1]) % mod == 0
                con = (tau[kd] - 2 * tau[k1]) % mod == 0
                st['pair_hyp'] += hyp; st['pair_concl'] += con; st['pair_mism'] += (hyp != con)
                # binomial (Lemma I) on the same pairs, as a control of the bookkeeping
                st['bin_tests'] += 1
                h2 = (nm[kd] + nm[k1]) % mod == 0; c2 = (tau[kd] + tau[k1]) % mod == 0
                st['bin_hyp'] += h2; st['bin_mism'] += (h2 != c2)
                if hyp:
                    if pj % 8 != 1: st['hyp_at_5mod8'] += 1
                    K = [[k1[i], k1[i], kd[i], kd[i]] for i in range(3)]
                    m, kappa = C.ratio(K, j, [2], [0], 2)
                    G, B = Gof(m, kappa, pis)
                    if not gdivisible(G, pis[j], 2) or G == (0, 0): st['pair_exact_bad'] += 1
                    NB = gnorm(B)
                    if not (pj < 3 * NB) or not any(m) or gnorm(G) % mod != 0: st['pair_bound_bad'] += 1
                    q = Fr(3 * NB, pj); minratio = q if minratio is None or q < minratio else minratio
                    half_pos.setdefault(k1, []).append((kd, m, kappa))
                    if len(examples) < 6: examples.append((M, ps, pj, k1, kd, nk[k1], nk[kd], m, str(kappa)))
        # triples: p_j^2 | n(k1) + n(k2)  and  n(kd) = 2 n(k1):  the whole family m' + t*b
        for k1, lst in half_pos.items():
            for k2 in Sj:
                if k2 == k1 or k2 == tuple(-x for x in k1): continue
                if (nm[k2] + nm[k1]) % mod: continue
                K2 = [[k1[i], k2[i], 0, 0] for i in range(3)]
                b, sb = C.ratio(K2, j, [1], [0], -1)
                for (kd, m, kappa) in lst:
                    if kd == k2 or kd == tuple(-x for x in k2): continue
                    st['triple_inst'] += 1
                    for t in range(-3, 4):
                        mm = tuple(x + t * y for x, y in zip(m, b)); kk = kappa * sb ** t
                        if not any(mm): st['triple_m_zero'] += 1; continue
                        G, B = Gof(mm, kk, pis)
                        st['triple_bound_evals'] += 1
                        if not gdivisible(G, pis[j], 2) or not (pj < 3 * gnorm(B)): st['triple_bound_bad'] += 1
print(f'M = pqr <= {BOUND}: {st["M"]} values, {13*st["M"]} elements; C(M) from patterns != brute force: {st["brute_bad"]}   ({time.time()-t0:.0f}s)')
print(f'half relation, pairs: {st["pair_tests"]} tests modulo p_j^2; hypothesis n_d = 2 n_1 true in {st["pair_hyp"]}; Gaussian congruence true in {st["pair_concl"]}; mismatches {st["pair_mism"]}')
print(f'   on the instances: exact divisibility pi_j^2 | G fails {st["pair_exact_bad"]} times; bound p_j < 3 N(B) / m != 0 / p_j^2 | N(G) fails {st["pair_bound_bad"]} times; instances with p_j = 5 mod 8: {st["hyp_at_5mod8"]}; smallest 3N(B)/p_j: {float(minratio) if minratio else None}')
print(f'binomial control on the same pairs: {st["bin_tests"]} tests, hypothesis true in {st["bin_hyp"]}, mismatches {st["bin_mism"]}')
print(f'triples (p_j^2 | n_1 + n_2 and n_d = 2 n_1 mod p_j^2): {st["triple_inst"]} instances; family m\'+t*b, t in [-3,3]: {st["triple_bound_evals"]} bounds evaluated, failures {st["triple_bound_bad"]}; m\'\' = 0 occurred {st["triple_m_zero"]} times')
for e in examples: print('   example:', e)
