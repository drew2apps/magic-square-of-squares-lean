"""Written by an AI model, not read by a person.

lemma_x3h3_check.py -- bookkeeping check of Lemma X3 and Lemma H3 of NINE_THREE_PRIMES.md section 3 on actual
Gaussian primes (NOT on solutions: none is known).  For random primes, exponents k_i <= 3, Step-U supports, role
assignments and signs, and for every prime i and every relation (R1)-(R4):
 (X3) if the three vectors are extreme at i:   R = pi^{4k} T - conj(pi)^{4k} conj(T)  exactly, and the content
      C = prod_j pi_j^{2(k_j+m_j)} conj(pi_j)^{2(k_j-M_j)} divides T;
 (H3) if exactly one vector E of the relation is not extreme at i (deficiency g):
      R + conj(pi)^{4k-2g} K M  is divisible by pi^{4k-2g},
      M = conj(pi)^{2g} (c_x s_x A_x + c_y s_y A_y) + c_E s_E pi^{2g} A_E   as in the note;
      and N = c_x s_x A'_x + c_y s_y A'_y satisfies: R + conj(pi)^{4k} K' N is divisible by pi^{2g}.
Here R = sum c_x s_x (G_x^2 - conj(G_x)^2) is the relation (zero at a solution).  Fixed seed.

Run from the repository root:  python3 -I experiments/research-pairing/nine_three_primes/lemma_x3h3_check.py
"""
import sys, pathlib, random, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import classify_lib as CL
random.seed(20261128)
ok = True

def mul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def conj(a): return (a[0], -a[1])
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def sc(c, a): return (c * a[0], c * a[1])
def cpow(a, n):
    r = (1, 0)
    for _ in range(n): r = mul(r, a)
    return r
def divisible(a, pi, p, n):
    """is a divisible by pi^n ?  (pi a Gaussian prime of norm p)"""
    b = mul(a, cpow(conj(pi), n)); q = p ** n
    return b[0] % q == 0 and b[1] % q == 0

PR = {5: (2, 1), 13: (3, 2), 17: (4, 1), 29: (5, 2), 37: (6, 1), 41: (5, 4), 53: (7, 2), 61: (6, 5)}
REL = {(0, 1, 2): (-1, -1, 1), (0, 1, 3): (-1, 1, 1), (0, 2, 3): (-2, 1, 1), (1, 2, 3): (-2, 1, -1)}
SUP = {}
nx = nh = nfs = 0
for trial in range(4000):
    ps = random.sample(sorted(PR), 3)
    k = tuple(sorted(random.choice([1, 2, 3]) for _ in range(3)))
    if k not in SUP: SUP[k] = CL.supports(k)
    pis = [PR[p] if random.random() < 0.5 else conj(PR[p]) for p in ps]
    S = list(random.choice(SUP[k])); random.shuffle(S)
    s = [1] + [random.choice([1, -1]) for _ in range(3)]
    def G2(v):
        g = (1, 0)
        for j in range(3):
            g = mul(g, mul(cpow(pis[j], 2 * (k[j] + v[j])), cpow(conj(pis[j]), 2 * (k[j] - v[j]))))
        return g
    for tri, coef in REL.items():
        R = (0, 0)
        for idx, c in zip(tri, coef):
            g = G2(S[idx]); R = add(R, sc(c * s[idx], add(g, sc(-1, conj(g)))))
        for i in range(3):
            pi, p, ki = pis[i], ps[i], k[i]
            # normalise: vectors with |alpha_i| = k_i get alpha_i = +k_i; others alpha_i >= 0
            vs = []; ss = []
            for idx in tri:
                v = S[idx]; sg = s[idx]
                if v[i] < 0: v = tuple(-x for x in v); sg = -sg
                vs.append(v); ss.append(sg)
            others = [j for j in range(3) if j != i]
            ext = [t for t in range(3) if vs[t][i] == ki]
            def mono(expo):   # expo: dict j -> (a, b): pi_j^a conj(pi_j)^b
                g = (1, 0)
                for j, (a, b) in expo.items(): g = mul(g, mul(cpow(pis[j], a), cpow(conj(pis[j]), b)))
                return g
            if len(ext) == 3:
                T = (0, 0)
                for t in range(3):
                    mu = mono({j: (2 * (k[j] + vs[t][j]), 2 * (k[j] - vs[t][j])) for j in others})
                    T = add(T, sc(coef[t] * ss[t], mu))
                lhs = add(mul(cpow(pi, 4 * ki), T), sc(-1, mul(cpow(conj(pi), 4 * ki), conj(T))))
                if lhs != R: ok = False
                for j in others:
                    m = min(v[j] for v in vs); M = max(v[j] for v in vs)
                    if not divisible(T, pis[j], ps[j], 2 * (k[j] + m)): ok = False
                    if not divisible(T, conj(pis[j]), ps[j], 2 * (k[j] - M)): ok = False
                nx += 1
            elif len(ext) == 2:
                e_ = [t for t in range(3) if t not in ext][0]; x_, y_ = ext
                g = ki - vs[e_][i]
                mm = {j: min(v[j] for v in vs) for j in others}; MM = {j: max(v[j] for v in vs) for j in others}
                A = lambda t: mono({j: (2 * (MM[j] - vs[t][j]), 2 * (vs[t][j] - mm[j])) for j in others})
                K = mono({j: (2 * (k[j] - MM[j]), 2 * (k[j] + mm[j])) for j in others})
                Mv = add(mul(cpow(conj(pi), 2 * g), add(sc(coef[x_] * ss[x_], A(x_)), sc(coef[y_] * ss[y_], A(y_)))),
                         sc(coef[e_] * ss[e_], mul(cpow(pi, 2 * g), A(e_))))
                chk = add(R, mul(cpow(conj(pi), 4 * ki - 2 * g), mul(K, Mv)))
                if not divisible(chk, pi, p, 4 * ki - 2 * g): ok = False
                nh += 1
                # first step with x, y only
                m2 = {j: min(vs[x_][j], vs[y_][j]) for j in others}; M2 = {j: max(vs[x_][j], vs[y_][j]) for j in others}
                A2 = lambda t: mono({j: (2 * (M2[j] - vs[t][j]), 2 * (vs[t][j] - m2[j])) for j in others})
                K2 = mono({j: (2 * (k[j] - M2[j]), 2 * (k[j] + m2[j])) for j in others})
                N = add(sc(coef[x_] * ss[x_], A2(x_)), sc(coef[y_] * ss[y_], A2(y_)))
                if A2(y_) != conj(A2(x_)): ok = False
                chk2 = add(R, mul(cpow(conj(pi), 4 * ki), mul(K2, N)))
                if not divisible(chk2, pi, p, 2 * g): ok = False
                nfs += 1
            else:
                ok = False   # Step U forbids two non-extreme vectors at one prime
print("# lemma_x3h3_check.py: 4000 random (primes, exponents <= 3, support, roles, signs)")
print("Lemma X3 identity and content divisibility: %d (relation, prime) pairs checked" % nx)
print("Lemma H3 precision pi^(4k-2g): %d pairs checked; first step pi^(2g): %d pairs checked" % (nh, nfs))
print("# matches" if ok else "# DIFFERS")
