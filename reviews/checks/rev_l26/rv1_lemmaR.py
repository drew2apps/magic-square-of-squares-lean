# Written with Claude (an AI model) for this project: program of the separate AI review REV_L26, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# REV_L26 check 1: Lemma R(a)/(b) as a polynomial identity, own derivation, own code.
# pi_j = x_j + i y_j, c_j = conj.  b_j(k) = (pi^(1+k) c^(1-k))^2.  n_a = Im(prod_j b_j(K[j][a])).
# Own derivation: 2i n_a = w_a - conj(w_a).  At row j with e = K[j][a] != 0, w_a = b_j(e) W_a.
#   e=-1: w = c^4 W, conj w = pi^4 conj W  -> coefficient of c^4 is +W, of pi^4 is -conj W
#   e=+1: w = pi^4 W, conj w = c^4 conj W -> coefficient of c^4 is -conj W, of pi^4 is +W
# so 2i E_r = c^4 * Phi - pi^4 * conj(Phi) (+ p^2 * (zero column term)) with
#   Phi = sum_a lam_a * (W_a if e=-1 else -conj(W_a)).
import json, sys, itertools
import sympy as sp
x = sp.symbols('x1:4', integer=True); y = sp.symbols('y1:4', integer=True)
I = sp.I
P = [x[j] + I*y[j] for j in range(3)]; C = [x[j] - I*y[j] for j in range(3)]
def b(j, k): return (P[j]**(1+k) * C[j]**(1-k))**2
def bc(j, k): return (C[j]**(1+k) * P[j]**(1-k))**2   # conjugate of b(j,k)
REL = {'E1': ((0, 1, 2), (1, 1, -1)), 'E2': ((0, 1, 3), (1, -1, -1))}

def check(K):
    out = []
    w = [sp.Mul(*[b(j, K[j][a]) for j in range(3)]) for a in range(4)]
    wc = [sp.Mul(*[bc(j, K[j][a]) for j in range(3)]) for a in range(4)]
    for j in range(3):
        oth = [i for i in range(3) if i != j]
        for rn, (cols, lam) in REL.items():
            twoiE = sum(l * (w[a] - wc[a]) for a, l in zip(cols, lam))
            Phi = 0; Phic = 0; zero = []
            for a, l in zip(cols, lam):
                e = K[j][a]
                W = sp.Mul(*[b(i, K[i][a]) for i in oth]); Wc = sp.Mul(*[bc(i, K[i][a]) for i in oth])
                if e == -1: Phi += l * W; Phic += l * Wc
                elif e == 1: Phi += -l * Wc; Phic += -l * W
                else: zero.append((a, l))
            rhs = C[j]**4 * Phi - P[j]**4 * Phic
            pj2 = (x[j]**2 + y[j]**2)**2
            for a, l in zero:
                W = sp.Mul(*[b(i, K[i][a]) for i in oth]); Wc = sp.Mul(*[bc(i, K[i][a]) for i in oth])
                rhs += l * pj2 * (W - Wc)
            ok = sp.expand(twoiE - rhs) == 0
            # Local form: term of column a is coefficient (-lam*e) times X^(-e K[i1][a]) Y^(-e K[i2][a]) (times Q^2)
            F = {}
            for a, l in zip(cols, lam):
                e = K[j][a]
                if e == 0: continue
                mon = (-e * K[oth[0]][a], -e * K[oth[1]][a])
                F[mon] = F.get(mon, 0) + (-l * e)
            out.append(dict(row=j+1, rel=rn, identity_ok=ok, level=4 if not zero else 2, F=F))
    return out

if __name__ == '__main__':
    Ks = [d['K'] for d in json.load(open(sys.argv[1]))]
    res = []
    for o, K in enumerate(Ks):
        r = check(K)
        res.append(dict(orbit=o, K=K, rows=[dict(row=t['row'], rel=t['rel'], identity_ok=t['identity_ok'], level=t['level'], F=[[m[0], m[1], c] for m, c in sorted(t['F'].items())]) for t in r]))
        print(o, K, 'identities ok:', sum(t['identity_ok'] for t in r), '/', len(r), flush=True)
    json.dump(res, open(sys.argv[2], 'w'), indent=0)
