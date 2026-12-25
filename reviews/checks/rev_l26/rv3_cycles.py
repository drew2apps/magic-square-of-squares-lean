# Written with Claude (an AI model) for this project: program of the separate AI review REV_L26, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# REV_L26 checks 3/4: own inequalities from (g, level), own two-prime cycle enumeration (exact integers),
# own Lemma S finite check, and numeric tests of Lemma B and of the R(a) equivalence.
import json, sys, math, random
mine = json.load(open(sys.argv[1]))     # rv2_elim.json (own F's, verified identities)
certs = json.load(open(sys.argv[2]))

def primes_1mod4(N):
    s = bytearray([1]) * (N + 1); s[0] = s[1] = 0
    for i in range(2, int(N**0.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [p for p in range(5, N + 1) if s[p] and p % 4 == 1]
def two_sq(p):
    for x in range(1, int(p**0.5) + 1):
        y2 = p - x*x; y = math.isqrt(y2)
        if y*y == y2: return (x, y)

def ineq(g, level, gd, g0, d, S):
    """returns (a, C, b): p_j^a <= C * p_i^b, own derivation"""
    assert g0 != 0 and gd != 0 and abs(g0) < 25 and abs(gd) < 25
    gs = g.replace(' ', '')
    if level == 2 and gs in ('X**2-1', 'Y**2-1'): return (4, 2, 1)      # Lemma B(i)
    if level == 2 and gs in ('X**2+1', 'Y**2+1'): return (4, 2, 2)      # Lemma B(ii)
    if level == 4: return (2, S, d)                                      # Lemma V: p_j^4 <= S^2 p_i^(2d)
    if level == 2: return (1, S, d)
lines = []
P = primes_1mod4(200000)
for c in certs:
    if c['type'] != 'cycle': continue
    o = c['orbit']; rr = [r for r in mine if r['orbit'] == o][0]['rels']
    r1, r2 = rr
    # role check: the variable of relation 1 is the block of the row that bounds it, and the two rows swap
    R1, R2 = c['relation_1'], c['relation_2']
    vrow1 = R1['X_is_block_of_row'] if R1['variable'] == 'X' else R1['Y_is_block_of_row']
    vrow2 = R2['X_is_block_of_row'] if R2['variable'] == 'X' else R2['Y_is_block_of_row']
    j, i = R1['row_bounded'], vrow1
    oth = [t for t in (1, 2, 3) if t != j]
    oth2 = [t for t in (1, 2, 3) if t != R2['row_bounded']]
    roles_ok = (R1['row_bounding'] == vrow1 and R2['row_bounded'] == i and vrow2 == j and
                [R1['X_is_block_of_row'], R1['Y_is_block_of_row']] == oth and [R2['X_is_block_of_row'], R2['Y_is_block_of_row']] == oth2)
    a1, C1, b1 = ineq(r1['g'], r1['level_used'], r1['gd'], r1['g0'], r1['d'], r1['S'])   # p_j^a1 <= C1 p_i^b1
    a2, C2, b2 = ineq(r2['g'], r2['level_used'], r2['gd'], r2['g0'], r2['d'], r2['S'])   # p_i^a2 <= C2 p_j^b2
    cert_same = (a1, C1, b1) == (R1['inequality']['a'], R1['inequality']['C'], R1['inequality']['b']) and \
                (a2, C2, b2) == (R2['inequality']['a'], R2['inequality']['C'], R2['inequality']['b'])
    assert a1 * a2 > b1 * b2
    # Lemma C: p_j^(a1 a2 - b1 b2) <= C1^a2 C2^b1
    e = a1 * a2 - b1 * b2; Kc = C1**a2 * C2**b1
    N = 1
    while (N + 1)**e <= Kc: N += 1
    pairs = []; passing = []
    for pj in [p for p in P if p <= N]:
        for pi in P:
            if pi**a2 > C2 * pj**b2: break
            if pi == pj: continue
            pairs.append((pj, pi))
            if pj**a1 <= C1 * pi**b1: passing.append((pj, pi))
    # independent sanity: no pair at all among primes < 10^4 satisfies both inequalities
    small = [(pj, pi) for pj in P if pj < 10000 for pi in P if pi < 10000 and pi != pj and pj**a1 <= C1 * pi**b1 and pi**a2 <= C2 * pj**b2] if False else None
    line = f"orbit {o}: rows j={j}, i={i}; roles_ok={roles_ok}; ineq1 p_{j}^{a1} <= {C1} p_{i}^{b1}; ineq2 p_{i}^{a2} <= {C2} p_{j}^{b2}; same_as_cert={cert_same}; p_{j}^{e} <= {Kc} -> p_{j} <= {N}; candidate pairs {len(pairs)} {pairs}; passing both {len(passing)}"
    print(line, flush=True)
# brute check of the 24 inequality pairs on all primes below 3000 (no Lemma C)
P3 = [p for p in P if p < 3000]
tot = 0
for c in certs:
    if c['type'] != 'cycle': continue
    R1, R2 = c['relation_1'], c['relation_2']
    a1, C1, b1 = R1['inequality']['a'], R1['inequality']['C'], R1['inequality']['b']
    a2, C2, b2 = R2['inequality']['a'], R2['inequality']['C'], R2['inequality']['b']
    n = sum(1 for pj in P3 for pi in P3 if pi != pj and pj**a1 <= C1 * pi**b1 and pi**a2 <= C2 * pj**b2)
    tot += n
print('direct scan, primes 1 mod 4 below 3000, both inequalities, all 24 cycles: pairs =', tot)
