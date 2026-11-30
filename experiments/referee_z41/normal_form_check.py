"""Written by an AI model (z41), not read by a person.

Finding F1 of review z41, made concrete.  For every 2a support of the round-10 residual file (interior third line
(m, n), m n != 0) and every sign pattern, compare three integer relations at random Gaussian primes pi | p, sigma | q:
  R_file  : the file's own lines and signs (e_a x(a) + e_b x(b) + e_c x(c));
  R_round12: update_residual.normal_form's choice, lines (k,l),(k,-l),(m,|n|) with signs (1, e_a e_b, 1);
  R_fixed : the corrected normal form (below), lines (k,l),(k,-l),(m,|n|) with signs (1, e_up e_dn, e*e_c).
For n < 0 the normal form is the image under sigma <-> sigmabar, so R_fixed and R_round12 are evaluated at sigmabar.
Expected: |R_fixed| = |R_file| always; |R_round12| = |R_file| only when the corrected third sign is +1.
"""
import random, re, sys, pathlib
random.seed(41)
def two_sq(p):
    for a in range(1, int(p**0.5) + 1):
        b2 = p - a*a; b = int(round(b2**0.5))
        if b*b == b2 and b > 0: return (a, b)
def gp(u, n):
    r = (1, 0)
    for _ in range(n): r = (r[0]*u[0] - r[1]*u[1], r[0]*u[1] + r[1]*u[0])
    return r
def rel(p, q, pi, sg, k, l, lines, eps):
    t = 0
    for (m, n), e in zip(lines, eps):
        a = gp(pi, 4*abs(m)); a = a if m >= 0 else (a[0], -a[1])
        b = gp(sg, 4*abs(n)); b = b if n >= 0 else (b[0], -b[1])
        t += e * p**(2*(k-abs(m))) * q**(2*(l-abs(n))) * (a[0]*b[1] + a[1]*b[0])
    return t
def fixed_normal_form(k, l, vecs, eps):
    a, b, c = vecs; ea, eb, ec = eps
    sg = {a: ea, b: eb}; e_up, e_dn = sg[(k, l)], sg[(k, -l)]
    m, n = c
    if n >= 0: return (m, n), (1, e_up*e_dn, e_up*ec)
    return (m, -n), (1, e_up*e_dn, e_dn*ec)
PR = [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97]
rows = [ln for ln in open(sys.argv[1]) if re.match(r'\d+ \d+ \|', ln) and '2a interior' in ln]
ok_fixed = bad_fixed = agree12 = differ12 = 0
for ln in rows:
    k, l = map(int, ln.split('|')[0].split())
    vecs = [tuple(map(int, x.split(','))) for x in re.findall(r'\(([^)]*)\)', ln.split('|')[1])]
    for eps in [(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)]:
        (m, n), ef = fixed_normal_form(k, l, vecs, eps)
        lines_n = [(k, l), (k, -l), (m, n)]
        flip = vecs[2][1] < 0
        same12 = True
        for trial in range(3):
            p, q = random.sample(PR, 2); pi = two_sq(p); sg = two_sq(q)
            sgn = (sg[0], -sg[1]) if flip else sg
            r_file = rel(p, q, pi, sg, k, l, vecs, eps)
            r_fix = rel(p, q, pi, sgn, k, l, lines_n, ef)
            r_12 = rel(p, q, pi, sgn, k, l, lines_n, (1, eps[0]*eps[1], 1))
            if abs(r_fix) == abs(r_file): ok_fixed += 1
            else: bad_fixed += 1
            if abs(r_12) != abs(r_file): same12 = False
        if same12: agree12 += 1
        else: differ12 += 1
print("2a interior supports:", len(rows), " (support, pattern) pairs:", 4*len(rows))
print("corrected normal form = file relation (up to sign):", ok_fixed, "evaluations; failures:", bad_fixed)
print("round-12 normal form (third sign forced to +1) = file relation:", agree12, "patterns; differs:", differ12)
print("# matches" if bad_fixed == 0 and agree12 == differ12 == 2*len(rows) else "# DIFFERS")
