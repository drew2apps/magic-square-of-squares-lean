"""Written by an AI model, not read by a person.

Classifies every open sign pattern of the round-12 residual list (k, l <= 6; supports full at neither prime: 2a
interior and 2b) alternative by alternative.  An alternative is a pair of first-step factors of degrees (d1, d2)
(statement 7C-A).  With theta = log p / log q the four inequalities read (constants dropped)
    theta >= 4h/d1  [r1: q^(2h) r1 = |F1(pi)| <= L1 p^(d1/2)]      theta >= (l-h)/k  [c_q: |c_q| q^(2(l-h)) <= 3 p^(2k)]
    theta <= d2/(4j) [r2: p^(2j) r2 = |F2(sigma)| <= L2 q^(d2/2)]    theta <= l/(k-j)  [c_p: |c_p| p^(2(k-j)) <= 3 q^(2l)]
Status of an alternative (the first two computed by cyc7 with exact certificates, as in round 12):
    proof / C2 : closed by the inequalities (plus the sweep C2)
    bounded    : lower bound > upper bound but the constants leave room (finitely many (p, q))
    strip I    : 4h/d1 = d2/(4j) is the binding pair (statement 7C-P of round 12: cofactors r1, r2 bounded)
    strip II   : 4h/d1 = l/(k-j)   (statement 7G-S: r1 and c_p bounded)
    strip III  : (l-h)/k = d2/(4j) (statement 7G-S: c_q and r2 bounded)
    cone       : lower bound < upper bound: no cofactor is bounded (statement 7G-N)
For strips the cofactor bounds and the number of constants kappa of the zero-dimensional systems are printed
(for types II, III with c_p, c_q restricted by statement 7G-W (d); r1, r2 unrestricted).
Run from the repository root:  python3 -I experiments/research-pairing/seven_goal_cones/cone_classify.py
"""
import sys, pathlib, re
from fractions import Fraction as Fr
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import g7
import cyc7
from cyc7 import (constraints, distinct_factors, infeasible, floor_ineqs, c2_ineqs, no_prime_pair, ineq_q_le, ineq_p_le)

def normal_form(k, l, vecs, eps, fam):
    """as in seven_cyclotomic/update_residual.py: -> (shape, data, eps) in the conventions of cyc7.constraints"""
    a, b, c = vecs; ea, eb, ec = eps
    if fam.startswith('2a'):
        return '2a', (c[0], abs(c[1])), (1, ea*eb, 1)
    if a[1] == -l: a, b, c = (a[0], -a[1]), (b[0], -b[1]), (c[0], -c[1])
    m3, e3 = (c[0], ec) if c[1] == l else (-c[0], -ec)
    return '2b', (b[1], m3), (1, ea*eb, ea*e3)

def params(shape, k, l, data, eps):
    e2, e3 = eps[1], eps[2]
    if shape == '2a':
        m, n = data; j = k - abs(m); h = l - abs(n)
        return j, h, (4*k, e2), (4*l, -e2)
    n2, m3 = data; h = l - abs(n2); j = k - abs(m3)
    t = j if m3 >= 0 else 2*k - j; s = h if n2 >= 0 else 2*l - h
    return j, h, (2*t, -e3), (2*s, -e2)

def adm(c):
    """statement 7G-W (d): c_p, c_q are odd, 3^2 does not divide them, every prime factor other than 3 is +-1 mod 12."""
    if c % 2 == 0 or c % 9 == 0: return False
    if c % 3 == 0: c //= 3
    r = 5
    while r*r <= c:
        while c % r == 0:
            if r % 12 not in (1, 11): return False
            c //= r
        r += 2
    return c == 1 or c % 12 in (1, 11)

def cof_bound(cons, extra_of, cap=2000):
    for R in range(1, cap+1):
        if infeasible(cons + floor_ineqs() + [extra_of(R)]) is not None: return R
    return None

