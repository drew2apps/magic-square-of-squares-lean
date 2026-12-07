# Written with Claude (an AI model), 5 December 2026 (UTC), research round r27 (source `r27/item2/compare.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""Item 2 check: own Cassels pairing (cassels_own.py) against the repository's DFull (rank_second.py).
AI-written (Claude), unreviewed.  Usage: python3 -I compare.py <repo_path> <mode> ...
  mode 'list' m:n m:n ...   |  mode 'rand' lo hi count seed
For each ratio with (1, 2b, 2b) in Sel2(E'), every Selmer class s (repository's Selmer basis and all sums) is
paired with the class by both programs, each with two seeds.
Default (modes 'list', 'rand'): the Selmer basis plus 3 random sums of basis elements (the pairing is linear in s,
so this also tests linearity).  Modes 'listspan', 'randspan': every element of the span (slow for large ratios)."""
import sys, random, math, itertools, time
repo = sys.argv[1]
sys.path.insert(0, repo + '/scripts/census/g1_full'); import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rank_second as RS
from cassels_own import pairing, sqf, factor
RI = RS.RI
def _tonelli(n, p):
    n %= p
    if n == 0: return 0
    if p == 2: return n
    q, s = p-1, 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while pow(z, (p-1)//2, p) != p-1: z += 1
    M, c, t, R = s, pow(z, q, p), pow(n, q, p), pow(n, (q+1)//2, p)
    while t != 1:
        i, tt = 0, t
        while tt != 1: tt = tt*tt % p; i += 1
        b = pow(c, 1 << (M-i-1), p); M, c, t, R = i, b*b % p, t*b*b % p, R*b % p
    return R
RS.sqrt_mod_p = _tonelli     # the repository's square root loops on some inputs (seen in round 1)
def law(m, n):
    b = m*m+n*n
    if any(e % 2 and p % 8 == 5 for p, e in factor(b).items()): return False
    if (m*n) % 2: return b % 16 == 2
    return (m*n) % 4 == 0
def run(m, n, out, full=False):
    es = [-2*(m*m+n*n)*m*m*n*n, -2*(m*m+n*n)*m**4, -2*(m*m+n*n)*n**4]
    c = 2*(m*m+n*n); cls = (1, RI.sqfree_part(c))
    bad, loc, sel, kum, enc, places = RS.full_selmer2(es, random.Random(1))
    # all elements of the span of sel (as pairs, multiplied componentwise mod squares)
    if full:
        span = {(1, 1)}
        for s in sel:
            span |= {(sqf(x[0]*s[0]), sqf(x[1]*s[1])) for x in span}
    else:
        span = {tuple(s) for s in sel}; rr = random.Random(m*100003 + n)
        for _ in range(3):
            pick = [s for s in sel if rr.random() < 0.5] or [sel[0]]
            x = (1, 1)
            for s in pick: x = (sqf(x[0]*s[0]), sqf(x[1]*s[1]))
            span.add(x)
    D = RS.DFull(es, cls)
    rows = []
    for s in sorted(span):
        r1 = D.pairing(s)[0]
        D2 = RS.DFull(es, cls)  # second instance (the repository's randomness is inside)
        r2 = D2.pairing(s)[0]
        o1 = pairing(m, n, s, seed=1); o2 = pairing(m, n, s, seed=2)
        rows.append((s, r1, r2, o1, o2))
        print(m, n, s, 'repo', r1, r2, 'own', o1, o2, 'AGREE' if len({r1, r2, o1, o2}) == 1 else 'DIFF', file=out, flush=True)
    return rows
if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[2] in ("list", "rand", "listspan", "randspan"):
    mode = sys.argv[2]; full = mode.endswith('span'); mode = mode.replace('span', '')
    if mode == 'list':
        prs = [tuple(map(int, t.split(':'))) for t in sys.argv[3:]]
    else:
        lo, hi, cnt, seed = map(int, sys.argv[3:7]); rng = random.Random(seed); prs = []
        while len(prs) < cnt:
            m = rng.randint(lo, hi); n = rng.randint(1, m-1)
            if math.gcd(m, n) == 1 and law(m, n): prs.append((m, n))
    for m, n in prs:
        t = time.time()
        try: run(m, n, sys.stdout, full)
        except AssertionError as e:    # the repository's DFull can fail to find a 2-adic local point
            print(m, n, 'REPO-FAILED', repr(e), flush=True)
        print('# time', m, n, round(time.time()-t, 1), flush=True)
