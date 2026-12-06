# Written by an AI model (REV09-T), not read by a person.
# Third, independent implementation of the count h_T(m) = dim H^0(V^sm, S^m Omega)_T of thm96/PROOF.md (Lemma 2.3 /
# Prop. 2.4', re-derived by hand in this review), in a chart not used by w3 (E = 1) or r3 (lambda = E + 2a + 5b):
# lambda = E + P*alpha + Q*beta with (P, Q) given on the command line (default (3, -7)); affine x = alpha/lambda,
# y = beta/lambda, L_c = 1 + (i - P) x + (j - Q) y for all nine cells; f_k = F_k / prod L_c^{e_c}, e_c = floor((m+eps_c)/2);
# along l_c, frame t = L_c, s = y; divisibility of the dt^(m-k')ds^k' coefficient by t^(e_c - floor((m-k'+eps_c)/2));
# at lambda = 0 (u = 1/x, v = y/x, etale there): v_u(h_j) >= |T|/2. Exact rank with FLINT (python-flint fmpz_mat).
# Written without reading orbi_affine.py or r3_indep_hT.py.  Usage: python -I hT_third_chart.py m [P Q]
import sys, itertools
from fractions import Fraction
from math import comb, lcm
import flint
m = int(sys.argv[1]); PP = int(sys.argv[2]) if len(sys.argv) > 2 else 3; QQ = int(sys.argv[3]) if len(sys.argv) > 3 else -7
cells = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
assert (PP, QQ) not in cells and PP not in (-1, 0, 1)  # lambda not a cell line; i - P != 0 so s = y is a coordinate
def even_sets():
    for k in range(0, 10, 2):
        for T in itertools.combinations(cells, k): yield T
def h_T(T):
    eps = {c: 1 if c in T else 0 for c in cells}
    e = {c: (m + eps[c]) // 2 for c in cells}
    degP = sum(e.values())
    N = degP - m - len(T) // 2
    if N < 0: return 0, 0, 0
    monos = [(a, b) for a in range(N + 1) for b in range(N + 1 - a)]
    idx = {}
    for k in range(m + 1):
        for (a, b) in monos: idx[(k, a, b)] = len(idx)
    rows = []
    # cell conditions
    for c in cells:
        i, j = c; gam = i - PP; bet = j - QQ
        rmax = max(e[c] - (m - kp + eps[c]) // 2 for kp in range(m + 1))
        if rmax <= 0: continue
        # expansion of x^a y^b with x = (t - 1 - bet s)/gam, y = s: coefficient of t^l s^w for l < rmax
        exp = {}
        for (a, b) in monos:
            d = {}
            for l in range(min(a, rmax - 1) + 1):
                base = Fraction(comb(a, l), gam ** a)
                n2 = a - l  # (-1 - bet s)^n2 = sum_q C(n2,q) (-bet)^q (-1)^(n2-q) s^q
                for q in range(n2 + 1):
                    coef = base * comb(n2, q) * (-bet) ** q * (-1) ** (n2 - q)
                    if coef: d[(l, b + q)] = d.get((l, b + q), 0) + coef
            exp[(a, b)] = d
        for kp in range(m + 1):
            r = e[c] - (m - kp + eps[c]) // 2
            if r <= 0: continue
            # G_{c,k'} = sum_{k <= k'} C(m-k, k'-k) (-bet)^(k'-k) gam^-(m-k) F_k
            acc = {}
            for k in range(kp + 1):
                w = Fraction(comb(m - k, kp - k) * (-bet) ** (kp - k), gam ** (m - k))
                for (a, b) in monos:
                    for (l, ww), cf in exp[(a, b)].items():
                        if l < r:
                            key = (l, ww)
                            acc.setdefault(key, {})
                            col = idx[(k, a, b)]
                            acc[key][col] = acc[key].get(col, 0) + w * cf
            rows.extend(v for v in acc.values() if any(v.values()))
    # infinity: coefficient of u^A v^B in u^j sum_{k>=j} C(k,j) v^(k-j) Ftilde_k zero for A < R
    R = len(T) // 2 + N + 2 * m - degP
    for jj in range(m + 1):
        acc = {}
        for k in range(jj, m + 1):
            for (a, b) in monos:
                A = jj + N - a - b; B = k - jj + b
                if A < R:
                    acc.setdefault((A, B), {})
                    col = idx[(k, a, b)]
                    acc[(A, B)][col] = acc[(A, B)].get(col, 0) + comb(k, jj)
        rows.extend(v for v in acc.values() if any(v.values()))
    if not rows: return len(idx), 0, len(idx)
    M = []
    for v in rows:
        den = 1
        for x_ in v.values(): den = lcm(den, Fraction(x_).denominator)
        row = [0] * len(idx)
        for col, x_ in v.items(): row[col] = int(Fraction(x_) * den)
        M.append(row)
    rk = flint.fmpz_mat(M).rank()
    return len(idx), len(M), len(idx) - rk
def fmt(T): return 'T={' + ','.join(f'({i},{j})' for (i, j) in T) + '}'
zeros = 0
for T in even_sets():
    n, nr, h = h_T(T)
    zeros += (h == 0)
    print(f'{fmt(T)} unknowns={n} rows={nr} h={h}', flush=True)
print(f'm={m} chart=({PP},{QQ}) characters with h=0: {zeros} of 256')
