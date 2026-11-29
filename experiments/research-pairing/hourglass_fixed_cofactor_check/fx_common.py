# Written by an AI model, not read by a person.
"""Helper for the two check_hgfix_*.py scripts: one call of hgfix.solve_fixed(p, k, coef3, qlist) compared with
(1) the brute-force set of brute_lines.txt and (2) hgm.solve_M(p^k, coef3) on the shapes both programs claim.

What solve_fixed claims to list for a weight (num, den) on its "third line" (read off hgfix.py):
  shape 2a: unweighted lines (k, l), (k, -l)  = the two lines whose deviations are prime to p and to q;
            weighted line: any other line;
  shape 2b: unweighted lines (k, l) and (k, n2), |n2| < l (deviation prime to p, divisible by q);
            weighted line (m3, l), |m3| < k (deviation prime to q, divisible by p).
In terms of the brute-force deviations (v_p, v_q = valuations of x = 2uv; a line (m, n) has |m| = k iff v_p(x) = 0 and
|n| = l iff v_q(x) = 0) the expected set is
  E_F(p^k, weight) = { (q, l, {x_a, x_b}, x_c): den (x_a +- x_b) = num x_c, three distinct lines, q in the list,
                       q != p, q not dividing num den, l <= 3, shape 2a or 2b as above }.
Identities of Gaussian squares (Lemma 2 fails for weights) are optional: solve_fixed skips them when it meets C = 0
but returns them in its "n = 0" branch, which tests the relation directly; solve_M always skips them.
solve_M puts the weight on a line with n < l in Step B, so the two programs are comparable with each other only on
shape 2a (weight on the third line); there they are compared for all l, restricted to: q not dividing num den and
(third line has n = l, any q) or (q in the list and l - n3 <= 3, the range given to solve_fixed through qlist)."""
import math
from bf_common import *

FKEYS = ('calls', 'expected', 'exp2a_all', 'exp2a_pos', 'exp2a_zero', 'exp2b_pos', 'exp2b_zero', 'identities',
         'found_in_window', 'missing', 'extra', 'identity_returned', 'excluded_shape', 'excluded_q', 'beyond',
         'beyond_bad', 'calls_nonempty', 'cmpM_common', 'cmpM_only_fixed', 'cmpM_only_M', 'cmpM_identity_only_fixed',
         'M_not_comparable', 'F_not_comparable')

def realpart(e, x):
    r2 = e**4 - x*x; r = math.isqrt(r2); assert r*r == r2
    return r

def identity_x(e, xa, xb, xc, nu, de):
    ra, rb, rc = realpart(e, xa), realpart(e, xb), realpart(e, xc)
    return any(de*(ra + sb*rb) + sc*nu*rc == 0 for sb in (1, -1) for sc in (1, -1))