def classify(shape, k, l, data, eps):
    """list of (d1, d2, status, detail) over the alternatives."""
    j, h, Q, P = params(shape, k, l, data, eps)
    alts, nq, npp = constraints(shape, k, l, data, eps)
    fq = distinct_factors(*Q); fp = distinct_factors(*P)
    out = []; i = 0
    for d1, L1 in fq:
        for d2, L2 in fp:
            cons = alts[i]; i += 1
            if infeasible(cons + floor_ineqs()) is not None or no_prime_pair(cons): out.append((d1, d2, 'proof', '')); continue
            if infeasible(cons + floor_ineqs() + c2_ineqs(k, l)) is not None: out.append((d1, d2, 'C2', '')); continue
            A1 = Fr(4*h, d1); A2 = Fr(l-h, k); B1 = Fr(d2, 4*j); B2 = Fr(l, k-j) if k > j else None
            lo = max(A1, A2); hi = B1 if B2 is None else min(B1, B2)
            if lo > hi: out.append((d1, d2, 'bounded', f"theta >= {lo} and <= {hi}")); continue
            if lo < hi: out.append((d1, d2, 'cone', f"{lo} <= theta <= {hi}")); continue
            types = []
            if A1 == lo and B1 == hi: types.append('I')
            if A1 == lo and B2 == hi: types.append('II')
            if A2 == lo and B1 == hi and l > h: types.append('III')
            det = []
            for ty in types:
                if ty == 'I':
                    R1 = cof_bound(cons, lambda R: ineq_q_le(2*h, Fr(L1)/(R+1), Fr(d1, 2)))
                    R2 = cof_bound(cons, lambda R: ineq_p_le(2*j, Fr(L2)/(R+1), Fr(d2, 2)))
                    lim = Fr(L1)**(4*j)*Fr(L2)**d1
                    nk = len({r1**(4*j)*r2**d1 for r1 in range(1, (R1 or 0)+1) for r2 in range(1, (R2 or 0)+1) if r1**(4*j)*r2**d1 <= lim}) if R1 and R2 else None
                    det.append(f"I: r1 <= {R1}, r2 <= {R2}, values of |kappa|: {nk}")
                if ty == 'II':
                    R1 = cof_bound(cons, lambda R: ineq_q_le(2*h, Fr(L1)/(R+1), Fr(d1, 2)))
                    Rc = cof_bound(cons, lambda R: ineq_p_le(2*(k-j), Fr(3, R+1), 2*l))
                    lim = Fr(L1)**l*3**h
                    nk = len({r1**l*c**h for r1 in range(1, (R1 or 0)+1) for c in range(1, (Rc or 0)+1, 2) if adm(c) and r1**l*c**h <= lim}) if R1 and Rc else None
                    det.append(f"II: r1 <= {R1}, |c_p| <= {Rc}, values of |kappa| = r1^{l} |c_p|^{h} <= {float(lim):.0f}: {nk}")
                if ty == 'III':
                    R2 = cof_bound(cons, lambda R: ineq_p_le(2*j, Fr(L2)/(R+1), Fr(d2, 2)))
                    Rc = cof_bound(cons, lambda R: ineq_q_le(2*(l-h), Fr(3, R+1), 2*k))
                    lim = Fr(L2)**k*3**j
                    nk = len({r2**k*c**j for r2 in range(1, (R2 or 0)+1) for c in range(1, (Rc or 0)+1, 2) if adm(c) and r2**k*c**j <= lim}) if R2 and Rc else None
                    det.append(f"III: r2 <= {R2}, |c_q| <= {Rc}, values of |kappa| = r2^{k} |c_q|^{j} <= {float(lim):.0f}: {nk}")
            out.append((d1, d2, 'strip ' + '/'.join(types), '; '.join(det)))
    return j, h, out

if __name__ == '__main__':
    print("Written by an AI model, not read by a person.")
    src = HERE.parent / 'seven_cyclotomic' / 'residual_k6_l6_round12.txt'
    tally = {}; pat = {'cone': 0, 'strip only': 0, 'bounded only': 0}; sup_cone = 0; sup_nocone = []; nsup = 0; npat = 0
    by_jh = {}
    for ln in src.read_text().splitlines():
        if '|' not in ln or not re.match(r'\s*\d', ln): continue
        f = [x.strip() for x in ln.split('|')]
        fam = f[2]
        if 'side' in fam: continue
        k, l = map(int, f[0].split()); vecs = [tuple(map(int, x.split(','))) for x in re.findall(r'\(([^)]*)\)', f[1])]
        nsup += 1; has_cone = False
        print(f"{k} {l} | {f[1]} | {fam}")
        for pt in f[3].split(';'):
            m = re.match(r'\s*\(([-\d, ]+)\):(.*)', pt); eps = tuple(map(int, m.group(1).split(','))); st = m.group(2)
            if not st.startswith('OPEN'): continue
            npat += 1
            shape, data, e = normal_form(k, l, vecs, eps, fam)
            j, h, res = classify(shape, k, l, data, e)
            kinds = [r[2].split()[0] for r in res]
            for r in res: tally[r[2]] = tally.get(r[2], 0) + 1
            opn = [r for r in res if r[2] not in ('proof', 'C2')]
            if 'cone' in kinds: pat['cone'] += 1; has_cone = True
            elif 'strip' in kinds: pat['strip only'] += 1
            else: pat['bounded only'] += 1
            by_jh[(fam[:2], j, h)] = by_jh.get((fam[:2], j, h), 0) + 1
            print(f"   {eps} (j, h) = ({j}, {h}); alternatives not closed by inequalities:")
            for d1, d2, s, det in opn: print(f"      degrees ({d1}, {d2}): {s}  {det}")
        if has_cone: sup_cone += 1
        else: sup_nocone.append(f"{k} {l} | {f[1]} | {fam}")
    print()
    print("supports (interior, 2b) in the list:", nsup, " open sign patterns:", npat)
    print("alternatives by status:", dict(sorted(tally.items())))
    print("open patterns by worst alternative:", pat)
    print("open patterns by (shape, j, h):", dict(sorted(by_jh.items())))
    print("supports with a genuine cone in some open pattern:", sup_cone)
    print("supports with no genuine cone (strips or bounded alternatives only):", len(sup_nocone))
    for s in sup_nocone: print("   ", s)
    print("# matches")
