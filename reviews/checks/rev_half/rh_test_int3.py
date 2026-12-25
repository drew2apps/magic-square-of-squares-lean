# Written with Claude (an AI model) for this project: program of the separate AI review REV_HALF, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# Written with Claude (an AI model)
# REV_HALF integer tests on arbitrary Gaussian primes (no magic square assumed)
import sys, random, itertools, time
from fractions import Fraction as Fr
sys.path.insert(0, '<workspace>/rev_half')
import rh_core as C
from rh_gauss import *
random.seed(20261224)
P = primes_1mod4(5, 400)
TS = {p: two_squares(p) for p in P}
def rand_pis(pj=None, j=None):
    ps = random.sample(P, 3)
    if pj is not None:
        while pj in ps:
            ps = random.sample(P, 3)
        ps[j] = pj
    pis = []
    for p in ps:
        x, y = TS[p]
        c = random.choice([(x, y), (x, -y), (y, x), (-y, x), (-x, -y)])   # associates and conjugates
        pis.append(c)
    return ps, pis
def rand_K(zero_at=None):
    K = [[random.choice([-1, 1]) for _ in range(4)] for _ in range(3)]
    for j in range(3):
        if random.random() < 0.6:
            K[j][random.randrange(4)] = 0
    if zero_at is not None:
        j, c = zero_at
        K[j] = [random.choice([-1, 1]) for _ in range(4)]
        if c is not None:
            K[j][c] = 0
    return K

# ---- Test 3: every base relation of a row with a zero, integer form against exact Z[i] divisibility
INT = {  # zero column -> name -> (function of n giving the integer that must be 0 mod p_j^level)
 0: {'b1': lambda n: n[2] - n[1], 'b2': lambda n: n[3] + n[1], 'prod4': lambda n: n[2] * n[3] + n[1] * n[1]},
 1: {'b1': lambda n: n[2] - n[0], 'b2': lambda n: n[3] - n[0], 'prod4': lambda n: n[2] * n[3] - n[0] * n[0]},
 2: {'b1': lambda n: n[1] + n[0], 'half': lambda n: n[3] - 2 * n[0], 'quart4': lambda n: n[3] * n[3] + 4 * n[0] * n[1]},
 3: {'b1': lambda n: n[1] - n[0], 'half': lambda n: n[2] - 2 * n[0], 'quart4': lambda n: n[2] * n[2] - 4 * n[0] * n[1]},
}
t0 = time.time(); stat = {}
for trial in range(int(sys.argv[1]) if len(sys.argv) > 1 else 150000):
    j = random.randrange(3); c = random.randrange(4)
    pj = random.choice([5, 13, 17] if c < 2 else [17, 17, 41])
    K = rand_K(zero_at=(j, c)); ps, pis = rand_pis(pj, j)
    n = nvals(K, pis)
    for name, (m, kappa, level) in C.row_relations(K, j).items():
        G, B = Gof(m, kappa, pis)
        lhs = INT[c][name](n) % (pj ** level) == 0
        rhs = gdivisible(G, pis[j], level)
        s = stat.setdefault(name, [0, 0, 0, 0, 0])
        s[0] += 1; s[1] += lhs; s[2] += (lhs != rhs)
        if lhs:
            # size bound of rh_core.inequality, evaluated exactly on the instance
            q = C.inequality(j, m, kappa, level)
            if q is None: s[4] += 1; continue      # trivial relation 1 = 1 (m = 0, kappa = 1)
            coef, c2, c3, kind = q
            # p_j^level <= 2^c2 3^c3 prod p_i^(-coef_i): compare squares^2 to clear quarter exponents
            lhsI = pj ** (4 * level); rhsI = 2 ** int(4 * c2) * 3 ** int(4 * c3)
            for i in range(3):
                if i != j: rhsI *= ps[i] ** int(-4 * coef[i])
            if not lhsI <= rhsI: s[3] += 1
for name, s in sorted(stat.items()):
    print(f'Test 3 [{name}]: {s[0]} comparisons, {s[1]} instances ({s[4]} of them the trivial relation 1 = 1), mismatches {s[2]}, size-bound failures {s[3]}')
print(f'   ({time.time()-t0:.0f}s)')