def compare_fixed(hgfix, hgm, cases, M, p, k, lam, records, tot):
    nu, de = lam
    En = {}; Ei = set()
    for (q, l, a, b, c, s) in records:
        L = cases[(M, q, l)]; xa, xb, xc = (2*L[i][0]*L[i][1] for i in (a, b, c))
        if (nu*de) % q == 0: tot['excluded_q'] += 1; continue
        qa, qb, qc = (val(x, q) for x in (xa, xb, xc)); pa, pb, pc = (val(x, p) for x in (xa, xb, xc))
        if pa == pb == 0 and qa == qb == 0:
            kind = 'exp2a_all' if qc == 0 else ('exp2a_zero' if qc >= 2*l else 'exp2a_pos')
        elif pa == pb == 0 and qc == 0 and pc > 0 and (qa == 0) != (qb == 0):
            kind = 'exp2b_zero' if max(qa, qb) >= 2*l else 'exp2b_pos'
        else:
            tot['excluded_shape'] += 1; continue
        key = (q, l, frozenset((xa, xb)), xc)
        if is_identity(L[a], L[b], L[c], s, nu, de): Ei.add(key)
        else: En[key] = kind
    for kind in En.values(): tot[kind] += 1
    tot['expected'] += len(En); tot['identities'] += len(Ei); tot['calls_nonempty'] += (len(En) > 0)
    qlist = {q: 3 for q in QS if q != p}
    sols, st = hgfix.solve_fixed(p, k, coef3=lam, qlist=qlist); tot['calls'] += 1
    pi = hgfix.gauss_prime(p); pw = [(1, 0)]
    for i in range(4*k): pw.append(hgfix.gmul(pw[-1], pi))
    S = set(); F2a = set(); seen = set()
    for (p_, k_, q, l, sg, lines, eps) in sols:
        sw = [(1, 0)]
        for i in range(4*l): sw.append(hgfix.gmul(sw[-1], sg))
        x = [abs(hgfix.xdev(p, k, pw, q, l, sw, m, n)) for (m, n) in lines]
        key = (q, l, frozenset(x[:2]), x[2]); e = M * q**l
        direct = len(set(x)) == 3 and all(is_line(e, xx) for xx in x) and \
            (de*(x[0] + x[1]) == nu*x[2] or de*abs(x[0] - x[1]) == nu*x[2])
        if q in QS and l <= 3 and (nu*de) % q != 0: S.add(key)
        elif key not in seen: seen.add(key); tot['beyond'] += 1
        if not direct: tot['beyond_bad'] += 1
        n3 = abs(lines[2][1])
        if (nu*de) % q != 0 and x[0] % p and x[1] % p and x[0] % q and x[1] % q and (n3 == l or (q in QS and l - n3 <= 3)):
            F2a.add(key)
        else: tot['F_not_comparable'] += 1
    tot['found_in_window'] += len(S)
    miss = set(En) - S; extra = S - set(En) - Ei
    tot['identity_returned'] += len(S & Ei)
    tot['missing'] += len(miss); tot['extra'] += len(extra)
    for key in sorted(miss, key=str): print("MISSING (brute force has it, solve_fixed does not):", p, k, lam, key, En[key])
    for key in sorted(extra, key=str): print("EXTRA (solve_fixed has it, brute force does not):", p, k, lam, key)
    # ---- against solve_M on shape 2a
    solsM, stM = hgm.solve_M(M, coef3=lam); M2a = set()
    for sol in solsM:
        q, l, sg = sol['q'], sol['l'], sol['sigma']
        x = [q**(2*(l - n)) * abs(hgm.gmul(W, hgm.gpow(sg, 4*n))[1]) for (W, n) in sol['lines']]
        n3 = sol['lines'][2][1]
        if (nu*de) % q != 0 and x[0] % p and x[1] % p and (n3 == l or (q in QS and l - n3 <= 3)):
            M2a.add((q, l, frozenset(x[:2]), x[2]))
        else: tot['M_not_comparable'] += 1
    tot['cmpM_common'] += len(F2a & M2a)
    for key in sorted(F2a - M2a, key=str):
        q, l, ab, xc = key; xa, xb = sorted(ab)
        if identity_x(M * q**l, xa, xb, xc, nu, de): tot['cmpM_identity_only_fixed'] += 1
        else: tot['cmpM_only_fixed'] += 1; print("ONLY solve_fixed (shape 2a):", p, k, lam, key)
    for key in sorted(M2a - F2a, key=str):
        tot['cmpM_only_M'] += 1; print("ONLY solve_M (shape 2a):", p, k, lam, key)
    return En

def keys_fixed(hgfix, M, p, k, sols):
    pi = hgfix.gauss_prime(p); pw = [(1, 0)]
    for i in range(4*k): pw.append(hgfix.gmul(pw[-1], pi))
    out = set()
    for (p_, k_, q, l, sg, lines, eps) in sols:
        sw = [(1, 0)]
        for i in range(4*l): sw.append(hgfix.gmul(sw[-1], sg))
        x = [abs(hgfix.xdev(p, k, pw, q, l, sw, m, n)) for (m, n) in lines]
        out.add((q, l, frozenset(x[:2]), x[2]))
    return out

def print_fixed(tot):
    print("  calls of solve_fixed:", tot['calls'], "; with a non-empty expected set:", tot['calls_nonempty'])
    print("  expected weighted configurations (brute force, window q in list, l <= 3):", tot['expected'])
    print("     shape 2a: third line |n| = l:", tot['exp2a_all'], "; 0 < |n| < l:", tot['exp2a_pos'], "; n = 0:", tot['exp2a_zero'])
    print("     shape 2b: second line 0 < |n2| < l:", tot['exp2b_pos'], "; n2 = 0:", tot['exp2b_zero'])
    print("  returned by solve_fixed inside the window:", tot['found_in_window'], "; missing:", tot['missing'], "; extra:", tot['extra'],
          "; identities of Gaussian squares in the brute-force set:", tot['identities'], "(returned by solve_fixed:", tot['identity_returned'], ")")
    print("  brute-force relations not of shape 2a/2b:", tot['excluded_shape'], "; with q | num*den:", tot['excluded_q'])
    print("  solve_fixed solutions outside the window:", tot['beyond'], "; solve_fixed solutions failing the direct check (all solutions):", tot['beyond_bad'])
    print("  solve_fixed against solve_M on shape 2a (all l): common", tot['cmpM_common'], "; only solve_fixed:", tot['cmpM_only_fixed'],
          "; only solve_M:", tot['cmpM_only_M'], "; identities returned only by solve_fixed:", tot['cmpM_identity_only_fixed'])
    print("     not comparable (other shape or outside the stated range): solve_fixed", tot['F_not_comparable'], "; solve_M", tot['M_not_comparable'])
    return not (tot['missing'] or tot['extra'] or tot['beyond_bad'] or tot['cmpM_only_fixed'] or tot['cmpM_only_M'] or tot['expected'] == 0)

def prime_powers(cases):
    pp = []
    for M in sorted(set(M for (M, q, l) in cases)):
        f = trial_factor(M)
        if len(f) == 1: pp.append((M,) + list(f.items())[0])
    return pp
